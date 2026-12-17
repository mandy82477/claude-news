import argparse
import json
import logging
import logging.handlers
import math
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, time as dt_time, timedelta, timezone
from pathlib import Path

import news_aggregator.config as _cfg
from news_aggregator.config import LOG_DIR, NEWS_DIR
from news_aggregator.dedup import deduplicate
from news_aggregator.digest import render
from news_aggregator.emitted_cache import (
    confirm_digest, filter_new_or_reignited, load_cache, prune_expired, save_cache,
)
from news_aggregator.enricher import enrich
from news_aggregator.filter import filter_relevant
from news_aggregator.git_push import GitError, commit_and_push
from news_aggregator.sources.anthropic_blog import AnthropicBlog
from news_aggregator.sources.anthropic_status import AnthropicStatus
from news_aggregator.sources.api_docs import ApiDocs
from news_aggregator.sources.claude_changelog import ClaudeChangelog
from news_aggregator.sources.official_docs_watch import OfficialDocsWatch
from news_aggregator.sources.build_flags_watch import BuildFlagsWatch
from news_aggregator.sources.official_skills_repos import OfficialSkillsRepos
from news_aggregator.sources.topic_watch import TopicWatch
from news_aggregator.sources.blogroll import Blogroll
from news_aggregator.sources.devto import DevTo
from news_aggregator.sources.github_releases import GitHubReleases
from news_aggregator.sources.github_issues import GitHubIssues
from news_aggregator.sources.google_news import GoogleNews
from news_aggregator.sources.hackernews import HackerNews
from news_aggregator.sources.hn_repo_bridge import HNRepoBridge


class _FetchErrorCounter(logging.Handler):
    """數每個來源模組在抓取期間記了幾次 WARNING 以上。

    各來源的契約是「失敗就記 warning 並回 []」（見 sources/base.py），所以光看回傳值
    分不出「查過、真的沒新聞」與「全部請求都被擋」——Reddit 因此靜默歸零 26 天、
    2026-11-28 的 Google News 全數 503 也顯示成功。掛在 logger 上而不是改每個來源，
    新來源不必記得做任何事就受保護。
    """

    def __init__(self) -> None:
        super().__init__(level=logging.WARNING)
        self.counts: dict[str, int] = {}

    def emit(self, record: logging.LogRecord) -> None:
        self.counts[record.name] = self.counts.get(record.name, 0) + 1


def fetch_succeeded(items: list, errors: int) -> bool:
    """0 則且期間有抓取錯誤 → 失敗。有抓到東西的部分失敗仍算成功（其餘查詢有覆蓋）。"""
    return bool(items) or errors == 0


def setup_logging() -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_file = LOG_DIR / "news_aggregator.log"
    handler = logging.handlers.RotatingFileHandler(
        log_file, maxBytes=5 * 1024 * 1024, backupCount=3, encoding="utf-8"
    )
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[handler, logging.StreamHandler()],
    )


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Claude/Anthropic news aggregator")
    p.add_argument(
        "--date",
        metavar="YYYY-MM-DD",
        help="Backfill date: fetch news for exactly this day (default: today)",
    )
    p.add_argument(
        "--gather-only",
        action="store_true",
        help="Fetch, dedup, enrich, filter — then write gathered_items.json and exit (no LLM digest)",
    )
    p.add_argument(
        "--confirm-digest",
        action="store_true",
        help=(
            "Mark every item in gathered_items.json as digest_confirmed in the "
            "emitted-cache. Run this only after a real digest (news/*.md) has "
            "actually been written from that file — see emitted_cache.py for why."
        ),
    )
    return p.parse_args()


# score_unit values that denote a real engagement metric (vs "" = n/a). If a
# source returns items but ALL of them score 0 while claiming one of these units,
# the metric is silently broken (e.g. Reddit RSS has no vote count → always 0),
# which lets the whole source slip past downstream interaction gates unnoticed.
_REAL_SCORE_UNITS = {"分", "讚", "留言", "星"}


def _warn_if_scores_all_zero(name: str, items: list, logger) -> None:
    if not items or any(getattr(it, "score", 0) for it in items):
        return
    claimed = {getattr(it, "score_unit", "") for it in items} & _REAL_SCORE_UNITS
    if claimed:
        logger.warning(
            "資料品質告警：來源 %s 回傳 %d 筆但 score 全為 0，score_unit 宣稱為真實指標 %s"
            "（疑似靜默劣化，該來源將被下游互動門檻全數擋掉）",
            name, len(items), "/".join(sorted(claimed)),
        )


