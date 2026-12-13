"""dispatch_and_wait.py — 產物不在 origin/master 就觸發產它的 GitHub Actions workflow，並等它落地。

`ensure_gathered.py`（每日抓料）與 `ensure_linkcheck.py`（每週死鏈報告）共用的本體。兩邊的形狀
相同：網路工作只能在 Actions 跑，下游的雲端班次要用它的產物，而 GitHub 的 schedule 派工延遲
沒有上限可用（2026-12 到 +17 小時），所以由下游當場發 `workflow_dispatch`。

呼叫端提供「哪支 workflow、產物在哪個路徑、內容怎樣才算到齊」，其餘在這裡。
"""
from __future__ import annotations

import json
import re
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

LANDED, FAILED, PENDING = 0, 1, 2
WAIT_SECONDS = 480   # 單次等待上限。須小於 Bash 工具單次上限 10 分鐘
POLL_SECONDS = 20


@dataclass(frozen=True)
class Target:
    workflow: str                          # 檔名，如 daily-gather.yml
    path: str                              # 產物的 repo 相對路徑
    ready: Callable[[str | None], bool]    # 產物內容是否到齊
    label: str                             # 印給人看的名稱，如「當日抓料」

    @property
    def name(self) -> str:
        return self.workflow.rsplit(".", 1)[0]


def _run(cmd: list[str], timeout: int = 60) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        return subprocess.CompletedProcess(cmd, 1, "", f"{type(e).__name__}: {e}")


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return _run(["git", "-C", str(repo), *args])


def in_worktree(repo: Path, target: Target) -> bool:
    try:
        return target.ready((repo / target.path).read_text(encoding="utf-8"))
    except OSError:
        return False


def on_origin(repo: Path, target: Target) -> bool:
    _git(repo, "fetch", "--quiet", "origin", "master")
    r = _git(repo, "show", f"origin/master:{target.path}")
    return r.returncode == 0 and target.ready(r.stdout)


def repo_slug(repo: Path) -> str | None:
    m = re.search(r"([\w.-]+/[\w.-]+?)(?:\.git)?/?$", _git(repo, "remote", "get-url", "origin").stdout.strip())
    return m.group(1) if m else None


class Actions:
    """workflow 的觸發與查詢。走 REST（雲端環境擋 GraphQL，`gh workflow run` 不可用）。"""

    def __init__(self, slug: str, workflow: str):
        self.base = f"repos/{slug}/actions/workflows/{workflow}"

    def runs(self) -> list[dict] | None:
        """近期 run 的 [{id, status, conclusion}]；查不到回 None。"""
        r = _run(["gh", "api", f"{self.base}/runs?per_page=10"])
        try:
            return json.loads(r.stdout)["workflow_runs"] if r.returncode == 0 else None
        except (ValueError, KeyError, TypeError):
            return None

    def dispatch(self) -> str | None:
        """觸發一次；成功回 None，失敗回錯誤訊息。"""
        r = _run(["gh", "api", "-X", "POST", f"{self.base}/dispatches", "-f", "ref=master"])
        return None if r.returncode == 0 else ((r.stderr or r.stdout).strip()[:200] or f"gh exit {r.returncode}")


def _land(repo: Path, target: Target) -> int:
    r = _git(repo, "merge", "--ff-only", "origin/master")
    if r.returncode != 0 or not in_worktree(repo, target):
        print(f"❌ {target.label}已在 origin/master，但本機 master 無法快轉：{(r.stderr or '').strip()[:200]}")
        return FAILED
    print(f"✅ {target.label}已就緒：{target.path}")
    return LANDED


def ensure(repo: Path, target: Target, actions=None, wait: float = WAIT_SECONDS,
           poll: float = POLL_SECONDS, sleep=time.sleep, refuse: str | None = None) -> int:
    """LANDED 產物已在工作樹｜FAILED 沒拿到｜PENDING 等到上限，run 還沒結束（再呼叫一次會接著等）。

    refuse：產物不在 origin 時，若觸發也補不了，呼叫端給的理由；有值就不觸發。
    """
    if _git(repo, "symbolic-ref", "-q", "--short", "HEAD").stdout.strip() != "master":
        print(f"❌ 目前不在 master，不觸發 {target.name}（分支歸位見 scripts/cloud_bootstrap.py）")
        return FAILED
    if on_origin(repo, target):
        return _land(repo, target)
    if refuse:
        print(f"❌ {refuse}")
        return FAILED
    if actions is None:
        slug = repo_slug(repo)
        if not slug:
            print(f"❌ 從 origin 讀不出 owner/repo，無法觸發 {target.name}")
            return FAILED
        actions = Actions(slug, target.workflow)

    before = actions.runs() or []
    watching = {r["id"] for r in before if r.get("status") != "completed"}
    known = {r["id"] for r in before}
    if watching:
        print(f"⏳ {target.name} 已有一班在排隊或執行，不重複觸發，等它落地")
    else:
        err = actions.dispatch()
        if err:
            print(f"❌ 觸發 {target.name} 失敗：{err}")
            return FAILED
        print(f"🚀 已觸發 {target.name}，等{target.label}落地")

    waited = 0.0
    while waited < wait:
        sleep(poll)
        waited += poll
        # 先查 run 再 fetch：push 發生在 run 結束之前，順序反過來會把剛落地的誤判成失敗
        runs = actions.runs() or []
        if on_origin(repo, target):
            return _land(repo, target)
        mine = [r for r in runs if r["id"] in watching or r["id"] not in known]
        if mine and all(r.get("status") == "completed" for r in mine):
            print(f"❌ {target.name} 已結束（{mine[0].get('conclusion')}）但{target.label}沒有落地，"
                  f"run id {mine[0]['id']}")
            return FAILED
    print(f"⏳ 等了 {int(waited)} 秒，{target.name} 仍未落地")
    return PENDING