def _label_prefix(label: str) -> str:
    """"Hacker News / Show HN" → "Hacker News"; "Reddit / r/X · 週熱門" → "Reddit"."""
    return (label or "").split(" / ")[0].split(" · ")[0].strip()


def _count_by_prefix(items) -> dict[str, int]:
    """Count each surviving item once per source that contributed to it.

    Dedup keeps one winner, so counting only `item.source` credits the whole story
    to whichever source outranked the others and silently zeroes the rest. A source
    that reliably loses (any low-volume official feed vs Hacker News / Google News)
    then reads as producing nothing — and `scripts/source_scorecard.py` computes
    收錄率 = emitted / gathered from exactly these numbers, feeding the retirement
    decision in `/wiki-lint` 6e.

    Consequence: per-source figures may sum to more than the number of items, which
    is the honest reading — "this source contributed to N surviving items". The
    `totals` block still counts items, not contributions. Each fetched copy can only
    merge into one survivor, so per-source `filtered`/`emitted` stay <= `gathered`.
    """
    counts: dict[str, int] = {}
    for it in items:
        labels = {getattr(it, "source", "") or ""} | set(getattr(it, "contributors", ()) or ())
        prefixes = {_label_prefix(x) for x in labels if x}
        # An item with no usable label at all still has to be counted, under "" —
        # it lands in the "_unmapped" bucket, which is how a broken source label
        # stays visible instead of quietly evaporating from the ledger.
        for prefix in prefixes or {""}:
            counts[prefix] = counts.get(prefix, 0) + 1
    return counts


def _map_prefix_to_registered(prefix: str, registered: list[str]) -> str | None:
    """Best-effort map a source-label prefix back to a registered source name."""
    if not prefix:
        return None
    for name in registered:
        if prefix == name:
            return name
    for name in registered:
        if prefix.startswith(name) or name.startswith(prefix):
            return name
    return None


BLOCKED_SUMMARY_MAX = 500

# 被擋理由的層（blocked_by）。每層對應管線一個會丟條目的步驟：
#   dedup_url / dedup_title  去重合併（detail = 留下那筆的 URL）
#   after_window             補跑時發布時間晚於目標日（detail = ""）
#   pr_wire / gnews_off_topic  filter.py 規則（detail = ""）
#   emitted_cache            先前日報已刊出且分數未重燃（detail = 首次刊出日）
BLOCKED_LAYERS = ("dedup_url", "dedup_title", "after_window", "pr_wire",
                  "gnews_off_topic", "emitted_cache")


def blocked_record(item, layer: str, detail: str = "") -> dict:
    """One gathered item that never reached `gathered_items.json["items"]`.

    Persisted under the additive top-level key `blocked_items`, so the archive can
    answer "擋得對嗎" item by item (Q2 缺席偵測)."""
    summary = item.summary or ""
    return {
        "title": item.title,
        "url": item.url,
        "source": item.source,
        "published": item.published.strftime("%m/%d %H:%M UTC") if item.published else "",
        "score": item.score,
        "score_unit": item.score_unit,
        "summary": summary[:BLOCKED_SUMMARY_MAX],
        "dedup_key": item.dedup_key,
        "blocked_by": layer,
        "blocked_detail": detail,
    }


def write_funnel_record(path, date, mode, lookback_hours, source_status,
                        filtered_items, emitted_items) -> None:
    """Append one JSON line of per-source funnel stats to `path`.

    Best-effort: any failure is logged as a warning and never interrupts the
    main pipeline.
    """
    logger = logging.getLogger(__name__)
    try:
        registered = list(source_status.keys())
        sources = {
            name: {
                "ok": bool(status.get("ok", False)),
                "gathered": int(status.get("count", 0)),
                "filtered": 0,
                "emitted": 0,
            }
            for name, status in source_status.items()
        }
        for stage, items in (("filtered", filtered_items), ("emitted", emitted_items)):
            for prefix, n in _count_by_prefix(items).items():
                name = _map_prefix_to_registered(prefix, registered)
                if name is None:
                    bucket = sources.setdefault(
                        "_unmapped",
                        {"ok": None, "gathered": 0, "filtered": 0, "emitted": 0},
                    )
                    bucket[stage] += n
                else:
                    sources[name][stage] += n
        record = {
            "date": date if isinstance(date, str) else date.isoformat(),
            "run_ts": datetime.now(tz=timezone.utc).isoformat(),
            "mode": mode,
            "lookback_hours": lookback_hours,
            "sources": sources,
            "totals": {
                "gathered": sum(s.get("gathered", 0) for s in sources.values()),
                "filtered": len(filtered_items),
                "emitted": len(emitted_items),
            },
        }
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception as e:
        logger.warning("source funnel 統計寫入失敗（不影響主流程）: %s", e)


def check_gap_lookback(target_date: date, news_dir=NEWS_DIR) -> str | None:
    """Return reason string if yesterday's digest is missing/empty (gap to cover),
    else None. Used to auto-extend LOOKBACK_HOURS to 50 on gather-only runs."""
    yesterday_file = news_dir / f"{(target_date - timedelta(days=1)).isoformat()}.md"
    if not yesterday_file.exists():
        return f"昨日日報 {yesterday_file.name} 不存在"
    try:
        if "今日無新增資訊" in yesterday_file.read_text(encoding="utf-8"):
            return f"昨日日報 {yesterday_file.name} 為空（今日無新增資訊）"
    except Exception:
        pass
    return None


GATHER_OVERLAP_HOURS = 2        # 與上次抓料重疊，容納文章晚一點才進索引；重複的由 emitted-cache 擋
MAX_GATHER_LOOKBACK_HOURS = 168


def hours_since_last_gather(now: datetime, funnel_file=None) -> float | None:
    """距上一次 gather 幾小時（讀 source_funnel.jsonl 的 run_ts）；沒有可用紀錄回 None。

    backfill 只抓指定日、不更新 emitted-cache，不算數。壞行略過。
    """
    try:
        lines = Path(funnel_file or _cfg.FUNNEL_FILE).read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    for line in reversed(lines):
        try:
            record = json.loads(line)
            if record["mode"] != "gather":
                continue
            hours = (now - datetime.fromisoformat(record["run_ts"])).total_seconds() / 3600
        except (ValueError, KeyError, TypeError):
            continue
        if hours >= 0:
            return hours
    return None


def gather_lookback(base: int, gap_reason: str | None, since_last: float | None) -> int:
    """本次抓料要回看幾小時：至少 base，且一定蓋到上一次抓料的時間點。

    抓料的觸發時間不固定（排程延遲、雲端班次重試），固定時窗在間隔變長時會漏掉中間那段。
    """
    hours = max(base, 50) if gap_reason else base
    if since_last is not None:
        hours = max(hours, min(math.ceil(since_last) + GATHER_OVERLAP_HOURS, MAX_GATHER_LOOKBACK_HOURS))
    return hours


def main() -> None:
    args = parse_args()
    setup_logging()
    logger = logging.getLogger(__name__)
    start = time.time()

    # ── Date / lookback setup ─────────────────────────────────────────────────
    until_dt: datetime | None = None
    if args.date:
        target_date = date.fromisoformat(args.date)
        since_dt = datetime.combine(target_date, dt_time.min, tzinfo=timezone.utc)
        until_dt = since_dt + timedelta(days=1)
        now_utc = datetime.now(tz=timezone.utc)
        lookback = math.ceil((now_utc - since_dt).total_seconds() / 3600) + 1
        _cfg.LOOKBACK_HOURS = lookback
        logger.info(
            "=== News aggregator run started (backfill %s, lookback=%dh) ===",
            args.date, lookback,
        )
    else:
        target_date = date.today()
        logger.info("=== News aggregator run started ===")

    if args.confirm_digest:
        gather_path = LOG_DIR.parent / "gathered_items.json"
        gathered = json.loads(gather_path.read_text(encoding="utf-8"))
        # Pass the whole record, not just the URL: change-detection items were cached
        # under their dedup_key, and confirming them under the bare URL would leave the
        # real entry unconfirmed forever (re-offered every run). Items written before
        # dedup_key existed simply lack the field and fall back to the URL.
        all_urls = [
            {"url": it["url"], "dedup_key": it.get("dedup_key", "")}
            for it in gathered.get("items", []) if it.get("url")
        ]

        # 確認的判準是「這批原料有沒有真的被 pipeline 處理過」，不是「有沒有印進
        # 日報」。日報只留讀者要讀的重點，本來就會篩掉一部分；被篩掉的條目仍會
        # 經由 `scripts/list_digest_omissions.py` 進入 wiki ingest 的分類與派工，
        # 由記者判斷收不收（見 `.claude/skills/wiki-ingest/SKILL.md`）。
        #
        # 2026-07-25 曾短暫改成「只確認出現在日報裡的 URL」，但那會讓每天被日報
        # 篩掉的條目永遠處於未確認狀態、日復一日被重新提供，直到 14 天 TTL 過期
        # ——是 churn 而不是保護。真正該保證的是 wiki 看得到全量，已改在 ingest
        # 的輸入端解決。
        digest_path = NEWS_DIR / f"{target_date.isoformat()}.md"
        if digest_path.exists():
            urls = all_urls
        else:
            # 日報不存在就代表沒有任何一則真的露出過，一則都不該確認
            urls = []
            logger.warning(
                "--confirm-digest: 找不到 %s，不確認任何項目（全部保留待下次提供）",
                digest_path.name,
            )

        cache = confirm_digest(load_cache(), urls, today=target_date)
        save_cache(cache)
        logger.info("--confirm-digest: confirmed %d item(s) from %s", len(urls), gather_path)
        return

    if args.gather_only:
        # Gap recovery: if yesterday's digest is missing or empty, extend the
        # lookback window to cover the hole left by a failed previous run.
        #
        # 2026-07-25: this block used to sit *inside* the --confirm-digest branch
        # above, after its `return` — i.e. unreachable dead code, so gap recovery
        # never ran once since it was written. The exact scenario it exists for
        # (cloud routine missed a day → next day's gather should widen the window
        # to cover the hole) was therefore silently unprotected. Covered by
        # tests/test_gap_lookback.py so it cannot regress into the same shape.
        gap_reason = check_gap_lookback(target_date)
        since_last = None if args.date else hours_since_last_gather(datetime.now(tz=timezone.utc))
        lookback = gather_lookback(_cfg.LOOKBACK_HOURS, gap_reason, since_last)
        if lookback > _cfg.LOOKBACK_HOURS:
            logger.info("回看時窗 %dh → %dh（%s；距上次抓料 %s）", _cfg.LOOKBACK_HOURS, lookback,
                        gap_reason or "昨日日報正常",
                        "不明" if since_last is None else f"{since_last:.1f}h")
            _cfg.LOOKBACK_HOURS = lookback

    NEWS_DIR.mkdir(parents=True, exist_ok=True)

    sources = [
        ("Anthropic Blog", AnthropicBlog()),
        ("Anthropic Status", AnthropicStatus()),
        ("GitHub", GitHubReleases()),
        ("GitHub Issues", GitHubIssues()),
        ("Hacker News", HackerNews()),
        ("HN Repo Bridge", HNRepoBridge()),
        ("Google News", GoogleNews()),
        ("dev.to", DevTo()),
        ("Claude API Release Notes", ApiDocs()),
        ("Claude Changelog", ClaudeChangelog()),
        ("Blogroll", Blogroll()),
        ("Official Docs", OfficialDocsWatch()),
        ("Official Skills", OfficialSkillsRepos()),
        ("Build Flags", BuildFlagsWatch()),
        ("Topic Watch", TopicWatch()),
    ]

    all_items = []
    source_status: dict[str, dict] = {}

    def _fetch_source(name_source: tuple) -> tuple[str, list]:
        name, source = name_source
        return name, source.fetch()

    source_modules = {name: type(source).__module__ for name, source in sources}
    fetch_errors = _FetchErrorCounter()
    sources_logger = logging.getLogger("news_aggregator.sources")
    sources_logger.addHandler(fetch_errors)

    with ThreadPoolExecutor(max_workers=len(sources)) as pool:
        futures = {pool.submit(_fetch_source, ns): ns[0] for ns in sources}
        for fut in as_completed(futures):
            name = futures[fut]
            try:
                _, items = fut.result()
                all_items.extend(items)
                errors = fetch_errors.counts.get(source_modules[name], 0)
                ok = fetch_succeeded(items, errors)
                source_status[name] = {"ok": ok, "count": len(items)}
                if not ok:
                    logger.warning("%s: 0 則且有 %d 次抓取錯誤，標為來源失敗", name, errors)
                logger.info("%s: %d item(s)", name, len(items))
                _warn_if_scores_all_zero(name, items, logger)
            except Exception as e:
                source_status[name] = {"ok": False, "count": 0}
                logger.warning("%s: fetch raised unexpected exception: %s", name, e)

    sources_logger.removeHandler(fetch_errors)

    blocked: list[tuple] = []  # (item, layer, detail) — 每個丟條目的步驟都記一筆
    deduped = deduplicate(all_items, dropped=blocked)
    logger.info("After dedup: %d items (was %d)", len(deduped), len(all_items))

    # Backfill: drop articles published AFTER the target day ends
    if until_dt is not None:
        before_clip = len(deduped)
        kept_in_window = [it for it in deduped if it.published is None or it.published < until_dt]
        _kept_ids = {id(it) for it in kept_in_window}
        blocked.extend((it, "after_window", "") for it in deduped if id(it) not in _kept_ids)
        deduped = kept_in_window
        logger.info("Clipped to %s window: %d → %d items", args.date, before_clip, len(deduped))

    try:
        enriched = enrich(deduped)
    except Exception:  # enrichment 是加值步驟，任何例外都不得讓抓料整批失敗
        logger.exception("Enrichment crashed; continuing with un-enriched items")
        enriched = deduped
    logger.info("Enrichment done: %d items", len(enriched))

    filtered = filter_relevant(enriched, dropped_out=blocked)
    logger.info("After relevance filter: %d items", len(filtered))
    relevance_filtered = filtered  # snapshot for funnel stats (pre emitted-cache)

    if args.gather_only:
        # Cross-run dedup: drop items already emitted in a previous digest,
        # unless their score re-ignited (>= 2x and +10 since last emit).
        # Backfill runs (--date) must NOT touch the cache: they'd wrongly
        # drop items against a cache built from today's dates, and would
        # pollute the cache with the backfilled (past) date on save.
        updated_cache = None
        if args.gather_only and not args.date:
            emitted = prune_expired(load_cache(), today=target_date)
            before_cache = len(filtered)
            filtered, updated_cache = filter_new_or_reignited(
                filtered, emitted, today=target_date, dropped=blocked)
            logger.info("Emitted-cache filter: %d → %d items", before_cache, len(filtered))
        else:
            logger.info("Emitted-cache filter: skipped for backfill (--date %s)", args.date)

        # Write gathered items to JSON for Claude session to analyse
        out = {
            "date": target_date.isoformat(),
            "article_count": len(filtered),
            "source_status": source_status,
            "items": [
                {
                    "title":     it.title,
                    "url":       it.url,
                    "source":    it.source,
                    "published": it.published.strftime("%m/%d %H:%M UTC") if it.published else "",
                    "score":     it.score,
                    "score_unit": it.score_unit,
                    "source_count": it.source_count,
                    "summary":   it.summary or "",
                    "category":  it.category,
                    # Non-empty = fetched for a specific wiki page, not by Claude/Anthropic
                    # relevance. Step 1b renders these in their own digest section and the
                    # wiki-ingest editor routes them by this slug. Additive field: existing
                    # readers of gathered_items.json are unaffected.
                    "topic":     it.topic,
                    # Empty for normal items. Change-detection sources put
                    # "<url>#<content-hash>" here; --confirm-digest must confirm under
                    # this exact key, not the bare URL — see emitted_cache.cache_key.
                    "dedup_key": it.dedup_key,
                    # Every other source that also covered this item (dedup discards
                    # their copies). `source` alone would credit the story to whichever
                    # source outranked the rest — see _count_by_prefix. Reporters use
                    # this to file one 來源歸因 row per contributing source.
                    "contributors": list(it.contributors),
                }
                for it in filtered
            ],
            # Additive: every item gathered but NOT in `items`, with the layer that
            # blocked it. `items` stays exactly the to-classify list (readers such as
            # check_classification_log iterate it); this key is for audit only.
            "blocked_items": [blocked_record(it, layer, detail) for it, layer, detail in blocked],
        }
        gather_path = LOG_DIR.parent / "gathered_items.json"
        gather_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        logger.info("--gather-only: wrote %d items to %s", len(filtered), gather_path)
        # Persist emitted cache only after the output JSON was written successfully.
        # Skipped entirely for backfill runs — see cache-skip comment above.
        if updated_cache is not None:
            save_cache(updated_cache)
        write_funnel_record(
            _cfg.FUNNEL_FILE, target_date,
            "backfill" if args.date else "gather",
            _cfg.LOOKBACK_HOURS, source_status,
            relevance_filtered, filtered,
        )
        elapsed = time.time() - start
        logger.info("=== Gather complete: %d items / %d sources / %.1fs ===", len(filtered), len(sources), elapsed)
        return

    write_funnel_record(
        _cfg.FUNNEL_FILE, target_date,
        "backfill" if args.date else "render",
        _cfg.LOOKBACK_HOURS, source_status,
        relevance_filtered, filtered,
    )

    digest_path, is_fallback = render(filtered, target_date, source_status)
    logger.info("Digest written: %s", digest_path)

    if is_fallback:
        logger.warning("Digest is fallback (plain list) — skipping git push")
    else:
        try:
            commit_and_push(digest_path)
        except GitError as e:
            logger.warning("Git push skipped: %s", e)

    elapsed = time.time() - start
    logger.info("=== Run complete: %d items / %d sources / %.1fs ===", len(deduped), len(sources), elapsed)


if __name__ == "__main__":
    main()
