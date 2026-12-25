// CLAUDE NEWS · LLM-WIKI — app.js

(function () {
  'use strict';

  const $ = s => document.querySelector(s);
  const $$ = s => document.querySelectorAll(s);
  let rendered = { today: false, wiki: false, archive: false, about: false, weekly: false, map: false };
  // 各分頁首次渲染的 promise（非同步渲染的分頁要等它完成才能還原捲動位置）
  const viewReady = {};

  // ── On-demand fetch caches ───────────────────────────────────────────────────
  const _wikiCache   = {};   // id   → full wiki object
  const _digestCache = {};   // date → full digest object
  const _weeklyCache = {};   // week id → full weekly object

  async function fetchWiki(id) {
    if (_wikiCache[id]) return _wikiCache[id];
    const res = await fetch(`data/wiki/${encodeURIComponent(id)}.json`);
    if (!res.ok) throw new Error(`wiki/${id}: HTTP ${res.status}`);
    const data = await res.json();
    _wikiCache[id] = data;
    return data;
  }

  async function fetchDigest(date) {
    if (_digestCache[date]) return _digestCache[date];
    const res = await fetch(`data/digest/${encodeURIComponent(date)}.json`);
    if (!res.ok) throw new Error(`digest/${date}: HTTP ${res.status}`);
    const data = await res.json();
    _digestCache[date] = data;
    return data;
  }

  async function fetchWeekly(id) {
    if (_weeklyCache[id]) return _weeklyCache[id];
    const res = await fetch(`data/weekly/${encodeURIComponent(id)}.json`);
    if (!res.ok) throw new Error(`weekly/${id}: HTTP ${res.status}`);
    const data = await res.json();
    _weeklyCache[id] = data;
    return data;
  }

  function setDetailLoading(msg) {
    const el = $('#detail-content');
    if (el) el.innerHTML =
      `<div style="padding:60px;text-align:center;color:var(--fg-3);font-family:var(--font-body);font-size:var(--fs-small)">${msg}</div>`;
  }

  // ── Sort state ───────────────────────────────────────────────────────────────
  // Knowledge-base list defaults to 最新新聞 desc (falls back to lastUpdated /
  // startDate / firstSeen when a page has no news-driven update yet). Users can
  // also switch to 名稱 asc via the sort bar.
  let kbSort = { key: 'lastNewsUpdated', dir: 'desc' };

  const KB_SORT_OPTIONS = [
    { key: 'lastNewsUpdated', label: '最新新聞' },
    { key: 'name',            label: '名稱' },
    { key: 'kbType',          label: '型別' },
  ];

  function buildSortBar(containerId, options, state, onSort) {
    const bar = $('#' + containerId);
    if (!bar) return;
    bar.innerHTML = `<span class="sort-bar__label">排序</span>` +
      options.map(({ key, label }) => {
        const active = state.key === key;
        const arrow  = active ? (state.dir === 'desc' ? ' ↓' : ' ↑') : '';
        return `<button class="sort-btn${active ? ' is-active' : ''}" onclick="${onSort}('${key}')">${esc(label)}${active ? `<span class="sort-btn__arrow">${arrow}</span>` : ''}</button>`;
      }).join('');
  }

  window.setSortKb = function (key) {
    if (kbSort.key === key) {
      kbSort.dir = kbSort.dir === 'desc' ? 'asc' : 'desc';
    } else {
      kbSort.key = key;
      kbSort.dir = (key === 'name' || key === 'kbType') ? 'asc' : 'desc';
    }
    buildSortBar('sort-bar-kb', KB_SORT_OPTIONS, kbSort, 'setSortKb');
    renderKbRows();
  };

  // slugs that are presented as "對照" (comparison/tracker) pages rather than
  // a plain entity/topic — purely a presentation-layer label, data layer untouched
  const KB_COMPARISON_SLUGS = ['model-comparison', 'anthropic-commitments', 'feature-radar', 'official-community-gap'];

  const KB_TYPE_LABEL = { entity: '檔案', topic: '議題', comparison: '對照', weekly: '週更' };
  function kbTypeOf(item) {
    return KB_COMPARISON_SLUGS.includes(item.id) ? 'comparison' : item._kbBaseType;
  }
  // Sort-only grouping: weekly-cadence pages (updateFreq set) cluster into their
  // own group regardless of underlying entity/topic/comparison type. Display-layer
  // kbTypeOf() above is untouched — this only feeds the kbType sort comparator.
  function kbSortGroupOf(item) {
    return isWeeklyCadence(item) ? 'weekly' : kbTypeOf(item);
  }
  // 週更判準只有這一份：有更新頻率欄且不是每日（「週更」篩選、列表型別 pill、型別排序共用）。
  // 2026-10-23 修：原本 pill 與排序只看「有沒有更新頻率」，每日快照頁也被標成週更，與篩選器不一致
  function isWeeklyCadence(item) {
    return !!item.updateFreq && !/每日/.test(item.updateFreq);
  }

  // Status sort priority (lower = higher priority / shown first in desc)
  const STATUS_PRIORITY = { active:0, ongoing:0, '公開測試版':1, monitoring:1, warn:2, '秘密開發中':2, '測試中（未公開）':2, rumoured:3, resolved:4, deprecated:5 };
  // 同是 active 的模型頁，依身分再分先後（與列表上印的字一致）
  const MODEL_ROLE_RANK = { '前代': 0.2, 'Legacy': 0.4, '限定機構': 0.6 };
  function statusPriority(s) {
    const k = (s || '').toLowerCase().trim();
    for (const [pat, v] of Object.entries(STATUS_PRIORITY)) {
      if (k.includes(pat.toLowerCase())) return v;
    }
    return 3;
  }

  function sortItems(items, key, dir) {
    return [...items].sort((a, b) => {
      let av, bv;
      if (key === 'status') {
        av = statusPriority(a.status) + (MODEL_ROLE_RANK[a.modelRole] || 0);
        bv = statusPriority(b.status) + (MODEL_ROLE_RANK[b.modelRole] || 0);
      } else if (key === 'kbType') {
        av = kbSortGroupOf(a);
        bv = kbSortGroupOf(b);
      } else if (key === 'lastUpdated') {
        av = a.lastUpdated || a.startDate || a.firstSeen || '';
        bv = b.lastUpdated || b.startDate || b.firstSeen || '';
      } else if (key === 'lastNewsUpdated') {
        av = listDate(a);
        bv = listDate(b);
      } else {
        av = (a[key] || '').toLowerCase();
        bv = (b[key] || '').toLowerCase();
      }
      const cmp = av < bv ? -1 : av > bv ? 1 : 0;
      // date fields default desc; missing dates sort to end
      const emptyLast = (!a[key] ? 1 : 0) - (!b[key] ? 1 : 0);
      if (emptyLast !== 0) return emptyLast;
      // kbType groups (含週更自成一組) sort by name within a tied group
      if (key === 'kbType' && cmp === 0) {
        const an = (a.name || a.id || '').toLowerCase();
        const bn = (b.name || b.id || '').toLowerCase();
        const nameCmp = an < bn ? -1 : an > bn ? 1 : 0;
        return dir === 'asc' ? nameCmp : -nameCmp;
      }
      return dir === 'asc' ? cmp : -cmp;
    });
  }

  // ── Domain filter ────────────────────────────────────────────────────────────
  let activeDomain = 'all';

  window.setDomainFilter = function (domain) {
    activeDomain = domain;
    // Update chip active state
    document.querySelectorAll('.domain-chip[data-domain]').forEach(btn => {
      btn.classList.toggle('domain-chip--active', btn.dataset.domain === domain);
    });
    renderKbRows();
  };

  // ── Theme toggle ────────────────────────────────────────────────────────────
  window.toggleTheme = function () {
    const root = document.documentElement;
    const next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    localStorage.setItem('claude-news-theme', next);
  };

  // ── Tab switch ──────────────────────────────────────────────────────────────
  // showView 只負責「顯示哪一個分頁」；換頁一律走下方 hash 路由（go → route），
  // 公開的 switchView 也只是推一筆路由，網址、上一頁／下一頁與捲動還原才有單一入口。
  function showView(id) {
    $$('.view').forEach(v => v.classList.remove('is-active'));
    $$('.nav__link').forEach(l => l.classList.toggle('is-active', l.dataset.view === id));
    const view = $('#view-' + id);
    if (view) view.classList.add('is-active');
    window.scrollTo(0, 0);

    if (id === 'today'   && !rendered.today)   { viewReady.today  = renderLatestDigest(); rendered.today   = true; }
    if (id === 'wiki'    && !rendered.wiki)     { renderWiki();         rendered.wiki    = true; }
    if (id === 'archive' && !rendered.archive)  { renderArchive();      rendered.archive = true; }
    if (id === 'about'   && !rendered.about)    { renderTransparency(); rendered.about   = true; }
    if (id === 'weekly'  && !rendered.weekly)   { viewReady.weekly = renderWeekly(); rendered.weekly  = true; }
    if (id === 'map'     && !rendered.map)      { renderMap();          rendered.map     = true; }
    return viewReady[id];
  }
  window.switchView = function (id) { go('#/' + id); };

  // ── Hash 路由 ────────────────────────────────────────────────────────────────
  // #/today #/wiki #/archive #/weekly #/map #/about
  // #/wiki/<頁id>[/<錨點>]（錨點＝標題原文，encodeURIComponent，可含中文與空白）
  // #/daily/<YYYY-MM-DD>  #/weekly/<YYYY-Www>
  // 舊式 #YYYY-MM-DD／#YYYY-Www（典藏與週報列原本的假 href）就地改寫成新路由。
  // 每筆歷史紀錄的 state 帶 {k, depth, prev}：k 是捲動位置記憶的鍵（存 sessionStorage，
  // 重新整理也還原）、depth 判斷「返回」鈕有沒有站內歷史可退、prev 是上一筆的名稱（返回鈕文字）。
  const ROUTE_VIEWS = ['today', 'wiki', 'archive', 'weekly', 'map', 'about'];
  const VIEW_LABEL = { today: '今日摘要', wiki: 'Wiki 知識庫', archive: '典藏', weekly: '週報', map: '地圖', about: '關於' };
  const SCROLL_MEM_KEY = 'claude-news-scroll';

  function parseRoute(hash) {
    const h = String(hash || '').replace(/^#/, '');
    if (!h || h === '/') return { view: 'today' };
    if (/^\d{4}-\d{2}-\d{2}$/.test(h)) return { view: 'daily', id: h, legacy: true };
    if (/^\d{4}-W\d{2}$/.test(h)) return { view: 'weekly-issue', id: h, legacy: true };
    if (h[0] !== '/') return null;
    const dec = s => { try { return decodeURIComponent(s); } catch (e) { return s; } };
    const seg = h.slice(1).split('/');
    const head = seg[0];
    if (head === 'wiki' && seg[1]) {
      return { view: 'page', id: dec(seg[1]), anchor: seg.length > 2 ? dec(seg.slice(2).join('/')) : '' };
    }
    if (head === 'daily' && /^\d{4}-\d{2}-\d{2}$/.test(seg[1] || '')) return { view: 'daily', id: seg[1] };
    if (head === 'weekly' && /^\d{4}-W\d{2}$/.test(seg[1] || '')) return { view: 'weekly-issue', id: seg[1] };
    if (ROUTE_VIEWS.includes(head) && seg.length === 1) return { view: head };
    return null;
  }

  function routeHash(r) {
    if (r.view === 'page') return '#/wiki/' + encodeURIComponent(r.id) + (r.anchor ? '/' + encodeURIComponent(r.anchor) : '');
    if (r.view === 'daily') return '#/daily/' + r.id;
    if (r.view === 'weekly-issue') return '#/weekly/' + r.id;
    return '#/' + r.view;
  }

  let scrollMem = {};
  try { scrollMem = JSON.parse(sessionStorage.getItem(SCROLL_MEM_KEY) || '{}') || {}; } catch (e) { scrollMem = {}; }
  let curEntry = null;     // 目前這筆歷史紀錄 {k, depth, prev}
  let curRoute = null;     // parseRoute 結果
  let lastHash = null;     // 已處理過的 hash（hashchange 與 popstate 去重）
  let routeSeq = 0;        // 非同步渲染的世代號：晚到的舊渲染一律作廢
  let currentDetail = '';  // #detail-content 目前裝的是哪一頁（同頁換錨點不重畫）

  function newEntryKey() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }
  function saveScroll() { if (curEntry) scrollMem[curEntry.k] = Math.round(window.scrollY); }
  function persistScroll() {
    try {
      const keys = Object.keys(scrollMem);
      if (keys.length > 300) keys.slice(0, keys.length - 300).forEach(k => { delete scrollMem[k]; });
      sessionStorage.setItem(SCROLL_MEM_KEY, JSON.stringify(scrollMem));
    } catch (e) { /* 無痕模式等：只在本頁存活期間記得 */ }
  }

  function routeLabel(r) {
    if (!r) return '';
    if (r.view === 'page') return wikiPageName(r.id) || r.id;
    if (r.view === 'daily') return `${r.id} 日報`;
    if (r.view === 'weekly-issue') return r.id;
    return VIEW_LABEL[r.view] || '';
  }

  function defaultBackView(r) {
    return r && r.view === 'daily' ? 'archive' : r && r.view === 'weekly-issue' ? 'weekly' : 'wiki';
  }

  // 站內換頁的唯一入口。同一個 hash 再點一次＝重新落點（例如目錄同一節再點），不另推歷史。
  function go(hash) {
    if (!hash) return;
    if (hash === location.hash) { route({ fresh: true }); return; }
    saveScroll();
    persistScroll();
    const state = { k: newEntryKey(), depth: (curEntry ? curEntry.depth : 0) + 1, prev: routeLabel(curRoute) };
    try { history.pushState(state, '', hash); } catch (e) { location.hash = hash; return; }
    route({ fresh: true });
  }

  function restoreScroll(y, seq) {
    const apply = () => { if (seq === routeSeq) window.scrollTo(0, y); };
    apply();
    // 非同步區塊（表格增強、頁底區塊）可能還在撐高度：差太多就補兩次
    if (Math.abs(window.scrollY - y) > 2) { setTimeout(apply, 120); setTimeout(apply, 400); }
  }

  function route(opts = {}) {
    const hash = location.hash;
    lastHash = hash;
    let st = history.state;
    if (!st || !st.k) {
      // 手動改網址、沒被攔到的 <a href="#/…">、或首次載入：補一筆 state
      st = { k: newEntryKey(), depth: curEntry ? curEntry.depth + 1 : 0, prev: curEntry ? routeLabel(curRoute) : '' };
      try { history.replaceState(st, ''); } catch (e) { /* ignore */ }
    }
    curEntry = { k: st.k, depth: st.depth || 0, prev: st.prev || '' };
    const saved = opts.fresh ? null : scrollMem[st.k];
    const r = parseRoute(hash) || { view: 'today' };
    if (r.legacy) {
      try { history.replaceState(st, '', routeHash(r)); } catch (e) { /* ignore */ }
      lastHash = location.hash;
    }
    curRoute = r;
    closePeek();
    const seq = ++routeSeq;
    const settle = () => {
      if (seq !== routeSeq) return;
      if (saved != null) restoreScroll(saved, seq);
      else if (r.anchor && !scrollToAnchor(r.anchor)) setTimeout(() => { if (seq === routeSeq) scrollToAnchor(r.anchor); }, 80);
    };
    if (ROUTE_VIEWS.includes(r.view)) {
      Promise.resolve(showView(r.view)).then(settle, settle);
      return;
    }
    updateBackLabel(r);
    let p;
    if (r.view === 'page') p = renderWikiPage(r.id, wikiTypeOf(r.id), seq);
    else if (r.view === 'daily') p = renderDigestPage(r.id, seq);
    else p = renderWeeklyPage(r.id, seq);
    Promise.resolve(p).then(settle, settle);
  }

  function updateBackLabel(r) {
    const lbl = $('#detail-back-label');
    if (!lbl) return;
    const hasHistory = curEntry && curEntry.depth > 0;
    const full = hasHistory ? (curEntry.prev || '上一頁') : VIEW_LABEL[defaultBackView(r)];
    lbl.textContent = full.length > 14 ? full.slice(0, 13) + '…' : full;
    lbl.parentElement && lbl.parentElement.setAttribute('title', `返回：${full}`);
  }

  window.addEventListener('hashchange', () => { if (location.hash !== lastHash) route(); });
  window.addEventListener('popstate', () => {
    const st = history.state;
    if (st && curEntry && st.k !== curEntry.k && location.hash === lastHash) route();
  });
  window.addEventListener('scroll', saveScroll, { passive: true });
  window.addEventListener('pagehide', () => { saveScroll(); persistScroll(); });

  // 站內 <a href="#/…">：攔下來走 go（同步存捲動位置再換頁）；修飾鍵＝新分頁，交給瀏覽器。
  // 非路由的頁內錨點（關於頁的 #how、#limits）只捲動、不動網址，免得把目前路由洗掉；
  // wiki 單頁正文的頁內連結在渲染時就由 routeInPageLinks 改寫成 #/wiki/…，走上一條。
  document.addEventListener('click', e => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || a.target === '_blank') return;
    const href = a.getAttribute('href');
    if (href.startsWith('#/')) { e.preventDefault(); go(href); return; }
    let t = null;
    try { t = href.length > 1 && document.getElementById(decodeURIComponent(href.slice(1))); } catch (err) { t = null; }
    if (t) { e.preventDefault(); t.scrollIntoView(); }
  });

  // ── Helpers ─────────────────────────────────────────────────────────────────
  function esc(s) {
    if (s == null) return '';
    return String(s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  const DOW    = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  function dateParts(dateStr) {
    const p = dateStr.split('-');
    const dt = new Date(dateStr + 'T00:00:00Z');
    return {
      y:   p[0],
      m:   MONTHS[parseInt(p[1],10)-1] || '',
      d:   parseInt(p[2]||'0',10),
      dow: isNaN(dt) ? '' : DOW[dt.getUTCDay()],
    };
  }

  // 情緒徽章：單色 mono 符號取代平台 emoji（沿用既有 hairline chip 慣例）。
  // 同時比對 emoji 與中文詞──日報原始資料兩種格式皆可能出現（見 build_web.py 註解）。
  const SENTIMENT_MAP = [
    { match: /😊|正面/,     cls: 'positive', symbol: '+', text: '正面' },
    { match: /😤|負面/,     cls: 'negative', symbol: '−', text: '負面' },
    { match: /😐|中性/,     cls: 'neutral',  symbol: '~', text: '中性' },
    { match: /🤔|褒貶不一/, cls: 'mixed',    symbol: '?', text: '褒貶不一' },
  ];
  function sentimentHtml(raw) {
    if (!raw) return '';
    for (const { match, cls, symbol, text } of SENTIMENT_MAP) {
      if (match.test(raw)) {
        return `<span class="sentiment sentiment--${cls}" title="社群情緒：${text}">${symbol} ${text}</span>`;
      }
    }
    return `<span class="sentiment sentiment--neutral">${esc(raw)}</span>`;
  }

  const FOCUS_TAG_MAP = { '重大事件':'major','持續追蹤':'track','新工具':'tool','社群趨勢':'trend','風險警示':'risk','投資訊號':'market' };
  function focusTagCls(tag) { return FOCUS_TAG_MAP[tag.replace(/^\[|\]$/g, '')] || 'track'; }

  // ── 技術更新區摺疊 ────────────────────────────────────────────────────────────
  // 只有 breaking change／安全修補屬於「actionable」，預設展開；其餘收合，
  // 使用者點「顯示其餘 N 則」才展開。純渲染層判斷，不影響 build_web.py 資料結構。
  const TECH_ACTIONABLE_RE = /breaking change|breaking|安全性?修補|漏洞|CVE-|棄用|弃用|deprecat|vulnerab|hotfix|緊急修復|重大缺陷/i;
  function isActionableTechUpdate(s) {
    return TECH_ACTIONABLE_RE.test(`${s.title || ''} ${s.body || ''}`);
  }

  window.toggleSection = function (id, btn) {
    const el = document.getElementById(id);
    if (!el) return;
    const isHidden = el.hasAttribute('hidden');
    if (isHidden) {
      el.removeAttribute('hidden');
      btn.textContent = '收合';
    } else {
      el.setAttribute('hidden', '');
      btn.textContent = `顯示其餘 ${btn.dataset.count} 則`;
    }
  };

  function shortStatus(s) {
    return (s || '').replace(/[（(][^）)]*[）)]/g, '').trim();
  }

  // ── Status label 中文化 ──────────────────────────────────────────────────────
  // 純顯示層對映：資料層（data.js / wiki 檔案）維持英文原值不動。
  // 取「（」之前的主值查表；查不到表的值原樣顯示。
  const STATUS_LABEL = {
    active: '活躍', beta: '測試中', deprecated: '已棄用', acquired: '已收購',
    resolved: '已結案', ongoing: '進行中', monitoring: '觀察中',
  };

  // main value only (English, before "（"), lowercased+trimmed for lookup
  function statusMainKey(s) {
    return shortStatus(s).toLowerCase();
  }

  // parenthetical annotation, e.g. "monitoring（官方已說明，待驗證恢復）" → "官方已說明，待驗證恢復"
  function statusAnnotation(s) {
    const m = (s || '').match(/[（(]([^）)]*)[）)]/);
    return m ? m[1].trim() : '';
  }

  // 列表用：只顯示中文主值（不含補充說明）
  function statusLabelShort(s) {
    const key = statusMainKey(s);
    return STATUS_LABEL[key] || shortStatus(s);
  }

  // 詳頁用：中文主值（原補充說明），查不到表則原樣顯示完整字串
  function statusLabelFull(s) {
    const key = statusMainKey(s);
    const label = STATUS_LABEL[key];
    if (!label) return s || '';
    const anno = statusAnnotation(s);
    return anno ? `${label}（${anno}）` : label;
  }

  // 模型頁印身分（現行／前代／Legacy／限定機構，build_web.py build_model_lineup 算），
  // 因為 11 頁的狀態值全是 active，印出來分不出新舊；算不出身分的頁與其他頁型照舊印狀態。
  function statusPillHtml(item, full) {
    if (item.modelRole) return `<span class="pill pill--role${item.modelRole === '現行' ? ' is-current' : ''}">${esc(item.modelRole)}</span>`;
    if (full && !item.status) return '';
    return `<span class="pill pill--${item.pill}">${esc((full ? statusLabelFull : statusLabelShort)(item.status))}</span>`;
  }

  // ── Story HTML ───────────────────────────────────────────────────────────────
  // lean=true（讀者版日期的重點話題）：不畫來源標籤、UTC 時間、情緒符號——
  // 2026-09-12 使用者裁決「沒必要出現在頁面的字就不用出現」；歷史頁（lean=false）一字不動。
  function storyHtml(s, star = false, focusTag = '', lean = false) {
    // JS-side URL match (focusTag) takes priority; fall back to Python-computed focusTags
    const effectiveTag = focusTag || (s.focusTags && s.focusTags[0]) || '';
    const cls = star ? 'story story--star' : 'story';
    const focusBadge = effectiveTag
      ? `<span class="focus-tag focus-tag--${focusTagCls(effectiveTag)} story__focus-badge">${esc(effectiveTag)}</span>`
      : '';
    // 「已沉澱」徽章 — build_web.py 依 lastNewsUpdate 比對出的今日已沉澱 wiki 頁
    // 徽章字面是頁名（一則新聞沉澱進三頁時，三顆同名「已沉澱」分不出誰是誰）；「已沉澱」的說明留在 title
    const sedimentBadges = (s.sedimented || []).map(w => {
      const nm = w.name || pageInfo(w.id).name || w.id;
      return `<button type="button" class="sediment-chip" title="這則新聞的內容已整理進 wiki 頁「${esc(nm)}」，點擊開啟" onclick="event.stopPropagation();openWikiPage('${esc(w.id)}','${esc(w.pageType)}')">${esc(nm)}</button>`;
    }).join('');
    return `<div class="${cls}">
  <div class="story__title"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a>${focusBadge}${sedimentBadges}</div>
  ${s.body ? `<div class="story__body">${esc(s.body)}</div>` : ''}
  ${lean ? '' : `<div class="sourceline">
    ${s.source ? `<code>${esc(s.source)}</code>` : ''}
    ${s.time   ? `<span>· ${esc(s.time)}</span>` : ''}
    ${sentimentHtml(s.sentiment)}
  </div>`}
</div>`;
  }

  // ── 今日聚焦區塊（新聞式歷史頁與讀者版日期共用）──────────────────────────
  function focusSectionHtml(d) {
    if (!d.focus?.length) return '';
    const parts = [];
    parts.push(`<div class="section section--focus">
<div class="section__h"><span class="section__h-label">今 日 聚 焦</span><span class="section__h-en">today's focus</span><span class="section__h-count">${d.focus.length} items</span></div>
<ul class="focus-list">`);
    d.focus.forEach(f => {
      const cls = focusTagCls(f.tag);
      // 2026-09-04 使用者裁決：今日聚焦句尾不顯示來源連結（先改「來源 1、來源 2」為圖示，再裁決整個移除）。
      // markdown 的行內連結照留——6g 歸因覆蓋率靠它算；細節在下方各區條目自有原文連結。
      const refs = '';
      parts.push(`<li class="focus-item"><span class="focus-tag focus-tag--${cls}">${esc(f.tag)}</span><span>${esc(f.text)}</span>${refs}</li>`);
    });
    // 投資訊號：只有「判讀日＝本日、而且那天沒有讀者版日報」才有（build_web.py attach_market_signal）；
    // 有讀者版的日子，判讀是商業節裡的一條，免責句由 readerDigestHtml 印
    if (d.marketSignal) {
      parts.push(`<li class="focus-item focus-item--market"><span class="focus-tag focus-tag--market">投資訊號</span><span><button type="button" class="focus-item__link" onclick="openWikiPage('${esc(d.marketSignal.page || 'market-signals')}','topic')">${esc(d.marketSignal.title)} — 看判讀 →</button> ${esc(MARKET_DISCLAIMER)}</span></li>`);
    }
    parts.push('</ul>');
    // 常駐導流：重度使用者的核心問題「有什麼新功能值得用」答案在熱度雷達頁，
    // 但從日報頁原本沒有任何入口（2026-07-28 讀者 review 高影響項）
    parts.push(`<div class="focus-radar-cta">有什麼新功能值得用？<button type="button" class="focus-radar-cta__link" onclick="openWikiPage('feature-radar','radar')">看熱度雷達：現在值得試的功能 →</button></div>`);
    parts.push('</div>');
    return parts.join('\n');
  }

  // ── 讀者版日報（daily/*.md → digest JSON 的 reader 欄）────────────────
  // 2026-09-12 改版「乙」：日報回答「今天 wiki 學到什麼」，按 wiki 六領域分節。
  // 乙-2（同日）：使用者裁決今日聚焦與重點話題留在讀者版頂部；資料沿用 news/ 解析出的
  // focus／topStories，其餘新聞區塊（技術更新／媒體／討論／付費）仍不畫。
  // 2026-09-13 改版「丙」：每條不再是 LLM 重寫的三段式，而是一頁一條——頁面按鈕＋該頁頂部
  // 當日 callout 原文（label／date／body，body 是 markdown，走 mdToHtml 讓 wikilink 變按鈕）。
  // 沒有 reader 欄的日期（改版日之前）退回舊的新聞式渲染，歷史頁不改行為。
  const READER_TOP_STORIES_MAX = 5;
  const READER_SECTION_OPEN = 3;
  function readerNewsTopHtml(d) {
    const parts = [];
    const focus = focusSectionHtml(d);
    if (focus) parts.push(focus);
    // 丙-2：重點話題剔掉聚焦已講過的（build_web.reader_top_stories 算好放 readerTopStories）；
    // 快取到舊 data.js 時退回前 5 則
    const top = Array.isArray(d.readerTopStories) ? d.readerTopStories : (d.topStories || []).slice(0, READER_TOP_STORIES_MAX);
    if (top.length) {
      parts.push(`<div class="section">
<div class="section__h"><span class="section__h-label">重 點 話 題</span><span class="section__h-en">headlines</span><span class="section__h-count">${top.length} items</span></div>`);
      top.forEach(s => parts.push(storyHtml(s, true, '', true)));
      parts.push('</div>');
    }
    return parts.join('\n');
  }
  function readerDigestHtml(r) {
    const parts = [];
    parts.push(`<div class="section__h section__h--reader"><span class="section__h-label">知 識 庫 今 天 學 到 什 麼</span><span class="section__h-en">what the wiki learned</span><span class="section__h-count">${r.itemCount || 0} pages</span></div>`);
    if (r.summary) {
      parts.push(`<div class="reader-lede">${esc(r.summary)}</div>`);
    }
    if (r.noNews || !(r.sections || []).length) {
      parts.push(`<div class="reader-empty">今日知識庫無新知。沒有任何頁面的最新動態在今天改寫，不拿舊料充數。</div>`);
      return parts.join('\n');
    }
    r.sections.forEach(sec => {
      // 節名是「emoji + 空格 + 中文」——只把中文拉開字距，emoji 整串原樣保留。
      // 不可對整串跑 split('')：那會拆開代理對與變異選擇子，🛠️ 會裂成兩個方塊。
      const sp = String(sec.label || '').indexOf(' ');
      const icon = sp > 0 ? sec.label.slice(0, sp) : '';
      const word = sp > 0 ? sec.label.slice(sp + 1) : String(sec.label || '');
      const spaced = word.split('').join(' ');
      parts.push(`<div class="section section--reader">
<div class="section__h"><span class="section__h-icon">${esc(icon)}</span><span class="section__h-label">${esc(spaced)}</span><span class="section__h-count">${sec.items.length} items</span></div>`);
      // 每個領域預設只展開前 READER_SECTION_OPEN 頁，其餘收進「再看 N 頁」。
      // 這是清單收合（同一天同一件事被多頁各講一次時，首頁不必全攤開），
      // 不是內容區段收合——wiki 頁內文照舊一律不收合。
      const rest = sec.items.length - READER_SECTION_OPEN;
      sec.items.forEach((it, i) => {
        if (rest > 0 && i === READER_SECTION_OPEN) {
          parts.push(`<button type="button" class="section__toggle-btn reader-more-btn" aria-expanded="false" onclick="this.nextElementSibling.hidden=false;this.remove()">再看 ${rest} 頁</button>
<div class="reader-more" hidden>`);
        }
        const link = it.page ? wikilinkButtonHtml(it.name ? `${it.page}|${it.name}` : it.page) : '';
        const meta = it.label ? esc(it.label) : '';  // 日期不印：整頁就是那一天（丙-3）
        parts.push(`<div class="reader-item">
  <div class="reader-item__page">${link}${meta ? `<span class="reader-item__meta">${meta}</span>` : ''}</div>
  <div class="reader-item__body">${mdToHtml(it.body || '')}</div>${isMarketPage(it.page) ? `
  <p class="reader-item__disc">${esc(MARKET_DISCLAIMER)}</p>` : ''}
</div>`);
      });
      if (rest > 0) parts.push('</div>');
      parts.push('</div>');
    });
    return parts.join('\n');
  }

  // ── Render digest ────────────────────────────────────────────────────────────
  function renderDigest(d, container) {
    if (!d) { container.innerHTML = '<div style="padding:40px;text-align:center;color:var(--fg-3);font-family:var(--font-mono);font-size:var(--fs-meta)">No digest data.</div>'; return; }

    const dp = dateParts(d.date);
    const parts = [];

    const _idx = (window.WIKI_DATA || {}).digestIndex || [];
    const _latestDate = _idx.length ? _idx.slice().sort((a,b) => b.date.localeCompare(a.date))[0].date : null;
    const isLatest = _latestDate === d.date;
    // fresh 只在「日報日期＝今天」才成立；最新一份但已隔天以上時改標相對天數，
    // 避免讀者把 2 天前的資料誤信為當日（2026-07-28 讀者 review）
    const _t = new Date(); const _todayStr = `${_t.getFullYear()}-${String(_t.getMonth()+1).padStart(2,'0')}-${String(_t.getDate()).padStart(2,'0')}`;
    const _ageDays = Math.max(0, Math.round((new Date(_todayStr + 'T00:00:00Z') - new Date(d.date + 'T00:00:00Z')) / 86400000));
    const freshHtml = !isLatest ? '' :
      _ageDays === 0 ? '<span class="pulse-dot">fresh</span>' :
      `<span class="digest-age">${_ageDays === 1 ? '1 day ago' : _ageDays + ' days ago'}</span>`;
    const r = d.reader || null;
    const metaTopItems = [
      r ? `<span><b>${(d.focus || []).length}</b> focus</span><span class="sep">·</span><span><b>${r.itemCount || 0}</b> pages</span>`
        : `<span><b>${d.articleCount}</b> articles</span>`,
      freshHtml,
    ].filter(Boolean);
    // 讀者版日期只留日期：來源數與產生時間是編輯部的量測值，不是讀者要的字（2026-09-12 乙-2）
    const metaBottomItems = r ? [esc(d.date)] : [
      esc(d.date),
      d.sourceCount ? `${esc(d.sourceCount)} sources` : '',
      d.generatedAt ? `generated ${esc(d.generatedAt)}` : '',
    ].filter(Boolean);
    parts.push(`<div class="feed__header">
  <div class="day-badge">
    <div class="day-badge__y">${esc(dp.y)}</div>
    <span class="day-badge__d">${dp.d}</span>
    <div class="day-badge__m">${esc(dp.m)} · ${esc(dp.dow)}</div>
  </div>
  <div class="feed__meta">
    <h1>${r ? '今日聚焦與 wiki 新知' : '每日新聞摘要'}<span class="feed__meta-h1-en">Claude Code &amp; Anthropic</span></h1>
    <div class="feed__metarow">
      ${metaTopItems.join('<span class="sep">·</span>')}
    </div>
    <div class="feed__metarow" style="margin-top:4px;font-size:var(--fs-small)">
      <span>${metaBottomItems.join(' · ')}</span>
    </div>
  </div>
</div>`);

    // 讀者版日期：頂部畫今日聚焦＋重點話題（乙-2），接著「知識庫今天學到什麼」六領域；
    // 技術更新／媒體報導／社群討論／付費方案這些新聞區塊不畫。
    // 原料欄位（sourceStatus / articleCount）仍在 JSON 裡，供 lint 來源健康檢查與
    // pipeline-change-check 量測使用，但不是讀者版的內容。
    if (r) {
      const top = readerNewsTopHtml(d);
      if (top) parts.push(top);
      parts.push(readerDigestHtml(r));
      if (!top) parts.push(`<div class="focus-radar-cta">有什麼新功能值得用？<button type="button" class="focus-radar-cta__link" onclick="openWikiPage('feature-radar','radar')">看熱度雷達：現在值得試的功能 →</button></div>`);
      container.innerHTML = parts.join('\n');
      return;
    }

    // bulletin — one-line skip signal above focus
    if (d.bulletin) {
      parts.push(`<div class="digest-bulletin"><span class="digest-bulletin__label">今日快訊</span><span class="digest-bulletin__text">${esc(d.bulletin)}</span></div>`);
    }

    // focus — first
    const focusHtml = focusSectionHtml(d);
    if (focusHtml) parts.push(focusHtml);

    // build focus URL → tag map (for badge injection on matching stories)
    const focusUrlMap = {};
    (d.focus || []).forEach(f => {
      (f.ref_urls || []).forEach(u => { focusUrlMap[u] = f.tag; });
    });

    // sections
    const sections = [
      { key: 'topStories',    emoji: '⭐', label: '重點話題',     en: 'headlines',         star: true  },
      { key: 'techUpdates',   emoji: '🔧', label: '官方公告',     en: 'official releases', star: false },
      { key: 'mediaReports',  emoji: '📰', label: '媒體報導',   en: 'media reports',     star: false },
      { key: 'discussions',   emoji: '💬', label: '社群討論',   en: 'community',        star: false },
      { key: 'billing',       emoji: '💰', label: '付費方案動態', en: 'pricing & access',  star: false },
    ];

    sections.forEach(({ key, emoji, label, en, star }) => {
      if (!d[key]?.length) return;
      const spaced = label.split('').join(' ');
      parts.push(`<div class="section">
<div class="section__h"><span class="section__h-label">${spaced}</span><span class="section__h-en">${en}</span><span class="section__h-count">${d[key].length} items</span></div>`);
      if (key === 'techUpdates') {
        const items = d[key];
        let actionable = items.filter(isActionableTechUpdate);
        let rest = items.filter(s => !isActionableTechUpdate(s));
        // 退化案例：整區沒有任何 actionable 條目時全部展開，不摺疊。
        // 否則讀者看到的是「官方公告 5 ITEMS」底下只有一顆按鈕的空區塊，
        // 而「今天官方有沒有動靜」正是本站目標讀者的核心問題，不該預設藏起來。
        if (!actionable.length) { actionable = rest; rest = []; }
        actionable.forEach(s => parts.push(storyHtml(s, star, focusUrlMap[s.url] || '')));
        if (rest.length) {
          parts.push(`<div class="section__toggle-wrap">
  <button class="section__toggle-btn" type="button" data-count="${rest.length}" onclick="toggleSection('tech-updates-collapsed', this)">顯示其餘 ${rest.length} 則</button>
</div>
<div class="section__collapsed" id="tech-updates-collapsed" hidden>`);
          rest.forEach(s => parts.push(storyHtml(s, star, focusUrlMap[s.url] || '')));
          parts.push('</div>');
        }
      } else {
        d[key].forEach(s => parts.push(storyHtml(s, star, focusUrlMap[s.url] || '')));
      }
      parts.push('</div>');
    });

    // 🧭 專頁雷達 — 為特定 wiki 專頁定向抓取的條目（2026-08-13 起）。
    // 自成一格、放在正文六區之後：讀者契約是正文維持 Claude/Anthropic 純度，
    // 這區的條目標題本來就不會提到 Claude，必須讓讀者一眼分辨「這是為哪頁抓的」。
    if (d.topicRadar?.length) {
      parts.push(`<div class="section section--radar">
<div class="section__h"><span class="section__h-label">專 頁 雷 達</span><span class="section__h-en">topic watch · 定向抓取</span><span class="section__h-count">${d.topicRadar.length} items</span></div>`);
      d.topicRadar.forEach(s => {
        const p = s.topicPage;
        const chip = p
          ? `<button type="button" class="radar-topic-chip" onclick="openWikiPage('${esc(p.id)}','${esc(p.pageType)}')">→ ${esc(p.name)}</button>`
          : (s.topic ? `<span class="radar-topic-chip radar-topic-chip--plain">→ ${esc(s.topic)}</span>` : '');
        parts.push(`<div class="story story--radar">
  <div class="story__title"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></div>
  ${s.body ? `<div class="story__body">${esc(s.body)}</div>` : ''}
  <div class="sourceline">${chip}</div>
</div>`);
      });
      parts.push('</div>');
    }

    // source status — one-line ribbon
    if (d.sourceStatus?.length) {
      parts.push(`<aside class="source-ribbon">
<span class="source-ribbon__label">SOURCES</span>`);
      d.sourceStatus.forEach((s, i) => {
        const zero = s.count === 0 ? ' src-n--zero' : '';
        if (i > 0) parts.push(`<span class="source-ribbon__sep">·</span>`);
        parts.push(`<span class="source-ribbon__item"><span class="src-name">${esc(s.name.toLowerCase())}</span><span class="src-n${zero}">${s.count}</span></span>`);
      });
      parts.push('</aside>');
    }

    // 今日 wiki 動態 — 頁尾小節，列出今天有新內容沉澱的 wiki 頁（lastNewsUpdate === 日報日期）
    if (d.sedimentedToday?.length) {
      parts.push(`<div class="section section--wiki-today">
<div class="section__h"><span class="section__h-label">今 日 W I K I 動 態</span><span class="section__h-en">wiki updates today</span><span class="section__h-count">${d.sedimentedToday.length} pages</span><button type="button" class="map__link-btn section__h-map" onclick='openMapSet(${esc(JSON.stringify(d.sedimentedToday.map(p => p.id)))}, "${esc(d.date || "")} 有新聞落地的頁")'>在星圖上看 →</button></div>
<div class="wiki-today-list">`);
      d.sedimentedToday.forEach(p => {
        parts.push(`<button type="button" class="wiki-today-chip" onclick="openWikiPage('${esc(p.id)}','${esc(p.pageType)}')">${esc(p.name)}</button>`);
      });
      parts.push('</div></div>');
    }

    container.innerHTML = parts.join('\n');
  }

  // ── Latest digest ────────────────────────────────────────────────────────────
  async function renderLatestDigest() {
    const container = $('#digest-content');
    if (!container) return;
    const index = (window.WIKI_DATA || {}).digestIndex || [];
    if (!index.length) { container.innerHTML = ''; return; }
    const latestDate = index.slice().sort((a,b) => b.date.localeCompare(a.date))[0].date;
    container.innerHTML =
      `<div style="padding:60px;text-align:center;color:var(--fg-3);font-family:var(--font-body);font-size:var(--fs-small)">載入中…</div>`;
    try {
      const d = await fetchDigest(latestDate);
      renderDigest(d, container);
    } catch(e) {
      container.innerHTML =
        `<div style="padding:40px;text-align:center;color:var(--fg-3);font-family:var(--font-body);font-size:var(--fs-small)">載入失敗：${latestDate}.json</div>`;
      console.error(e);
    }
  }

  // ── Wiki ─────────────────────────────────────────────────────────────────────
  // Merge entities + topics into a single "knowledge base" list. Each item keeps
  // its original type (_kbBaseType) so openWikiPage routing (entity/topic) is
  // unaffected — this is purely a presentation-layer merge.
  // 列表、排序、預覽印的日期。snapshotDate 只有宣告「新鮮度豁免」的頁才有（build_web.py parse_wiki）：
  // 這種頁吃外部榜單、不吃新聞，「最後新聞更新」依規則不動，拿它當日期會把剛更新的頁排到最後
  function listDate(i) {
    return i.snapshotDate || i.lastNewsUpdate || i.lastUpdated || i.startDate || i.firstSeen || '';
  }

  // 句子不是右欄那天的：前面標「12-23 的消息」；同一天就不印。只印日期會跟右欄混成兩個不明的日期
  function saidTag(i) {
    const d = i.latestHeadline && i.headlineDate;
    return d && d !== listDate(i).slice(0, 10) ? `<span class="entity-row__said">${esc(d.slice(5))} 的消息</span>` : '';
  }

  function buildKbList() {
    const data = window.WIKI_DATA || {};
    const entities = (data.entities || []).map(e => ({ ...e, _kbBaseType: 'entity' }));
    const topics   = (data.topics   || []).map(t => ({ ...t, _kbBaseType: 'topic'  }));
    return entities.concat(topics);
  }

  function renderKbRows() {
    const container = $('#wiki-kb');
    if (!container) return;
    // 母頁那一列的日期（與排序）取整個家族（母頁＋真子題）最新的 lastNewsUpdate：
    // 子頁不在列表上，子題今天動了，母頁列卻停在舊日期，讀者就看不出這一族有新東西
    const all = buildKbList().map(i => {
      const fam = childKidsOf(i.id).map(k => k.lastNewsUpdate || '').concat(i.lastNewsUpdate || '');
      const newest = fam.reduce((m, d) => (d > m ? d : m), '');
      return newest && newest !== (i.lastNewsUpdate || '') ? { ...i, lastNewsUpdate: newest } : i;
    });
    if (!all.length) return;
    const _d = new Date(); const today = `${_d.getFullYear()}-${String(_d.getMonth()+1).padStart(2,'0')}-${String(_d.getDate()).padStart(2,'0')}`;
    const sorted = sortItems(all, kbSort.key, kbSort.dir);
    // 子故事階層（2026-09-03）：子頁不平鋪，只從母頁詳頁下鑽；列表只顯示根頁
    const roots = sorted.filter(i => !i.parent);
    // 讀者分類（2026-09-03）：篩選看 readerDomains 多值（build 端算好：領域值照放，再加上該頁
    // 在 data/reader-tags.json 掛的讀者標籤，不獨佔）。快取到舊 data.js 時退回只有領域值——
    // 標籤 chip 會暫時空著，但不會整頁空白，下次載入即自癒
    const readerDomains = i => i.readerDomains || (i.domain ? [i.domain] : []);
    const filtered = activeDomain === 'all' ? roots
      : activeDomain === 'weekly' ? roots.filter(isWeeklyCadence)
      : roots.filter(i => readerDomains(i).includes(activeDomain));
    // 人物領域：接管列表區（人物總覽／議題陣容）；其他領域還原表格列
    const pplSortBar = document.getElementById('sort-bar-kb');
    if (activeDomain === PPL_DOMAIN) {
      renderPeople(container, filtered.filter(i => i._kbBaseType === 'entity' && (i.anthropicRel || i.identity)));
      return;
    }
    // 🛠️ 工具/功能：接管列表區改畫產品 × 功能矩陣（2026-10-23 裁決）；排序列對矩陣無意義，收起
    container.classList.remove('pmx-host');
    if (activeDomain === PMX_DOMAIN && (window.WIKI_DATA || {}).productMatrix) {
      container.classList.remove('ppl-host');
      if (pplSortBar) pplSortBar.style.display = 'none';
      renderProductMatrix(container);
      return;
    }
    container.classList.remove('ppl-host');
    if (pplSortBar) pplSortBar.style.display = '';
    // 週更篩選時置頂一行說明：日期停留數天是策展節奏，不是漏更新
    const weeklyNote = activeDomain === 'weekly'
      ? '<div class="kb-filter-note">這些頁面採每週策展維護，更新日期停留數天屬正常節奏，並非漏更新。</div>'
      : activeDomain === '💻 開發實務'
      ? '<div class="kb-filter-note">程式開發實務——照開發流程的階段查：官方怎麼做、社群補了什麼、哪裡會踩雷。</div>'
      : '';
    // 右欄欄名與排序鈕同名（「最後更新」是另一個欄位：頁面整理日）
    const colHead = filtered.length ? '<div class="entity-colhead">最新新聞</div>' : '';
    container.innerHTML = weeklyNote + colHead + filtered.map(item => {
      const kbType = kbTypeOf(item);
      const weekly = isWeeklyCadence(item);
      const typeLabel = weekly ? KB_TYPE_LABEL.weekly : (KB_TYPE_LABEL[kbType] || '檔案');
      const typePillCls = weekly ? 'weekly' : kbType;
      const rowCls = kbType === 'topic' ? 'entity-row entity-row--topic' : 'entity-row';
      return `
<div class="${rowCls}" onclick="openWikiPage('${esc(item.id)}','${item._kbBaseType}')">
  <div class="entity-row__name"><span class="entity-row__zh">${esc(item.name || item.id)}</span><span class="entity-row__slug">${esc(item.id)}</span></div>
  <div><span class="kb-type-pill kb-type-pill--${typePillCls}">${weekly ? '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-1px;margin-right:3px"><rect x="3" y="5" width="18" height="16" rx="1"></rect><line x1="3" y1="9" x2="21" y2="9"></line><line x1="8" y1="3" x2="8" y2="7"></line><line x1="16" y1="3" x2="16" y2="7"></line></svg>' : ''}${esc(typeLabel)}</span></div>
  <div>${statusPillHtml(item, false)}</div>
  <div class="entity-row__summary">${saidTag(item)}${esc(item.latestHeadline || item.summary || '')}</div>
  <div class="entity-row__updated"${item.snapshotDate ? ' title="榜單快照日"' : ''}>${item.lastNewsUpdate === today ? '<span class="badge-new">今日</span>' : ''}${esc(listDate(item))}</div>
</div>`;
    }).join('');
  }

  // ── 🛠️ 工具/功能：產品 × 功能矩陣（2026-10-23 裁決，取代列表）──────────────────────
  // 資料：WIKI_DATA.productMatrix（scripts/build_web.py parse_product_matrix；事實的家是
  // wiki/topics/anthropic-product-matrix.md）。版面依已裁決 mock：欄＝產品、列＝功能，
  // 點格子開面板；≤640px 改依產品分組清單。只用 ochre 一色，靠形狀分六態。
  const PMX_DOMAIN = '🛠️ 工具/功能';
  const PMX_GROUPS = [
    { k: '產出物',       en: '',             zh: '產出物', note: '官方把 Artifacts、Design 歸在 Capabilities，Docs 等是 Artifacts 範本；本站合成一段' },
    { k: 'Capabilities', en: 'Capabilities', zh: '',       note: '官方「能力」' },
    { k: 'Extensions',   en: 'Extensions',   zh: '',       note: '官方「擴充」：入口在別人的 app 裡' },
    { k: '其他',         en: '',             zh: '其他',   note: '官方導覽列沒有分組' },
  ];
  const PMX_STATUS = { available: '可用', beta: 'beta', preview: '研究預覽／候補', no: '官方明寫不支援', vague: '官方用詞籠統', unknown: '官方未公開' };
  const PMX_PREFIX = { beta: 'β ', preview: '預覽 ', vague: '籠統 ' };
  const PMX_STATED = new Set(['available', 'beta', 'preview', 'no']);  // 「官方明載」＝這四態
  const PMX_KIND = { official: '官方一手', community: '社群', 'site-test': '本站實測' };
  const pmx = { sel: null, col: null, grp: null, only: false, bound: false };
  const pmxMk = st => `<i class="pmx-mk pmx-mk--${esc(st)}" aria-hidden="true"></i>`;
  const pmxText = c => (c.status === 'unknown' ? '' : (PMX_PREFIX[c.status] || '') + (c.abbr || ''));
  const pmxPlain = st => st === 'unknown' || st === 'vague';
  const PMX_MQ_PHONE = window.matchMedia ? window.matchMedia('(max-width:640px)') : { matches: false, addEventListener() {} };

  function pmxData() { return (window.WIKI_DATA || {}).productMatrix; }
  function pmxFeat(id) { const M = pmxData(); return M.features.find(f => f.id === id) || M.exclusive.find(x => x.id === id); }
  function pmxProd(id) { return pmxData().products.find(p => p.id === id); }
  function pmxCell(f, pid) {  // 專屬功能只有一格，其餘產品視同不在
    return f.cells ? f.cells[pid] : (f.product === pid ? f : null);
  }
  function pmxSrc(u) {
    if (!u) return '';
    return `<a class="pmx-q__src" href="${esc(u)}" target="_blank" rel="noopener">${esc(u.replace(/^https?:\/\//, ''))}</a>`;
  }
  function pmxOpenBtn(page, label) {
    if (!page) return '';
    const a = page.anchor ? `,'${jsStr(page.anchor)}'` : '';
    return `<button type="button" class="pmx-panel__open" onclick="openWikiPage('${jsStr(page.id)}','${jsStr(page.pageType)}'${a})">${PMX_WL_ICON}${esc(label || '看 wiki 頁')} →</button>`;
  }
  // 表上直接標出「這列／這欄有 wiki 頁」：原本要先點格子、打開面板捲到底才看得到連結，
  // 30 個名字裡 20 個有 wiki 頁卻完全看不出來（2026-11-01 使用者：wiki 連結不明顯）。
  const PMX_WL_ICON = '<svg class="pmx-wl__ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19V5a2 2 0 0 1 2-2h14v15H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 0 2 2h14"/><path d="M9 8h7"/></svg>';
  function pmxWikiLink(page, name) {
    if (!page) return '';
    const label = `看「${esc(name)}」的 wiki 頁`;
    return `<button type="button" class="pmx-wl" data-pmx-open="${esc(page.id)}" data-pmx-type="${esc(page.pageType)}"${page.anchor ? ` data-pmx-anchor="${esc(page.anchor)}"` : ''} aria-label="${label}" title="${label}">${PMX_WL_ICON}<span>wiki</span></button>`;
  }
  const pmxWikiMark = page => (page ? `<svg class="pmx-wl-mark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="有 wiki 頁"><path d="M4 19V5a2 2 0 0 1 2-2h14v15H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 0 2 2h14"/><path d="M9 8h7"/></svg>` : '');

  function renderProductMatrix(container) {
    const M = pmxData();
    container.classList.add('pmx-host');
    const P = M.products, F = M.features, X = M.exclusive, S = M.specialized;
    const st = pmx;
    const stated = (f, pid) => PMX_STATED.has((f.cells[pid] || {}).status);
    let h = `<div class="pmx-lead">欄與列對應官方導覽列 Products／Capabilities／Extensions 分組；欄序依「誰起手」是本站解讀。每一格都連到官方來源，查證日 <span class="pmx-num">${esc(M.checked)}</span>。</div>`;
    h += `<div class="pmx-toolbar">
  <label class="pmx-ctl"${st.col ? '' : ' aria-disabled="true"'}><input type="checkbox" data-pmx-only${st.only ? ' checked' : ''}${st.col ? '' : ' disabled'}><span>只看這個產品有官方明載的列</span><small>${st.col ? '目前：' + esc(pmxProd(st.col).short) : '先點一個產品欄頭'}</small></label>
  <div class="pmx-legend" aria-label="圖例">${['available', 'beta', 'preview', 'no', 'vague', 'unknown'].map(s => `<span>${pmxMk(s)}${esc(PMX_STATUS[s])}</span>`).join('')}<span class="pmx-legend__wl"><i class="pmx-wl pmx-wl--demo" aria-hidden="true">${PMX_WL_ICON}<span>wiki</span></i>名字旁有它＝有 wiki 頁，點它直接開</span></div>
</div>`;
    // 「怎麼讀這張表」原本住在右側 300px 的 aside，整張表被擠窄、窄螢幕還會被切掉
    // （2026-10-23 使用者：位置有點爛）。改成圖例下方可收合的一段，表格拿回全寬。
    h += `<details class="pmx-guide"${st.guideOpen ? ' open' : ''}><summary>怎麼讀這張表</summary><ol class="pmx-steps">
<li>實心方塊是可用，後面是方案縮寫：全＝Free 起、付費＝Pro 起、T/E＝Team／Enterprise、P/M＝Pro／Max、P/M/U/T＝Pro／Max／Ultra／Team、API＝按量計費。</li>
<li>半實心是「官方用詞籠統」：官方只寫「在 Claude 裡」沒列介面，面板照抄那句原文。</li>
<li>淡淡的「·」是官方沒有說，不等於不支援。</li>
<li>點任一格看說明、方案、來源與查證日；點欄頭或分組名可整欄、整段高亮。</li></ol>
${pmxOpenBtn({ id: 'anthropic-product-matrix', pageType: 'topic' }, '看對照表的 wiki 頁')}</details>`;
    // ── 矩陣 ──
    let t = `<table class="pmx"><colgroup><col class="pmx__fcol">${P.map(() => '<col>').join('')}</colgroup><thead>`;
    t += `<tr class="pmx__axis"><th></th><th colspan="${P.length}"><div class="pmx__axis-in"><span>誰起手</span><span class="pmx__axis-line"></span></div></th></tr>`;
    t += '<tr><th class="pmx__corner" scope="col">功能 ／ 產品</th>';
    P.forEach(p => {
      const base = p.name.replace(/（.*$/, ''), sub = (p.name.match(/（(.+)）$/) || [])[1];
      t += `<th class="pmx__ph${st.col === p.id ? ' is-on' : ''}" scope="col" data-pmx-colh="${esc(p.id)}"><button type="button" class="pmx__ph-btn" data-pmx-prod="${esc(p.id)}" aria-pressed="${st.col === p.id}">
  <span class="pmx__pname">${esc(base)}</span>${sub ? `<span class="pmx__psub">${esc(sub)}</span>` : ''}${p.id === 'claude-app' ? '<span class="pmx__psub">含 Cowork 任務</span>' : ''}
  <span class="pmx__pattr"><i>入口</i>${esc(p.entry)}</span></button>${p.page ? `<div class="pmx__ph-wl">${pmxWikiLink(p.page, p.short)}</div>` : ''}</th>`;
    });
    t += '</tr></thead>';
    PMX_GROUPS.forEach(g => {
      const rows = F.filter(f => f.group === g.k);
      if (!rows.length) return;
      const hidden = f => st.only && st.col && !stated(f, st.col);
      const vis = rows.filter(f => !hidden(f));
      t += `<tbody><tr class="pmx__grp${st.grp === g.k ? ' is-on' : ''}${vis.length ? '' : ' is-hidden'}" data-pmx-grprow="${esc(g.k)}"><th colspan="${P.length + 1}" scope="rowgroup"><button type="button" class="pmx__grp-btn" data-pmx-grp="${esc(g.k)}" aria-pressed="${st.grp === g.k}">${g.en ? `<span class="pmx__grp-en">${g.en}</span>` : ''}${g.zh ? `<span class="pmx__grp-zh">${g.zh}</span>` : ''}<span class="pmx__grp-note">${esc(g.note)}</span></button></th></tr>`;
      rows.forEach(f => {
        const isRow = st.grp === g.k || (st.sel && st.sel.t === 'feat' && st.sel.f === f.id);
        t += `<tr class="pmx__row${hidden(f) ? ' is-hidden' : ''}${isRow ? ' is-row' : ''}" data-pmx-row="${esc(f.id)}"><th scope="row"><div class="pmx__fh"><button type="button" class="pmx__fh-btn" data-pmx-feat="${esc(f.id)}"><span class="pmx__fname">${esc(f.name)}</span>${f.sub ? `<span class="pmx__fsub">${esc(f.sub)}</span>` : ''}</button>${pmxWikiLink(f.page, f.name)}</div></th>`;
        P.forEach(p => {
          const c = f.cells[p.id];
          const isSel = st.sel && st.sel.t === 'cell' && st.sel.f === f.id && st.sel.p === p.id;
          t += `<td class="${st.col === p.id ? 'is-col' : ''}"><button type="button" class="pmx-cell pmx-cell--${esc(c.status)}${isSel ? ' is-sel' : ''}" data-pmx-f="${esc(f.id)}" data-pmx-p="${esc(p.id)}" aria-label="${esc(p.short)}：${esc(f.name)}，${esc(PMX_STATUS[c.status])}${c.abbr ? '，' + esc(c.abbr) : ''}">${pmxMk(c.status)}${c.status === 'unknown' ? '' : `<span>${esc(pmxText(c))}</span>`}</button></td>`;
        });
        t += '</tr>';
      });
      t += '</tbody>';
    });
    // 只在一個產品裡：同一張表的最後一段，對齊所屬產品欄
    t += `<tbody><tr class="pmx__grp"><th colspan="${P.length + 1}" scope="rowgroup"><span class="pmx__grp-btn pmx__grp-btn--static"><span class="pmx__grp-zh">只在一個產品裡</span><span class="pmx__grp-note">不佔列，對齊所屬產品欄</span></span></th></tr>`;
    t += '<tr class="pmx__excl"><th scope="row">各產品專屬功能</th>';
    P.forEach(p => {
      const items = X.filter(x => x.product === p.id);
      t += `<td class="${st.col === p.id ? 'is-col' : ''}">${items.length ? items.map(x => {
        const isSel = st.sel && st.sel.t === 'cell' && st.sel.f === x.id;
        return `<div class="pmx-xrow"><button type="button" class="pmx-xitem${isSel ? ' is-sel' : ''}" data-pmx-f="${esc(x.id)}" data-pmx-p="${esc(p.id)}" data-pmx-x="${esc(x.id)}">${pmxMk(x.status)}<span>${esc(x.name)}${x.sub ? `<small>${esc(x.sub)}</small>` : ''}<small>${esc(pmxText(x))}</small></span></button>${pmxWikiLink(x.page, x.name)}</div>`;
      }).join('') : '<span class="pmx-none" aria-label="無">·</span>'}</td>`;
    });
    t += '</tr></tbody></table>';
    h += `<div class="pmx-stage"><section class="pmx-board" aria-label="產品功能對照">${t}`;
    // ── 專用版 ──
    h += '<div class="pmx-sec-h"><h2>Specialized</h2><span>專用版：拿上面的產品與功能重新包裝給特定對象</span></div>';
    h += '<table class="pmx-spec"><colgroup><col class="pmx-spec__c-name"><col><col><col><col></colgroup><thead><tr><th>名稱</th><th>建在哪個產品上</th><th>模型</th><th>用到哪些功能</th><th>誰能用</th></tr></thead><tbody>';
    S.forEach(s => {
      h += `<tr class="${st.sel && st.sel.t === 'spec' && st.sel.s === s.id ? 'is-sel' : ''}" data-pmx-specrow="${esc(s.id)}"><th scope="row"><button type="button" class="pmx-spec__name" data-pmx-spec="${esc(s.id)}"><b>${esc(s.name)}</b></button><div class="pmx-spec__meta"><span class="pmx-kind${s.isProduct ? '' : ' pmx-kind--not'}">${s.isProduct ? '官方 Specialized' : '官方不列為產品'}</span>${pmxWikiLink(s.page, s.name)}</div></th>
<td>${esc(s.builtOn)}</td><td>${pmxNa(s.model)}</td><td><div class="pmx-uses">${s.uses.map(u => `<button type="button" class="pmx-use" data-pmx-use="${esc(u.kind)}:${esc(u.id)}">${esc(u.label)}</button>`).join('')}</div></td><td>${pmxNa(s.plans)}</td></tr>`;
    });
    h += '</tbody></table>';
    // ── 手機清單（≤640px 才顯示）──
    h += '<div class="pmxl">';
    P.forEach(p => {
      const has = F.filter(f => stated(f, p.id) || f.cells[p.id].status === 'vague');
      const unk = F.filter(f => f.cells[p.id].status === 'unknown');
      h += `<section class="pmxl__sec" data-pmxl-prod="${esc(p.id)}"><div class="pmxl__name">${esc(p.name)}${p.page ? `<span class="pmxl__wl">${pmxWikiLink(p.page, p.short)}</span>` : ''}</div><div class="pmxl__attr"><i>入口</i>${esc(p.entry)}</div>`;
      PMX_GROUPS.forEach(g => {
        const rows = has.filter(f => f.group === g.k);
        if (!rows.length) return;
        h += `<div class="pmxl__grp">${esc(g.en || g.zh)}</div>` + rows.map(f => { const c = f.cells[p.id]; return `<button type="button" class="pmxl__row" data-pmx-f="${esc(f.id)}" data-pmx-p="${esc(p.id)}">${pmxMk(c.status)}<span>${esc(f.name)}${pmxWikiMark(f.page)}</span><span>${esc(pmxText(c))}</span></button>`; }).join('');
      });
      const xs = X.filter(x => x.product === p.id);
      if (xs.length) h += '<div class="pmxl__grp">只在這個產品裡</div>' + xs.map(x => `<button type="button" class="pmxl__row" data-pmx-f="${esc(x.id)}" data-pmx-p="${esc(p.id)}">${pmxMk(x.status)}<span>${esc(x.name)}${pmxWikiMark(x.page)}</span><span>${esc(pmxText(x))}</span></button>`).join('');
      if (unk.length) h += `<div class="pmxl__unknown">${pmxMk('unknown')} 官方未公開 ${unk.length} 項：${unk.map(f => esc(f.name)).join('、')}</div>`;
      h += '</section>';
    });
    h += '<section class="pmxl__sec"><div class="pmxl__name">專用版</div>' + S.map(s => `<button type="button" class="pmxl__row pmxl__row--spec" data-pmx-spec="${esc(s.id)}"><span></span><span><b>${esc(s.name)}${pmxWikiMark(s.page)}</b><small>${esc(s.builtOn)}</small></span><span>${s.isProduct ? 'Specialized' : '不列為產品'}</span></button>`).join('') + '</section>';
    h += '</div>';
    // ── 追蹤頁 ──
    h += `<div class="pmx-sec-h" id="pmx-tracking"><h2>Tracking</h2><span>追蹤頁：矩陣裝不下的工具/功能頁——跨產品議題、實驗旗標、未公開工具</span></div>`;
    h += '<div class="entity-table pmx-track">' + (M.tracking || []).map(r => `
<div class="entity-row${r.pageType === 'topic' ? ' entity-row--topic' : ''}" role="button" tabindex="0" data-pmx-open="${esc(r.id)}" data-pmx-type="${esc(r.pageType)}">
  <div class="entity-row__name"><span class="entity-row__zh">${esc(r.name || r.id)}</span><span class="entity-row__slug">${esc(r.id)}</span></div>
  <div><span class="kb-type-pill kb-type-pill--${r.pageType === 'radar' ? 'comparison' : r.pageType}">${r.pageType === 'radar' ? '對照' : r.pageType === 'topic' ? '議題' : '檔案'}</span></div>
  <div>${r.status ? `<span class="pill pill--${esc(r.pill)}">${esc(statusLabelShort(r.status))}</span>` : ''}</div>
  <div class="entity-row__summary">${esc(r.hook || '')}</div>
  <div class="entity-row__updated">${esc(r.lastUpdated || '')}</div>
</div>`).join('') + '</div>';
    h += '</section></div>';
    container.innerHTML = h;
    pmxRenderPanel();
    if (!st.bound) {
      st.bound = true;
      container.addEventListener('click', pmxOnClick);
      container.addEventListener('toggle', e => {
        if (e.target.classList && e.target.classList.contains('pmx-guide')) pmx.guideOpen = e.target.open;
      }, true);
      container.addEventListener('change', e => {
        if (!container.classList.contains('pmx-host') || !e.target.matches('[data-pmx-only]')) return;
        pmx.only = !!(e.target.checked && pmx.col); renderProductMatrix(container);
      });
      container.addEventListener('keydown', e => {
        const r = container.classList.contains('pmx-host') && e.target.closest('[data-pmx-open]');
        if (r && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); openWikiPage(r.dataset.pmxOpen, r.dataset.pmxType, r.dataset.pmxAnchor); }
      });
      document.addEventListener('keydown', e => {
        if (e.key === 'Escape' && pmx.sel && container.classList.contains('pmx-host')) { pmx.sel = null; pmx.grp = null; renderProductMatrix(container); }
      });
      PMX_MQ_PHONE.addEventListener && PMX_MQ_PHONE.addEventListener('change', () => { if (container.classList.contains('pmx-host')) renderProductMatrix(container); });
    }
  }
  function pmxNa(v) { return !v || v === '官方未說' ? '<span class="pmx-na">官方未說</span>' : esc(v); }

  // 面板只在有選取時存在，插在被點的那一列正下方：桌機插成一列跨欄的表格列，手機插在清單列後。
  // 原本是右側 sticky aside，表格被擠窄、說明離被點的格子很遠（2026-10-23 改）。
  function pmxPanelAnchor(sel) {
    const host = document.getElementById('wiki-kb');
    if (!host) return null;
    const q = PMX_MQ_PHONE.matches
      ? (sel.t === 'cell' ? `.pmxl [data-pmx-f="${CSS.escape(sel.f)}"][data-pmx-p="${CSS.escape(sel.p)}"]`
        : sel.t === 'spec' ? `.pmxl [data-pmx-spec="${CSS.escape(sel.s)}"]`
        : sel.t === 'prod' ? `.pmxl [data-pmxl-prod="${CSS.escape(sel.p)}"] .pmxl__name` : null)
      : (sel.t === 'cell' ? (host.querySelector(`.pmx [data-pmx-x="${CSS.escape(sel.f)}"]`) ? '.pmx .pmx__excl' : `.pmx [data-pmx-row="${CSS.escape(sel.f)}"]`)
        : sel.t === 'feat' ? `.pmx [data-pmx-row="${CSS.escape(sel.f)}"]`
        : sel.t === 'prod' ? '.pmx thead tr:last-child'
        : sel.t === 'grp' ? `.pmx [data-pmx-grprow="${CSS.escape(sel.g)}"]`
        : sel.t === 'spec' ? `.pmx-spec [data-pmx-specrow="${CSS.escape(sel.s)}"]` : null);
    return q ? host.querySelector(q) : null;
  }

  function pmxRenderPanel() {
    document.querySelectorAll('#pmx-panel, .pmx__panelrow').forEach(el => el.remove());
    const sel = pmx.sel;
    if (!sel) return;
    const anchor = pmxPanelAnchor(sel);
    if (!anchor) return;
    const panel = document.createElement('aside');
    panel.className = 'pmx-panel'; panel.id = 'pmx-panel'; panel.setAttribute('aria-live', 'polite');
    const close = '<button type="button" class="pmx-panel__close" data-pmx-close aria-label="關閉">×</button>';
    let h;
    {
      if (sel.t === 'cell') {
        const f = pmxFeat(sel.f), p = pmxProd(sel.p), c = pmxCell(f, sel.p);
        h = `${close}<div class="pmx-panel__kicker">${esc(p.short)} × ${esc(f.full)}</div><div class="pmx-panel__title">${pmxMk(c.status)}${esc(PMX_STATUS[c.status])}</div>
<dl class="pmx-q"><div><dt>方案</dt><dd>${c.plans ? esc(c.plans) : '<span class="pmx-na">官方未寫</span>'}</dd></div><div><dt>說明</dt><dd>${esc(c.note)}</dd></div><div><dt>來源</dt><dd>${pmxSrc(c.source)}</dd></div><div><dt>查證日</dt><dd><span class="pmx-num">${esc(c.checked)}</span></dd></div><div><dt>來源種類</dt><dd>${esc(PMX_KIND[c.kind] || c.kind)}</dd></div></dl>
${pmxOpenBtn(f.page, `看「${f.name}」的 wiki 頁`)}`;  // 功能沒有專屬頁就不放連結，不退回產品頁（2026-10-24 使用者裁決）
      } else if (sel.t === 'prod') {
        const p = pmxProd(sel.p);
        h = `${close}<div class="pmx-panel__kicker">產品欄</div><div class="pmx-panel__title">${esc(p.name)}</div>
<dl class="pmx-q"><div><dt>入口</dt><dd>${esc(p.entry)}</dd></div><div><dt>誰起手</dt><dd>${esc(p.whoStarts)}</dd></div><div><dt>說明</dt><dd>${esc(p.note)}</dd></div>
${(p.extra || []).map(x => `<div><dt>${esc(x.label)}</dt><dd>${esc(x.text.replace(/（來源）/g, ''))}${x.sources.map(u => '<br>' + pmxSrc(u)).join('')}</dd></div>`).join('')}</dl>
${pmxOpenBtn(p.page, `看「${p.short}」的 wiki 頁`)}`;
      } else if (sel.t === 'feat') {
        const f = pmxFeat(sel.f), P = pmxData().products;
        h = `${close}<div class="pmx-panel__kicker">功能列，${esc(f.group)}</div><div class="pmx-panel__title">${esc(f.full)}</div><ul class="pmx-plist">${P.map(p => { const c = f.cells[p.id]; return `<li>${pmxMk(c.status)}<span>${esc(p.short)}</span><span>${c.status === 'unknown' ? '官方未公開' : esc(pmxText(c) || PMX_STATUS[c.status])}</span></li>`; }).join('')}</ul>
${pmxOpenBtn(f.page, `看「${f.name}」的 wiki 頁`)}`;
      } else if (sel.t === 'grp') {
        const g = PMX_GROUPS.find(x => x.k === sel.g);
        h = `${close}<div class="pmx-panel__kicker">分組</div><div class="pmx-panel__title">${esc(g.en || g.zh)}</div><p class="pmx-panel__p">${esc(g.note)}。本段 ${pmxData().features.filter(f => f.group === g.k).length} 列已在表中高亮。</p>`;
      } else if (sel.t === 'spec') {
        const s = pmxData().specialized.find(x => x.id === sel.s);
        h = `${close}<div class="pmx-panel__kicker">${s.isProduct ? '官方 Specialized' : '官方不列為產品'}</div><div class="pmx-panel__title">${esc(s.name)}</div>
<dl class="pmx-q"><div><dt>官方分組</dt><dd>${esc(s.officialGroup)}</dd></div><div><dt>建在哪個產品上</dt><dd>${esc(s.builtOn)}</dd></div><div><dt>模型</dt><dd>${pmxNa(s.model)}</dd></div><div><dt>誰能用</dt><dd>${pmxNa(s.plans)}</dd></div><div><dt>說明</dt><dd>${esc(s.note)}</dd></div><div><dt>來源</dt><dd>${s.sources.map(pmxSrc).join('<br>')}</dd></div><div><dt>查證日</dt><dd><span class="pmx-num">${esc(s.checked)}</span></dd></div></dl>
${pmxOpenBtn(s.page, `看「${s.name}」的 wiki 頁`)}`;
      }
    }
    panel.innerHTML = h;
    if (anchor.tagName === 'TR') {
      const tr = document.createElement('tr');
      tr.className = 'pmx__panelrow';
      const td = document.createElement('td');
      td.colSpan = anchor.children.length || (anchor.querySelector('[colspan]') ? Number(anchor.querySelector('[colspan]').getAttribute('colspan')) : 1);
      // 表頭／分組列只有一個跨欄 th，用它的 colspan；一般列用子元素數
      if (anchor.children.length === 1 && anchor.children[0].hasAttribute('colspan')) td.colSpan = Number(anchor.children[0].getAttribute('colspan'));
      td.appendChild(panel); tr.appendChild(td); anchor.after(tr);
    } else {
      anchor.after(panel);
    }
  }

  function pmxOnClick(e) {
    const host = e.currentTarget;
    if (!host.classList.contains('pmx-host')) return;
    const t = e.target, st = pmx, again = () => renderProductMatrix(host);
    if (t.closest('[data-pmx-close]')) { st.sel = null; st.grp = null; return again(); }
    const open = t.closest('[data-pmx-open]');
    if (open) return openWikiPage(open.dataset.pmxOpen, open.dataset.pmxType, open.dataset.pmxAnchor);
    const cell = t.closest('[data-pmx-f][data-pmx-p]');
    if (cell) {
      const same = st.sel && st.sel.t === 'cell' && st.sel.f === cell.dataset.pmxF && st.sel.p === cell.dataset.pmxP;
      st.sel = same ? null : { t: 'cell', f: cell.dataset.pmxF, p: cell.dataset.pmxP }; st.grp = null; return again();
    }
    const pr = t.closest('[data-pmx-prod]');
    if (pr) {
      const id = pr.dataset.pmxProd; st.col = st.col === id ? null : id;
      st.sel = st.col ? { t: 'prod', p: id } : null; if (!st.col) st.only = false; return again();
    }
    const fe = t.closest('[data-pmx-feat]');
    if (fe) { const id = fe.dataset.pmxFeat; st.sel = (st.sel && st.sel.t === 'feat' && st.sel.f === id) ? null : { t: 'feat', f: id }; st.grp = null; return again(); }
    const gr = t.closest('[data-pmx-grp]');
    if (gr) { const g = gr.dataset.pmxGrp; st.grp = st.grp === g ? null : g; st.sel = st.grp ? { t: 'grp', g } : null; return again(); }
    const sp = t.closest('[data-pmx-spec]');
    if (sp) { const id = sp.dataset.pmxSpec; st.sel = (st.sel && st.sel.t === 'spec' && st.sel.s === id) ? null : { t: 'spec', s: id }; return again(); }
    const us = t.closest('[data-pmx-use]');
    if (us) { const [k, ...rest] = us.dataset.pmxUse.split(':'); pmxJump({ t: k === 'product' ? 'prod' : 'feat', id: rest.join(':') }); }
  }

  // 定位到矩陣某欄／列／專用版／追蹤區（專用版標籤、詳頁「對照角色」共用）
  function pmxJump(target) {
    const host = document.getElementById('wiki-kb'), M = pmxData();
    if (!host || !M || !target) return;
    let q = null;
    if (target.t === 'prod') { pmx.col = target.id; pmx.sel = { t: 'prod', p: target.id }; pmx.grp = null; q = `[data-pmx-colh="${CSS.escape(target.id)}"]`; }
    else if (target.t === 'feat') {
      const x = M.exclusive.find(i => i.id === target.id);
      if (x) { pmx.sel = { t: 'cell', f: x.id, p: x.product }; q = `.pmx [data-pmx-x="${CSS.escape(x.id)}"]`; }
      else { pmx.sel = { t: 'feat', f: target.id }; q = `[data-pmx-row="${CSS.escape(target.id)}"]`; }
      pmx.grp = null;
    } else if (target.t === 'spec') { pmx.sel = { t: 'spec', s: target.id }; q = `[data-pmx-specrow="${CSS.escape(target.id)}"]`; }
    else if (target.t === 'track') { q = '#pmx-tracking'; }
    renderProductMatrix(host);
    if (PMX_MQ_PHONE.matches) {  // 手機沒有表格：產品跳到該產品段，其餘跳到插在列下的面板
      if (target.t === 'prod') q = `[data-pmxl-prod="${CSS.escape(target.id)}"]`;
      else if (target.t !== 'track') q = '#pmx-panel';
    }
    const el = q && host.querySelector(q);
    if (el) el.scrollIntoView({ block: 'center' });
  }

  // 詳頁「對照角色」→ 該頁在矩陣裡的位置（出處欄反查；追蹤頁 → 追蹤區）
  function pmxTargetOf(pageId) {
    const M = pmxData();
    if (!M) return null;
    const hit = o => o.page && o.page.id === pageId;
    const p = M.products.find(hit); if (p) return { t: 'prod', id: p.id };
    const s = M.specialized.find(hit); if (s) return { t: 'spec', id: s.id };
    const f = M.features.find(hit) || M.exclusive.find(hit); if (f) return { t: 'feat', id: f.id };
    if ((M.tracking || []).some(r => r.id === pageId)) return { t: 'track' };
    return null;
  }
  window.gotoProductMatrix = function (pageId) {
    const nav = Array.from(document.querySelectorAll('.nav__link')).find(b => /switchView\('wiki'/.test(b.getAttribute('onclick') || ''));
    switchView('wiki', nav || null);
    window.setDomainFilter(PMX_DOMAIN);
    pmxJump(pmxTargetOf(pageId) || { t: 'none' });
  };
  function matrixRoleChipHtml(item) {
    // 對照表自己的 wiki 頁是一格一列的表單，讀者要的是那張可以點的表
    if (item.id === 'anthropic-product-matrix' && pmxData()) {
      return `<button type="button" class="pill pill--gray pmx-role" onclick="gotoProductMatrix('${jsStr(item.id)}')">開可以點的對照表 →</button>`;
    }
    if (!item.matrixRole || !pmxData()) return '';
    const role = item.matrixRole.replace(/（.*$/, '').trim();
    const more = (item.matrixRole.match(/（(.+)）$/) || [])[1];
    return `<button type="button" class="pill pill--gray pmx-role" title="在 🛠️ 產品對照表裡看這頁的位置" onclick="gotoProductMatrix('${jsStr(item.id)}')">對照角色：${esc(role)}${more ? `<span class="pmx-role__more">（${esc(more)}）</span>` : ''} →</button>`;
  }

  // ── 人物領域：人物總覽（圈層圖＋分區卡片）／議題陣容（F1/F2）─────────────────────
  // 只在「人物」領域接管 #wiki-kb；其他領域與「全部」仍走原本的表格列。
  // 殘頁排除：列表只收根頁（!parent，與 renderKbRows 同判準），再要求有 anthropicRel 或 identity
  // （轉址殼頁兩者皆 null，因此落在外）。
  const PPL_DOMAIN = '👤 人物';
  const PPL_REL_ORDER = ['創辦團隊', '治理', '現任', '前員工', '投資人', '同業', '外部觀察者'];
  const PPL_REL_LABEL = { '創辦團隊': 'Anthropic 創辦團隊', '治理': 'Anthropic 治理層', '現任': 'Anthropic 現任', '前員工': 'Anthropic 前員工', '投資人': 'Anthropic 投資人', '同業': '同業', '外部觀察者': '外部觀察者', '未分類': '未分類' };
  const PPL_FUNC_ORDER = ['經營者', '研究者', '工程產品', '政策治理', '投資人', '評論媒體', '其他'];
  const PPL_RINGS = [
    { name: '創辦／治理', rels: ['創辦團隊', '治理'] },
    { name: '現任', rels: ['現任'] },
    { name: '前員工／投資人', rels: ['前員工', '投資人'] },
    { name: '同業／外部', rels: ['同業', '外部觀察者'] },
  ];
  const PPL_ISSUE_SHORT = {
    'ai-agent-safety': 'Agent 安全', 'ai-talent-flow': '人才流動', 'anthropic-business': '商業健康度',
    'anthropic-government-policy': '政府與軍事', 'community-tech-discussions': '社群討論',
    'community-tech-patterns': '社群工作流', 'recursive-self-improvement': 'AI 自我改進',
    'safety-china-trust-dispute': '中美信任', 'market-signals': '投資訊號', 'code-quality-decline': '效能退步',
    'market-signals-ipo': '投資·IPO', 'market-signals-legal': '投資·官司監管', 'market-signals-compute': '投資·算力融資', 'market-signals-customers': '投資·定價客戶', 'anthropic-ipo': '商業·上市財報', 'anthropic-partnerships-compute': '商業·合作算力', 'anthropic-business-risks': '商業·風險',
    'enterprise-tool-tracker': '企業導入', 'competitor-landscape': '競品動態', 'claude-research-results': '科研成果',
  };
  const PPL_ORBIT_KEY = 'claude-news-ppl-orbit';
  const ppl = { view: 'overview', group: 'rel', filter: null, sel: null, people: [], issueSel: null, issueData: null, host: null };

  function pplOrbitOpen() {
    try { return localStorage.getItem(PPL_ORBIT_KEY) !== '0'; } catch (e) { return true; }
  }
  function pplOrbitSave(open) {
    try { localStorage.setItem(PPL_ORBIT_KEY, open ? '1' : '0'); } catch (e) { /* 無痕模式等：略過 */ }
  }
  const pplRingOf = p => PPL_RINGS.findIndex(r => r.rels.includes(p.anthropicRel));
  const pplSecOf = p => PPL_FUNC_ORDER.indexOf(p.func);
  const pplDate = p => p.lastNewsUpdate || p.lastUpdated || p.startDate || p.firstSeen || '';

  function renderPeople(container, people) {
    ppl.people = people;
    ppl.host = container;
    if (ppl.sel && !people.some(p => p.id === ppl.sel)) ppl.sel = null;
    container.classList.add('ppl-host');
    container.innerHTML =
      `<div class="ppl-views" role="tablist" aria-label="人物檢視">
         <button class="ppl-view" role="tab" data-ppl-view="overview">人物總覽</button>
         <button class="ppl-view" role="tab" data-ppl-view="issues">議題陣容</button>
       </div><div class="ppl-body"></div>`;
    pplRenderBody();
  }

  function pplRenderBody() {
    const host = ppl.host;
    if (!host) return;
    host.querySelectorAll('.ppl-view').forEach(b => {
      const on = b.dataset.pplView === ppl.view;
      b.classList.toggle('ppl-view--active', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    const sortBar = document.getElementById('sort-bar-kb');
    if (sortBar) sortBar.style.display = ppl.view === 'overview' ? '' : 'none';
    const body = host.querySelector('.ppl-body');
    if (ppl.view === 'overview') {
      body.innerHTML = pplRecentHtml(ppl.people, pplNewestDay()) + '<section class="ppl-orbit" id="ppl-orbit"></section><div class="ppl-listbar" id="ppl-listbar"></div><div class="ppl-cards" id="ppl-cards"></div>';
      pplRenderOrbit();
      pplRenderCards();
    } else {
      body.innerHTML = '<div class="ppl-issues" id="ppl-issues"><p class="ppl-muted">載入中…</p></div>';
      pplRenderIssues();
    }
  }

  // 最近兩週誰有動靜：日期用「最新一句」自己的日期，不用頁面的最後更新（那會變成舊聞配新日期）
  const PPL_RECENT_DAYS = 14, PPL_RECENT_OPEN = 5;
  function pplRecent(people, newest) {
    const from = new Date(Date.parse(newest) - PPL_RECENT_DAYS * 864e5).toISOString().slice(0, 10);
    return people.filter(p => p.personLatest && p.personLatest.date >= from)
      .sort((a, b) => b.personLatest.date.localeCompare(a.personLatest.date) || a.id.localeCompare(b.id));
  }
  // 「今天」以最新一期日報為準，站台幾天沒更新時區塊才不會整個消失
  function pplNewestDay() {
    const days = ((window.WIKI_DATA || {}).digestIndex || []).map(d => d.date).sort();
    return days[days.length - 1] || new Date().toLocaleDateString('sv-SE');
  }
  function pplRecentHtml(people, newest) {
    const list = pplRecent(people, newest);
    if (!list.length) return '';
    const row = (p, i) => `<li${i >= PPL_RECENT_OPEN ? ' hidden' : ''}><button type="button" class="ppl-rec__row" data-open="${esc(p.id)}"><span class="ppl-rec__d">${esc(p.personLatest.date.slice(5))}</span><span class="ppl-rec__n">${esc(p.name || p.id)}</span><span class="ppl-rec__t">${esc(p.personLatest.text)}</span></button></li>`;
    return `<section class="ppl-rec" aria-label="最近兩週有動靜的人"><div class="wkids__h">最近兩週誰有動靜<small>${list.length} 人</small></div>
<ul>${list.map(row).join('')}</ul>${list.length > PPL_RECENT_OPEN ? `<button type="button" class="ppl-link" data-rec-more>再列 ${list.length - PPL_RECENT_OPEN} 人</button>` : ''}</section>`;
  }

  // 圈層圖座標：圈＝與 Anthropic 關係（合成四圈）、扇區＝職能（七扇）；同格多人依序平分角度並錯開半徑
  function pplLayout(people) {
    const CX = 200, CY = 200, R = [62, 98, 134, 170];
    const span = 2 * Math.PI / PPL_FUNC_ORDER.length;
    const cells = {};
    people.forEach(p => {
      const ri = pplRingOf(p), si = pplSecOf(p);
      if (ri < 0 || si < 0) return;
      (cells[ri + ':' + si] = cells[ri + ':' + si] || []).push(p);
    });
    const pos = {};
    Object.entries(cells).forEach(([k, arr]) => {
      const [ri, si] = k.split(':').map(Number);
      arr.sort((a, b) => a.id.localeCompare(b.id)).forEach((p, i) => {
        const a = -Math.PI / 2 + si * span + span * (i + 1) / (arr.length + 1);
        const r = R[ri] + (arr.length > 3 ? (i % 2 ? 8 : -8) : 0);
        pos[p.id] = { x: CX + r * Math.cos(a), y: CY + r * Math.sin(a), ri, si };
      });
    });
    return { pos, CX, CY, R, span };
  }

  function pplInFilter(p) {
    const f = ppl.filter;
    if (!f) return true;
    if (f.kind === 'ring') return PPL_RINGS[f.val].rels.includes(p.anthropicRel);
    return p.func === f.val;
  }

  function pplRenderOrbit() {
    const el = document.getElementById('ppl-orbit');
    if (!el) return;
    const open = pplOrbitOpen();
    const people = ppl.people;
    const { pos, CX, CY, R, span } = pplLayout(people);
    const off = people.length - people.filter(p => pos[p.id]).length;
    const f = ppl.filter;
    let svg = '';
    if (open) {
      const n = PPL_FUNC_ORDER.length;
      const wedge = i => {
        const a0 = -Math.PI / 2 + i * span, a1 = a0 + span, ri = 40, ro = 190;
        const pt = (r, a) => `${(CX + r * Math.cos(a)).toFixed(1)} ${(CY + r * Math.sin(a)).toFixed(1)}`;
        return `M${pt(ri, a0)}L${pt(ro, a0)}A${ro} ${ro} 0 0 1 ${pt(ro, a1)}L${pt(ri, a1)}A${ri} ${ri} 0 0 0 ${pt(ri, a0)}Z`;
      };
      const secOn = i => f && f.kind === 'sec' && f.val === PPL_FUNC_ORDER[i];
      svg += '<svg class="ppl-svg" viewBox="-90 -30 580 460" role="img" aria-label="人物關係圈層圖：圈為與 Anthropic 的關係，扇區為職能">';
      for (let i = 0; i < n; i++) {
        svg += `<path class="ppl-wedge${secOn(i) ? ' is-on' : ''}" d="${wedge(i)}" data-sec="${esc(PPL_FUNC_ORDER[i])}"><title>${esc(PPL_FUNC_ORDER[i])}</title></path>`;
      }
      R.forEach((r, i) => { svg += `<circle class="ppl-ring${f && f.kind === 'ring' && f.val === i ? ' is-on' : ''}" cx="${CX}" cy="${CY}" r="${r}"/>`; });
      for (let i = 0; i < n; i++) {
        const a = -Math.PI / 2 + i * span;
        svg += `<line class="ppl-spoke" x1="${(CX + 40 * Math.cos(a)).toFixed(1)}" y1="${(CY + 40 * Math.sin(a)).toFixed(1)}" x2="${(CX + 190 * Math.cos(a)).toFixed(1)}" y2="${(CY + 190 * Math.sin(a)).toFixed(1)}"/>`;
        const m = a + span / 2, lr = 194;
        const lx = CX + lr * Math.cos(m), ly = CY + lr * Math.sin(m);
        const anchor = Math.cos(m) > 0.3 ? 'start' : Math.cos(m) < -0.3 ? 'end' : 'middle';
        const dy = Math.sin(m) > 0.5 ? 16 : Math.sin(m) < -0.5 ? -5 : 6;
        svg += `<text class="ppl-sec-label${secOn(i) ? ' is-on' : ''}" x="${lx.toFixed(1)}" y="${(ly + dy).toFixed(1)}" text-anchor="${anchor}" data-sec="${esc(PPL_FUNC_ORDER[i])}">${esc(PPL_FUNC_ORDER[i])}</text>`;
      }
      R.forEach((r, i) => { svg += `<circle class="ppl-ringhit" cx="${CX}" cy="${CY}" r="${r}" data-ring="${i}"><title>${esc(PPL_RINGS[i].name)}</title></circle>`; });
      svg += `<circle class="ppl-core" cx="${CX}" cy="${CY}" r="36"/><text class="ppl-core-t" x="${CX}" y="${CY + 5}" text-anchor="middle">Anthropic</text>`;
      let selSvg = '';
      people.filter(p => pos[p.id]).forEach(p => {
        const q = pos[p.id], isSel = p.id === ppl.sel, dim = !pplInFilter(p);
        if (isSel) {
          const right = q.x < 300;
          selSvg = `<circle class="ppl-dot ppl-dot--sel" cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="8"/>` +
            `<text class="ppl-me-label" x="${(q.x + (right ? 13 : -13)).toFixed(1)}" y="${(q.y + 6).toFixed(1)}" text-anchor="${right ? 'start' : 'end'}">${esc(p.name || p.id)}</text>`;
        }
        svg += `<g class="ppl-dotg${dim ? ' is-dim' : ''}" data-id="${esc(p.id)}"><circle class="ppl-dothit" cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="11"/><circle class="ppl-dot" cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="5"><title>${esc(p.name || p.id)}</title></circle></g>`;
      });
      svg += selSvg + '</svg>';
    }
    const sel = ppl.people.find(p => p.id === ppl.sel);
    const ringChips = PPL_RINGS.map((r, i) => {
      const on = f && f.kind === 'ring' && f.val === i;
      return `<button class="ppl-chip${on ? ' is-on' : ''}" data-ring="${i}" aria-pressed="${!!on}">${esc(r.name)}</button>`;
    }).join('');
    const whyHtml = sel
      ? `<div class="ppl-why__head"><b>${esc(sel.name || sel.id)}</b><span>${esc(sel.identity || '')}</span></div>
         <p class="ppl-why__t">${esc(sel.why || '（尚無「為何追蹤」）')}</p>
         <button class="ppl-link" data-open="${esc(sel.id)}">看人物頁 →</button>`
      : '<p class="ppl-muted">點圖上的點，看他為什麼出現在本站；點圈、扇區或下方標籤，篩選下方卡片。</p>';
    el.innerHTML =
      `<div class="ppl-orbit__bar"><span class="ppl-orbit__t">關係圈層圖</span>
         <span class="ppl-muted ppl-orbit__hint">圈＝與 Anthropic 的關係（內→外）　扇區＝職能</span>
         <button class="ppl-toggle" data-orbit-toggle aria-expanded="${open}">${open ? '收合' : '展開'}</button></div>` +
      (open
        ? `<div class="ppl-orbit__body">${svg}
             <div class="ppl-chips" role="group" aria-label="依圈層篩選"><span class="ppl-muted">圈層</span>${ringChips}</div>
             <div class="ppl-why" aria-live="polite">${whyHtml}</div>
             ${off ? `<p class="ppl-muted">另有 ${off} 人缺關係或職能欄位，未上圖，見下方「未分類」。</p>` : ''}
           </div>`
        : '');
  }

  function pplCardHtml(p) {
    // 分組維度已在區標題說明，卡片腳註放另一個維度，避免同一件事講兩次
    const tag = ppl.group === 'rel' ? (p.func || '職能未填') : (PPL_REL_LABEL[p.anthropicRel] || '關係未填');
    return `<button class="ppl-card" data-card="${esc(p.id)}">
  <span class="ppl-card__name">${esc(p.name || p.id)}</span>
  <span class="ppl-card__id">${esc(p.identity || '')}</span>${p.personLatest ? `
  <span class="ppl-card__new">${esc(p.personLatest.date.slice(5))} ${esc(p.personLatest.text)}</span>` : ''}
  <span class="ppl-card__foot"><span class="ppl-card__tag">${esc(tag)}</span><span class="ppl-card__date">${esc(pplDate(p))}</span></span>
</button>`;
  }

  function pplRenderCards() {
    const bar = document.getElementById('ppl-listbar');
    const box = document.getElementById('ppl-cards');
    if (!bar || !box) return;
    const f = ppl.filter;
    const fLabel = f ? (f.kind === 'ring' ? `圈層：${PPL_RINGS[f.val].name}` : `職能：${f.val}`) : '';
    bar.innerHTML =
      `<div class="ppl-group" role="group" aria-label="卡片分區">
         <span class="ppl-muted">分區</span>
         <button class="ppl-chip${ppl.group === 'rel' ? ' is-on' : ''}" data-group="rel" aria-pressed="${ppl.group === 'rel'}">依與 Anthropic</button>
         <button class="ppl-chip${ppl.group === 'func' ? ' is-on' : ''}" data-group="func" aria-pressed="${ppl.group === 'func'}">依職能</button>
       </div>` +
      (f ? `<button class="ppl-cond" data-clear-filter aria-label="取消條件：${esc(fLabel)}">${esc(fLabel)} <span aria-hidden="true">×</span></button>` : '');
    const list = ppl.people.filter(pplInFilter);
    const keyOf = ppl.group === 'rel' ? (p => p.anthropicRel) : (p => p.func);
    const order = (ppl.group === 'rel' ? PPL_REL_ORDER : PPL_FUNC_ORDER).concat('未分類');
    const label = k => ppl.group === 'rel' ? PPL_REL_LABEL[k] : k;
    box.innerHTML = order.map(k => {
      const g = list.filter(p => (keyOf(p) || '未分類') === k);
      if (!g.length) return '';
      return `<section class="ppl-sec"><div class="ppl-sec__h"><span class="ppl-sec__t">${esc(label(k))}</span><span class="ppl-sec__n">${g.length}</span></div><div class="ppl-tiles">${g.map(pplCardHtml).join('')}</div></section>`;
    }).join('') || '<p class="ppl-muted">沒有符合條件的人物。</p>';
  }

  function pplSelect(id) {
    ppl.sel = ppl.sel === id ? null : id;
    if (ppl.sel && ppl.filter && !pplInFilter(ppl.people.find(p => p.id === id))) {
      ppl.filter = null;
      pplRenderCards();
    }
    pplRenderOrbit();
    if (!ppl.sel) return;
    const card = document.querySelector(`.ppl-card[data-card="${CSS.escape(id)}"]`);
    if (!card) return;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    card.scrollIntoView({ block: 'center', behavior: reduce ? 'auto' : 'smooth' });
    card.classList.remove('ppl-flash');
    void card.offsetWidth;
    card.classList.add('ppl-flash');
  }

  function pplSetFilter(kind, val) {
    const f = ppl.filter;
    ppl.filter = (f && f.kind === kind && f.val === val) ? null : { kind, val };
    pplRenderOrbit();
    pplRenderCards();
  }

  // ── 議題陣容 ──────────────────────────────────────────────────────────────────
  // 資料沿用 graph.json 邊 {s,d,body,rel}：s 為人物（kb 人物根頁）、d 為議題；body＝正文談到幾處，
  // rel＝列在「相關議題」段（people/daily.md 規定議題陣容要算它）。只有 rel 的人記 0，畫成最淡的格；
  // 子頁以節點 parent 併回母頁（parent 存成 topics/xxx、entities/xxx，節點 id 是短名，比對前去掉目錄段）；同人同議題累加；至少 2 人連到的議題才成欄。
  function pplBuildIssues(g) {
    const byId = {}; g.nodes.forEach(n => { byId[n.id] = n; });
    const ids = new Set(ppl.people.map(p => p.id));
    const topicName = {};
    ((window.WIKI_DATA || {}).topics || []).forEach(t => { topicName[t.id] = t.name || t.id; });
    const m = new Map();
    g.edges.forEach(e => {
      if (!(e.body > 0 || e.rel > 0)) return;
      const s = byId[e.s], d = byId[e.d];
      if (!s || !d || d.pageType !== 'topic') return;
      const root = n => (n.parent ? n.parent.split('/').pop() : n.id);
      const pid = root(s), tid = root(d);
      if (!ids.has(pid)) return;
      if (!m.has(tid)) m.set(tid, new Map());
      m.get(tid).set(pid, (m.get(tid).get(pid) || 0) + (e.body || 0));
    });
    return [...m.entries()].filter(([, v]) => v.size >= 2)
      .map(([id, v]) => ({ id, name: topicName[id] || (byId[id] && byId[id].name) || id, links: v }))
      .sort((a, b) => b.links.size - a.links.size || a.name.localeCompare(b.name));
  }
  const pplShort = c => PPL_ISSUE_SHORT[c.id] || (c.name.length > 7 ? c.name.slice(0, 7) + '…' : c.name);

  function pplRenderIssues() {
    const el = document.getElementById('ppl-issues');
    if (!el) return;
    if (ppl.issueData) { pplDrawIssues(el); return; }
    loadGraph().then(g => {
      ppl.issueData = pplBuildIssues(g);
      const again = document.getElementById('ppl-issues');
      if (again && ppl.view === 'issues') pplDrawIssues(again);
    }).catch(() => { el.innerHTML = '<p class="ppl-muted">議題資料載入失敗，請重新整理。</p>'; });
  }

  function pplDrawIssues(el) {
    const cols = ppl.issueData || [];
    if (!cols.length) { el.innerHTML = '<p class="ppl-muted">目前沒有至少 2 位人物相關的議題。</p>'; return; }
    const sel = cols.find(c => c.id === ppl.issueSel) || null;
    if (!sel) ppl.issueSel = null;
    const nT = p => cols.filter(c => c.links.has(p.id)).length;
    const INSIDE = new Set(['創辦團隊', '治理', '現任']);
    const col = r => INSIDE.has(r)
      ? `color-mix(in srgb, var(--ochre-9) ${100 - PPL_REL_ORDER.indexOf(r) * 22}%, transparent)`
      : `color-mix(in srgb, var(--ink-2) ${100 - Math.max(0, PPL_REL_ORDER.indexOf(r) - 3) * 20}%, transparent)`;
    let summary;
    if (!sel) {
      summary = `<h2 class="ppl-sum__h">還沒選議題</h2>點表頭任一欄，看這個議題由哪些人組成。目前 ${ppl.people.length} 人、${cols.length} 個議題（至少 2 人相關才列欄）。`;
    } else {
      const ps = ppl.people.filter(p => sel.links.has(p.id));
      const cnt = PPL_REL_ORDER.map(r => [r, ps.filter(p => p.anthropicRel === r).length]).filter(x => x[1]);
      const other = ps.filter(p => !p.anthropicRel).length;
      const relN = ps.filter(p => !sel.links.get(p.id)).length;
      const inN = ps.filter(p => INSIDE.has(p.anthropicRel)).length;
      summary = `<h2 class="ppl-sum__h">${esc(sel.name)}</h2>${ps.length} 人：正文談到的 ${ps.length - relN} 人${relN ? `、只列為相關的 ${relN} 人` : ''}。Anthropic 這邊 ${inN} 人、以外 ${ps.length - inN} 人。
        <div class="ppl-compo">${cnt.map(([r, k]) => `<span style="flex:${k};background:${col(r)}" title="${esc(PPL_REL_LABEL[r])} ${k}"></span>`).join('')}${other ? `<span style="flex:${other};background:var(--ink-4)"></span>` : ''}</div>
        <div class="ppl-compo-l">${cnt.map(([r, k]) => `<span><i style="background:${col(r)}"></i>${esc(PPL_REL_LABEL[r])} ${k}</span>`).join('')}${other ? `<span><i style="background:var(--ink-4)"></i>未分類 ${other}</span>` : ''}</div>`;
    }
    const groups = PPL_REL_ORDER.concat('未分類').map(r => ({
      g: PPL_REL_LABEL[r],
      ps: ppl.people.filter(p => (p.anthropicRel || '未分類') === r).sort((a, b) => nT(b) - nT(a) || (a.name || a.id).localeCompare(b.name || b.id)),
    })).filter(x => x.ps.length);
    let h = `<div class="ppl-sumbox">${summary}</div>
      <div class="ppl-legend"><span><i class="ppl-lg ppl-lg--on"></i>正文談到 2 處以上</span><span><i class="ppl-lg ppl-lg--lo"></i>正文談到 1 處</span><span><i class="ppl-lg ppl-lg--rel"></i>只列為相關，正文沒談</span></div>
      <div class="ppl-mx" style="--nc:${cols.length}">
      <div class="ppl-mx__row ppl-mx__head"><span class="ppl-muted">人物 ＼ 議題</span>${cols.map(c => `<button class="ppl-colh${sel && sel.id === c.id ? ' is-sel' : ''}" aria-pressed="${!!(sel && sel.id === c.id)}" data-issue="${esc(c.id)}" title="${esc(c.name)}">${esc(pplShort(c))}</button>`).join('')}</div>`;
    groups.forEach(({ g, ps }) => {
      const vis = ps.filter(p => !sel || sel.links.has(p.id));
      if (!vis.length) return;
      h += `<div class="ppl-mx__grp">${esc(g)}</div>`;
      vis.forEach(p => {
        h += `<div class="ppl-mx__row"><button class="ppl-nm" data-open="${esc(p.id)}">${esc(p.name || p.id)}</button>${cols.map(c => {
          const w = c.links.get(p.id);
          const on = sel && sel.id === c.id;
          return `<span class="ppl-cell${on ? ' is-col' : ''}">${w !== undefined ? `<i class="${w > 1 ? 'ppl-b2' : w ? 'ppl-b1' : 'ppl-brel'}${on ? ' is-sel' : ''}"></i>` : '<i class="ppl-b0"></i>'}</span>`;
        }).join('')}</div>`;
      });
    });
    el.innerHTML = h + '</div>';
  }

  function pplOnClick(e) {
    const t = e.target;
    const view = t.closest('[data-ppl-view]');
    if (view) { ppl.view = view.dataset.pplView; pplRenderBody(); return; }
    if (t.closest('[data-orbit-toggle]')) { pplOrbitSave(!pplOrbitOpen()); pplRenderOrbit(); return; }
    const recMore = t.closest('[data-rec-more]');
    if (recMore) { recMore.parentElement.querySelectorAll('li[hidden]').forEach(li => { li.hidden = false; }); recMore.remove(); return; }
    const dot = t.closest('[data-id]');
    if (dot) { pplSelect(dot.dataset.id); return; }
    const sec = t.closest('[data-sec]');
    if (sec) { pplSetFilter('sec', sec.dataset.sec); return; }
    const ring = t.closest('[data-ring]');
    if (ring) { pplSetFilter('ring', Number(ring.dataset.ring)); return; }
    if (t.closest('[data-clear-filter]')) { ppl.filter = null; pplRenderOrbit(); pplRenderCards(); return; }
    const grp = t.closest('[data-group]');
    if (grp) { ppl.group = grp.dataset.group; pplRenderCards(); return; }
    const card = t.closest('[data-card]');
    if (card) { window.openWikiPage(card.dataset.card, 'entity'); return; }
    const open = t.closest('[data-open]');
    if (open) { window.openWikiPage(open.dataset.open, 'entity'); return; }
    const iss = t.closest('[data-issue]');
    if (iss) { ppl.issueSel = ppl.issueSel === iss.dataset.issue ? null : iss.dataset.issue; pplRenderIssues(); }
  }
  document.addEventListener('click', e => {
    const host = document.getElementById('wiki-kb');
    if (host && host.classList.contains('ppl-host') && host.contains(e.target)) pplOnClick(e);
  });

  function renderWiki() {
    const data = window.WIKI_DATA || { entities: [], topics: [] };
    const totalPages = (data.entities?.length || 0) + (data.topics?.length || 0);
    const _d = new Date(); const today = `${_d.getFullYear()}-${String(_d.getMonth()+1).padStart(2,'0')}-${String(_d.getDate()).padStart(2,'0')}`;

    // Prefer the latest daily digest date — that reflects actual pipeline freshness.
    // feature-radar's own lastUpdated is a fallback only (radar page may go untouched
    // on days with no new feature, which would otherwise show a stale date here).
    const lastUpdated = (data.digestIndex || []).slice().sort((a, b) => b.date.localeCompare(a.date))[0]?.date
      || data.radar?.lastUpdated
      || today;
    const subEl = $('#wiki-sub');
    if (subEl) subEl.textContent = `最後更新：${lastUpdated} · 共 ${totalPages} 個頁面`;

    // Populate radar card last-updated label
    const radarMeta = $('#radar-card-updated');
    if (radarMeta && data.radar?.lastUpdated) {
      radarMeta.textContent = `最後更新 ${data.radar.lastUpdated}`;
    }

    // Populate gap card last-updated label
    const gapMeta = $('#gap-card-updated');
    if (gapMeta) {
      const gapTopic = (data.topics || []).find(t => t.id === 'official-community-gap');
      if (gapTopic?.lastUpdated) gapMeta.textContent = `最後更新 ${gapTopic.lastUpdated}`;
    }

    buildSortBar('sort-bar-kb', KB_SORT_OPTIONS, kbSort, 'setSortKb');
    renderKbRows();
  }

  // ── Archive ──────────────────────────────────────────────────────────────────
  const MONTH_NAMES_FULL = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  const DOW_NAMES = ['SUN','MON','TUE','WED','THU','FRI','SAT'];
  // ── Transparency（關於頁「資料透明度」，資料來自 build 時的來源記分卡）────────────
  function renderTransparency() {
    const host = $('#transparency');
    if (!host) return;
    const T = window.TRANSPARENCY;
    if (!T || !T.sources || !T.sources.length) { host.innerHTML = ''; return; }

    const pct = v => Math.round(v * 100) + '%';
    const active = T.sources.filter(s => s.active);
    const ranked = active.filter(s => s.curation_mode !== 'whitelist')
                         .sort((a, b) => b.presence - a.presence);
    const wl = active.filter(s => s.curation_mode === 'whitelist')
                     .sort((a, b) => a.name.localeCompare(b.name));

    let hasDagger = false;
    const rankedRows = ranked.map(s => {
      const warn = s.low_sample ? ' <span class="trans__warn" title="樣本不足（<14 天或 <30 條），僅供趨勢觀察">⚠︎</span>' : '';
      let emit = '—', wiki = '—';
      if (s.gathered > 0) {
        emit = pct(s.emit_rate) + (s.rate_comparable ? '' : '†');
        if (!s.rate_comparable) hasDagger = true;
      }
      if (s.emitted > 0) wiki = pct(s.wiki_rate);
      return `<tr><td class="trans__src">${esc(s.name)}${warn}</td>` +
             `<td class="num">${s.gathered}</td><td class="num">${s.emitted}</td>` +
             `<td class="num">${s.wiki_hits}</td><td class="num">${emit}</td>` +
             `<td class="num">${wiki}</td><td class="num">${pct(s.presence)}</td></tr>`;
    }).join('');

    const wlRows = wl.map(s =>
      `<tr><td class="trans__src">${esc(s.name)}</td>` +
      `<td class="num">${s.gathered}</td><td class="num">${s.emitted}</td>` +
      `<td class="num">${s.wiki_hits}</td></tr>`
    ).join('');

    const gn = T.sources.find(s => s.slug === 'google-news');
    const b = (gn && gn.pc1_buckets) || {};
    const domainLine = (b.high || b.mid || b.low || b.unknown)
      ? `<div class="trans__note">Google News 媒體信譽組成（wiki 歸因條目，Lin et al. 2023）：` +
        `高 ${b.high || 0} · 中 ${b.mid || 0} · 低 ${b.low || 0} · 未知 ${b.unknown || 0}</div>`
      : '';

    host.innerHTML = `
      <div class="about__scope-eyebrow">04 · transparency</div>
      <h2 class="about__scope-h">資料 <em>透明度</em></h2>
      <p class="trans__lead">觀測窗 ${esc(T.window.from)} — ${esc(T.window.to)}（${T.window.days} 天）：
        抓取 ${T.totals.gathered} → 收錄 ${T.totals.emitted} → 沉澱 wiki ${T.totals.wiki_hits} 筆 ·
        來源集中度 HHI ${T.hhi.toFixed(3)}</p>
      <div class="trans__wrap"><table class="trans__table">
        <thead><tr><th>社群 / 媒體來源</th><th class="num">抓取</th><th class="num">收錄</th>
        <th class="num">wiki</th><th class="num">收錄率</th><th class="num">wiki 率</th><th class="num">占比</th></tr></thead>
        <tbody>${rankedRows}</tbody>
      </table></div>
      ${hasDagger ? '<div class="trans__note">† 跨日重覆視窗抓法（dev.to top=30），收錄率結構性偏低，不與其他來源比較。</div>' : ''}
      <div class="trans__wrap"><table class="trans__table trans__table--wl">
        <thead><tr><th>官方 / 白名單來源（保險性，不排名）</th><th class="num">抓取</th><th class="num">收錄</th><th class="num">wiki</th></tr></thead>
        <tbody>${wlRows}</tbody>
      </table></div>
      ${domainLine}
      <div class="trans__note">收錄率與 wiki 率為 Bayesian 平滑值（小樣本向整體先驗收縮，避免極端值誤導）。</div>`;
  }

  function renderArchive() {
    const container = $('#archive-grid');
    if (!container) return;
    const index = (window.WIKI_DATA || {}).digestIndex || [];
    if (!index.length) { container.innerHTML = ''; return; }

    // sort newest first
    const sorted = [...index].sort((a,b) => b.date.localeCompare(a.date));
    const dates = sorted.map(d => d.date);
    const totalArticles = sorted.reduce((sum, d) => sum + (d.articleCount || 0), 0);
    const subEl = $('#archive-sub');
    if (subEl && dates.length) {
      subEl.innerHTML = `<b>${dates[dates.length-1]}</b> → <b>${dates[0]}</b> <span class="sep">·</span> <b>${dates.length}</b> 份日報 <span class="sep">·</span> <b>${totalArticles}</b> 文章`;
    }

    // group by YYYY-MM, newest month first
    const months = {};
    sorted.forEach(d => {
      const ym = d.date.slice(0, 7);
      (months[ym] = months[ym] || []).push(d);
    });
    const monthKeys = Object.keys(months).sort().reverse();

    const parts = [];
    monthKeys.forEach((ym, mi) => {
      const days = months[ym];
      const [y, m] = ym.split('-');
      const monthName = MONTH_NAMES_FULL[parseInt(m, 10) - 1] || '';
      const monthArticles = days.reduce((s, d) => s + (d.articleCount || 0), 0);
      const range = `${days[days.length-1].date} → ${days[0].date.slice(5)}`;
      parts.push(`<section class="arch__month">
  <div class="arch__monthMark">
    <div class="arch__monthMark__num">${esc(m)} · ${esc(y)}</div>
    <span class="arch__monthMark__name">${esc(monthName)}</span>
    <div class="arch__monthMark__meta">
      <div>${esc(range)}</div>
      <div><b>${days.length}</b> digests<span class="sep">·</span><b>${monthArticles}</b> articles</div>
    </div>
  </div>
  <div class="arch__days">`);
      days.forEach((d, di) => {
        const isLatest = mi === 0 && di === 0;
        const dateObj = new Date(d.date + 'T00:00:00Z');
        const dow = isNaN(dateObj) ? '' : DOW_NAMES[dateObj.getUTCDay()];
        const dateCls = 'arch__row__date' + (isLatest ? ' arch__row__date--latest' : '');
        parts.push(`<a href="${esc(routeHash({ view: 'daily', id: d.date }))}" class="arch__row">
  <div class="${dateCls}">${esc(d.date.slice(5))}<span class="dow">${esc(dow)}</span></div>
  <div class="arch__row__focus">${esc(d.preview)}</div>
  <div class="arch__row__count">${d.kind === 'reader' ? (d.itemCount || 0) : (d.articleCount || 0)}<span class="unit">${d.kind === 'reader' ? 'pages' : 'items'}</span></div>
</a>`);
      });
      parts.push(`</div>
</section>`);
    });

    // sparkline — oldest → newest left to right
    const chrono = [...sorted].reverse();
    const counts = chrono.map(d => d.articleCount || 0);
    const max = Math.max(...counts, 1);
    const W = 1100, H = 80;
    const stepX = counts.length > 1 ? W / (counts.length - 1) : 0;
    const pts = counts.map((v, i) => `${(i * stepX).toFixed(1)},${(H - (v / max) * (H - 12) - 4).toFixed(1)}`).join(' ');
    const ranked = counts.map((v, i) => ({ v, i })).sort((a, b) => b.v - a.v).slice(0, 3);
    const peakDates = ranked.map(r => chrono[r.i].date.slice(5)).join(', ');
    const dotsSvg = ranked.map(r => {
      const cx = r.i * stepX, cy = H - (r.v / max) * (H - 12) - 4;
      return `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="3" fill="var(--ochre-9)"/>`;
    }).join('');

    parts.push(`<aside class="arch__spark">
  <div class="arch__spark__head">
    <span>daily volume</span>
    <em>signal across ${counts.length} days</em>
    <span class="ct">${counts.length} pts · ochre marks top 3</span>
  </div>
  <svg class="arch__spark__svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none">
    <line x1="0" y1="${H-4}" x2="${W}" y2="${H-4}" stroke="var(--border-1)" stroke-width="1"/>
    <polyline points="${pts}" fill="none" stroke="var(--ink-2)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>
    ${dotsSvg}
  </svg>
  <div class="arch__spark__legend">
    <span>${esc(chrono[0]?.date || '')}</span>
    <span>peaks · ${esc(peakDates)}</span>
    <span>${esc(chrono[chrono.length-1]?.date || '')}</span>
  </div>
</aside>`);

    container.innerHTML = parts.join('\n');
  }

  // ── Enterprise tracker matrix renderer ───────────────────────────────────────
  // 狀態只用文字與墨色深淺分，不用色塊、不用 emoji
  const ET_STATUS = { active: '使用中', warning: '縮減中', switching: '切換中', exited: '已退出', unknown: '未確認' };
  const ET_TOOL_GROUPS = ['Claude Code', 'Claude API', 'Claude 其他', '其他工具'];  // 同 build_web.py ENTERPRISE_TOOL_GROUPS
  const ET_TABLE_ANCHOR = '企業工具使用現況';  // 現況表所在節；清單與矩陣都接在這一節

  // 原表在圖示後面另寫了字（「⚠️ 有爭議」）就照印，否則印標準詞
  function entStatusLabel(row) {
    const own = String(row.status || '').replace(/[^\p{L}\p{N}（）()／、 ]/gu, '').trim();
    return own || ET_STATUS[row.statusKey] || ET_STATUS.unknown;
  }

  // 只有年份或年月的日期照印；完整日期去掉年份（矩陣格子窄）
  function entShortDate(d) {
    return /^\d{4}-\d{2}-\d{2}/.test(d || '') ? d.slice(5, 10) : (d || '');
  }

  function entMatches(row, state) {
    return (!state.status || row.statusKey === state.status) && (!state.tool || (row.toolGroups || []).includes(state.tool));
  }

  function renderEnterpriseMatrix(tracker) {
    const { enterprises, tools, matrix } = tracker;
    if (!enterprises?.length || !tools?.length) return '';
    const shortTool = t => t.replace('（API）', '').replace(' CLI', '').replace('Anthropic ', '');
    const thead = `<tr>
      <th class="et-th-ent">企業</th>
      ${tools.map(t => `<th class="et-th-tool" title="${esc(t)}">${esc(shortTool(t))}</th>`).join('')}
    </tr>`;
    const tbody = enterprises.map(({ name }) => `<tr>
        <td class="et-ent">${esc(name)}</td>
        ${tools.map(tool => {
          const cell = (matrix[name] || {})[tool];
          if (!cell) return '<td class="et-cell et-empty">—</td>';
          const key = ET_STATUS[cell.statusKey] ? cell.statusKey : 'unknown';
          const date = entShortDate(cell.eventDate);
          return `<td class="et-cell et-cell--${key}">${esc(entStatusLabel(cell))}${date ? `<span class="et-date">${esc(date)}</span>` : ''}</td>`;
        }).join('')}
      </tr>`).join('');

    // ≤480px：二十幾欄的矩陣在手機上首屏只剩公司名，不顯示（design.css `.et-mobile-note` 區塊），
    // 改給一句說明並指回上面的清單；桌機照舊橫捲。
    const listHref = routeHash({ view: 'page', id: 'enterprise-tool-tracker', anchor: ET_TABLE_ANCHOR });
    return `<div class="et-wrap">
  <p class="et-mobile-note">矩陣請用桌機查看（${enterprises.length} 家企業 × ${tools.length} 種工具，手機螢幕放不下）。同一份資料就是上面的<a href="${esc(listHref)}">企業清單</a>。</p>
  <div class="wkids__h et-h">矩陣：哪家同時用幾種工具<small>${enterprises.length} 家 × ${tools.length} 種，同一家同一工具有多筆時只印最新一筆，日期是狀態生效日</small></div>
  <div class="et-scroll">
    <table class="et-matrix">
      <thead>${thead}</thead>
      <tbody>${tbody}</tbody>
    </table>
  </div>
</div>`;
  }

  // 現況表 → 可篩選清單（同一份資料換排法，欄位一個不少），矩陣接在清單後面。
  // 格子內容直接取自已渲染的表格，連結與查證標記才不會掉；列數對不上就保留原表。
  // 清單上印的日期：生效日，沒有就用確認日
  function entDay(r) {
    return r.eventDate || (/\d{4}-\d{2}-\d{2}/.exec(r.confirmedDate) || [''])[0];
  }
  // 新的在上的列序（原索引）；只有年份或沒日期的排最後，同日維持原順序
  function entOrder(rows) {
    const key = r => (/^\d{4}-\d{2}/.test(entDay(r)) ? entDay(r) : '');
    return rows.map((r, i) => i).sort((a, b) => (key(rows[a]) < key(rows[b]) ? 1 : key(rows[a]) > key(rows[b]) ? -1 : a - b));
  }

  function enhanceEnterprisePage(root, tracker) {
    const body = root && root.querySelector('.detail__body');
    const h2 = body && [...body.querySelectorAll('h2')].find(h => h.textContent.trim() === ET_TABLE_ANCHOR);
    if (!h2) return;
    let tbl = h2.nextElementSibling;
    while (tbl && tbl.tagName !== 'TABLE' && tbl.tagName !== 'H2') tbl = tbl.nextElementSibling;
    if (!tbl || tbl.tagName !== 'TABLE') return;
    let rows = tracker.rows || [], trs = [...tbl.querySelectorAll('tbody tr')];
    if (!rows.length || trs.length !== rows.length || !rows[0].toolGroups) {
      console.warn('企業現況表列數與資料對不上，保留原表', trs.length, rows.length);
      tbl.insertAdjacentHTML('afterend', renderEnterpriseMatrix(tracker));
      return;
    }
    // 原表的列序是記錄順序，不是日期順序：資料列與表格列用同一份順序重排
    const order = entOrder(rows);
    rows = order.map(i => rows[i]);
    trs = order.map(i => trs[i]);
    const items = rows.map((r, i) => {
      const c = n => (trs[i].cells[n] ? trs[i].cells[n].innerHTML.trim() : '');
      const day = entDay(r);
      const src = r.source ? `<a href="${esc(routeHash({ view: 'page', id: 'enterprise-tool-tracker', anchor: r.source }))}">來源段</a>` : '';
      return `<li class="entl__row" data-ent="${i}">
<span class="entl__date">${esc(day)}</span>
<div class="entl__main">
<div class="entl__head"><span class="entl__name">${c(0)}</span><span class="entl__size">${c(1)}</span></div>
<div class="entl__use"><span class="entl__st entl__st--${esc(r.statusKey)}">${esc(entStatusLabel(r))}</span><span>${c(2)}</span></div>
<p class="entl__note">${c(5)}</p>
<div class="entl__foot"><span>${r.eventDate ? `生效 ${esc(r.eventDate)}` : '生效日未載'}</span><span>確認 ${c(6)}</span>${src}</div>
</div></li>`;
    }).join('');
    const count = f => rows.filter(f).length;
    const chip = (kind, val, label, n) =>
      `<button type="button" class="domain-chip${val ? '' : ' domain-chip--active'}" data-ek="${kind}" data-ev="${esc(val)}" aria-pressed="${!val}">${esc(label)} ${n}</button>`;
    const box = document.createElement('section');
    box.className = 'entl';
    box.setAttribute('aria-label', '企業清單');
    box.innerHTML = `<div class="entl__filter"><span class="entl__k">動作</span><div class="domain-chips" role="group" aria-label="依動作篩選">
${chip('status', '', '全部', rows.length)}${Object.keys(ET_STATUS).filter(k => count(r => r.statusKey === k)).map(k =>
      chip('status', k, k === 'warning' ? '縮減或有爭議' : ET_STATUS[k], count(r => r.statusKey === k))).join('')}
</div></div>
<div class="entl__filter"><span class="entl__k">工具</span><div class="domain-chips" role="group" aria-label="依工具篩選">
${chip('tool', '', '全部', rows.length)}${ET_TOOL_GROUPS.filter(g => count(r => r.toolGroups.includes(g))).map(g => chip('tool', g, g, count(r => r.toolGroups.includes(g)))).join('')}
</div></div>
<p class="entl__count" aria-live="polite"></p>
<ul class="entl__list">${items}</ul>`;
    const state = { status: '', tool: '' };
    const lis = [...box.querySelectorAll('.entl__row')];
    const draw = () => {
      let n = 0;
      lis.forEach((li, i) => { const on = entMatches(rows[i], state); li.hidden = !on; if (on) n++; });
      box.querySelector('.entl__count').textContent = n
        ? `顯示 ${n}／${rows.length} 筆，新的在上。一筆寫兩種工具會同時算進兩類。` : '沒有同時符合兩個條件的紀錄，換一個試試。';
    };
    box.addEventListener('click', e => {
      const b = e.target.closest('[data-ek]');
      if (!b) return;
      state[b.dataset.ek] = b.dataset.ev;
      box.querySelectorAll(`[data-ek="${b.dataset.ek}"]`).forEach(x => {
        x.classList.toggle('domain-chip--active', x === b);
        x.setAttribute('aria-pressed', String(x === b));
      });
      draw();
    });
    draw();
    tbl.replaceWith(box);
    box.insertAdjacentHTML('afterend', renderEnterpriseMatrix(tracker));
  }

  // ── 產品漏洞頁：填版本號，看哪些洞還沒補到你 ─────────────────────────────────
  // 資料：build_web.py parse_vuln_fixes（已知問題頁安全節）。比對全在瀏覽器裡做，不送出也不儲存。
  // 條目多半沒寫受影響的起始版本，所以只能說「修補版比你新」，不能說「你中了」。
  const VULN_KIND_LABEL = { open: '未修復', refused: '官方拒修', unverified: '查無官方說法' };

  // 「2.1.311」「v2.1.311」「2.1.311 (Claude Code)」→ [2,1,311]；其餘回 null
  function parseCcVersion(text) {
    const m = /^v?(\d{1,4})\.(\d{1,4})\.(\d{1,6})(?:\s*\(Claude Code\))?$/i.exec(String(text || '').trim());
    return m ? [Number(m[1]), Number(m[2]), Number(m[3])] : null;
  }
  function cmpVersion(a, b) {
    for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] - b[i];
    return 0;
  }
  // 每一條必落在四組之一；讀不到修補版本的進 unknown，不得消失
  function vulnGroups(items, ver) {
    const out = { ahead: [], covered: [], unknown: [], standing: [] };
    items.forEach(it => {
      const fix = it.kind === 'fixed' ? parseCcVersion(it.fix) : null;
      if (fix) (cmpVersion(fix, ver) > 0 ? out.ahead : out.covered).push(it);
      else if (VULN_KIND_LABEL[it.kind]) out.standing.push(it);
      else out.unknown.push(it);
    });
    return out;
  }

  function vulnCheckOutHtml(data, text) {
    const ch = data.channels;
    const link = it => `<a href="${esc(routeHash({ view: 'page', id: data.source, anchor: it.title }))}">${esc(it.name)}</a>`;
    const row = (tag, it) => `<li><span class="vchk__v">${esc(tag)}</span><div>${link(it)}${it.impact ? `<p>${esc(it.impact)}</p>` : ''}</div></li>`;
    const ver = parseCcVersion(text);
    if (!ver) {
      const n = k => data.items.filter(i => i.kind === k).length;
      const parts = [`${n('fixed')} 條有修補版本`];
      Object.keys(VULN_KIND_LABEL).forEach(k => { if (n(k)) parts.push(`${n(k)} 條${VULN_KIND_LABEL[k]}`); });
      if (n('unknown')) parts.push(`${n('unknown')} 條版本不明`);
      return `${text.trim() ? '<p class="vchk__bad">版本號要三段，像 2.1.311。</p>' : ''}
<p>${ch ? `目前穩定版 ${esc(ch.stable)}${ch.checked ? `（${esc(ch.checked)} 查證）` : ''} · ` : ''}共 ${data.total} 條：${parts.join('、')}。</p>`;
    }
    const g = vulnGroups(data.items, ver), v = ver.join('.');
    const covered = g.covered.filter(i => i.after).concat(g.covered.filter(i => !i.after));   // 還有事要做的排前面
    const top = ch && parseCcVersion(ch.latest || ch.stable);
    const list = (h, rows) => (rows.length ? `<div class="vchk__h">${h}<small>${rows.length} 條</small></div><ul class="vchk__list">${rows.join('')}</ul>` : '');
    return `${top && cmpVersion(ver, top) > 0 ? `<p class="vchk__bad">${esc(v)} 比本站查證到的最新版 ${esc(top.join('.'))} 還新，先確認沒有打錯。</p>` : ''}
${g.ahead.length ? list('修補版本比你新，先升級', g.ahead.map(i => row(i.fixText || i.fix, i)))
      : '<div class="vchk__h">沒有修補版本比你新的漏洞</div>'}
${list('版本不明，自己點進去看', g.unknown.map(i => row('版本不明', i)))}
${list('沒有修補版本可升', g.standing.map(i => row(VULN_KIND_LABEL[i.kind], i)))}
${list(`已涵蓋：修補版本等於或早於 ${esc(v)}`, covered.map(i => row(i.fixText || i.fix, { ...i, impact: i.after ? `升版後還有事要做：${i.after}` : '' })))}`;
  }

  function enhanceVulnCheck(root, data) {
    const body = root && root.querySelector('.detail__body');
    if (!body || !data || !(data.items || []).length) return;
    const box = document.createElement('section');
    box.className = 'vchk';
    box.setAttribute('aria-label', '用版本號對照漏洞');
    box.innerHTML = `<div class="vchk__in"><label for="vchk-ver">你的 Claude Code 版本</label>
<input id="vchk-ver" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="40" placeholder="例如 2.1.311">
<span class="vchk__tip">執行 <code>claude --version</code> 查</span></div>
<div class="vchk__out" aria-live="polite"></div>
<p class="vchk__foot">只對照<a href="${esc(routeHash({ view: 'page', id: data.source }))}">已知問題頁</a>安全節的 ${data.total} 條；多數沒寫從哪一版開始受影響，所以「修補版本比你新」不等於一定中招。Vite、Docker、MCP SDK 等不在內，見下方結論。版本號只在你的瀏覽器裡比對。</p>`;
    const input = box.querySelector('input'), out = box.querySelector('.vchk__out');
    const draw = () => { out.innerHTML = vulnCheckOutHtml(data, input.value); };
    input.addEventListener('input', draw);
    draw();
    const callout = body.querySelector(':scope > blockquote');
    if (callout) callout.after(box); else body.prepend(box);
  }

  // ── 自動連結：裸網址後面緊接的全形標點或中文不算網址 ───────────────────────────
  // marked 只在空白與 < 停，「https://a.b/c）、另見」整串都變成連結，點了是壞的。
  // 掛成 marked 的 url tokenizer（見 init 的 marked.use）；沒有黏到中文就回 false，走原本的規則。
  const BARE_URL_STOP = /[\u2010-\u2027\u2E80-\u9FFF\uAC00-\uD7AF\uF900-\uFAFF\uFE30-\uFE4F\uFF00-\uFFEF]/;
  function bareUrlToken(src) {
    const m = /^https?:\/\/[^\s<]+/i.exec(src);
    const cut = m ? m[0].search(BARE_URL_STOP) : -1;
    if (cut < 0) return false;
    let url = m[0].slice(0, cut).replace(/[?!.,:;*_'"~]+$/, '');
    while (url.endsWith(')') && url.split(')').length > url.split('(').length) url = url.slice(0, -1);
    if (!/^https?:\/\/[^/]*[a-z0-9]/i.test(url)) return false;
    const text = url.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
    return { type: 'link', raw: url, text, href: url, tokens: [{ type: 'text', raw: text, text }] };
  }

  // ── 投資判讀：免責句、六問卡、對帳列 ─────────────────────────────────────────
  // 免責句寫死在前端：判讀離開投資家族（日報）或某頁 markdown 沒帶時照樣印得出來。
  const MARKET_DISCLAIMER = '教學型事件研究，非投資建議';
  const isMarketPage = id => /^market-(signals|lessons)(-|$)/.test(String(id || '').split('/').pop());

  // 免責 callout 從正文搬到標題正下方；頁上沒有這段就補印固定句
  function placeMarketDisclaimer(root) {
    const h1 = root && root.querySelector('.detail__h1');
    if (!h1) return;
    const box = document.createElement('div');
    box.className = 'mdisc';
    const bq = [...root.querySelectorAll('.detail__body > blockquote')].find(b => b.textContent.includes('非投資建議'));
    if (bq) { box.append(...bq.childNodes); bq.remove(); } else box.innerHTML = `<p>${esc(MARKET_DISCLAIMER)}</p>`;
    h1.after(box);
  }

  // 依分隔字元切 HTML 字串：標籤裡、括號與引號裡的不切
  function splitHtmlTop(html, sep) {
    const out = [''];
    let depth = 0, tag = false;
    for (const ch of html) {
      if (ch === '<') tag = true;
      if (!tag && /[（(「『〈《]/.test(ch)) depth++;
      else if (!tag && /[）)」』〉》]/.test(ch)) depth = Math.max(0, depth - 1);
      if (ch === sep && !tag && !depth) out.push(''); else out[out.length - 1] += ch;
      if (ch === '>') tag = false;
    }
    return out;
  }

  // 一則判讀的段落（各 <p> 的 innerHTML）→ 六問卡。一眼的欄位認不齊就回 null，照原樣渲染。
  // 方向排在六問之後：先看推理，再看結論。
  const JUDGE_KEY_RE = /^<strong[^>]*>(一眼|為什麼這樣判|下一個催化劑|你的選項)[：:]?<\/strong>[：:]?\s*/;
  function judgeCard(paras) {
    const seg = {}, extra = [];
    for (const p of paras) {
      const m = JUDGE_KEY_RE.exec(p.trim());
      if (m && !(m[1] in seg)) seg[m[1]] = p.trim().slice(m[0].length); else extra.push(p);
    }
    if (!seg['一眼']) return null;
    const f = {}, free = [];
    for (const raw of splitHtmlTop(seg['一眼'], '｜').map(s => s.trim())) {
      const kv = /^(誰有感|硬度|線)[：:]\s*([\s\S]*)$/.exec(raw);
      const dir = !kv && !f.dir && /^(?:[^\p{L}<]*)(正面|負面|兩面|未定)(?=$|[^\p{L}])\s*([\s\S]*)$/u.exec(raw);
      if (kv && !(kv[1] in f)) f[kv[1]] = kv[2];
      else if (dir) { f.dir = dir[1]; f.num = dir[2].replace(/^[，,：:]\s*/, ''); }
      else free.push(raw);
    }
    // 沒有標籤的欄只允許一個：新格式開頭的一句結論
    if (!f.dir || !f['誰有感'] || !f['硬度'] || !f['線'] || free.length > 1) return null;
    const num = /^（([\s\S]*)）$/.exec(f.num);
    // 「為什麼這樣判」第一句答「是新資訊嗎」，其餘接在方向後面；標籤被切開就不拆
    const why = seg['為什麼這樣判'] || '';
    const parts = splitHtmlTop(why, '。');
    let first = why, rest = '';
    if (parts.length > 1 && parts.slice(1).join('').trim()) {
      const a = parts[0] + '。';
      if ((a.match(/<[a-z]/g) || []).length === (a.match(/<\/[a-z]/g) || []).length) { first = a; rest = parts.slice(1).join('。').trim(); }
    }
    const rows = [
      ['是新資訊嗎', first], ['動到哪個數字', num ? num[1] : f.num], ['誰有感', f['誰有感']], ['多可信', f['硬度']],
      ['等什麼來解答', seg['下一個催化劑']], ['你可以做什麼', seg['你的選項']],
    ].filter(r => r[1]);
    const row = (k, v, cls) => `<div class="sixq__row${cls || ''}"><dt>${k}</dt><dd>${v}</dd></div>`;
    return {
      line: f['線'].replace(/<[^>]*>/g, '').split('▸')[0].trim(),
      html: `${free[0] ? `<p class="sixq__lead">${free[0]}</p>` : ''}<dl class="sixq">${rows.map(r => row(r[0], r[1])).join('')}${
        row('往哪推', `<span class="mdir">${marketDirIcon(f.dir)}${f.dir}</span>${rest ? `<span class="sixq__rest">${rest}</span>` : ''}`, ' sixq__row--dir')}${
        row('哪條線', f['線'])}</dl>${extra.map(p => `<p>${p}</p>`).join('')}`,
    };
  }

  // els＝一則判讀標題之後、下一個標題之前的元素。「一課」起到結尾包成一塊，其餘段落排成六問卡
  function enhanceJudgement(els) {
    const at = els.findIndex(el => el.tagName === 'P' && /^一課/.test(el.textContent.trim()));
    const head = at < 0 ? els : els.slice(0, at), lesson = at < 0 ? [] : els.slice(at);
    let card = null;
    // 事後更正是引用區塊：留在卡片上方先讀到。混了別的元素（條列、表格）就不拆
    const ps = head.filter(el => el.tagName === 'P');
    if (ps.length && head.every(el => /^(P|BLOCKQUOTE)$/.test(el.tagName))) {
      card = judgeCard(ps.map(el => el.innerHTML));
      if (card) {
        head[head.length - 1].insertAdjacentHTML('afterend', card.html);
        ps.forEach(el => el.remove());
      }
    }
    if (lesson.length) {
      const box = document.createElement('div');
      box.className = 'mlatest__lesson';
      lesson[0].before(box);
      box.append(...lesson);
    }
    return card;
  }
  function enhanceJudgements(body) {
    if (!body) return;
    [...body.querySelectorAll('h3, h4')].filter(h => /^💰/u.test(h.textContent.trim())).forEach(h => {
      const els = [];
      for (let el = h.nextElementSibling; el && !/^(H[1-6]|HR)$/.test(el.tagName); el = el.nextElementSibling) els.push(el);
      const card = enhanceJudgement(els);
      // 目錄印「日期＋線名」；標題多半以媒體名開頭，截短後看不出是哪件事
      if (card && card.line) h.dataset.tocLine = card.line;
    });
  }

  // 結算表 → 對帳列。方向記號與 ⏳ 換成文字，押對押錯也只用文字。
  const LEDGER_HEAD = ['判讀日', '線', '當時判斷', '催化劑（結算日）', '兩週後', '對錯'];
  const LEDGER_DIR = { '📈': '正面', '📉': '負面', '⚖️': '兩面', '⚖': '兩面', '〰️': '未定', '〰': '未定' };
  const ledgerWords = s => s.replace(/\s*(📈|📉|⚖️?|〰️?)/gu, (_, d) => `，判${LEDGER_DIR[d]}`).replace(/^，/, '');
  // 「對錯」欄 → 判詞。上市標的對的是股價方向、不是等的那件事，要寫明是哪一個：
  // 只印「說中」，等的事沒發生、股價漲了的那幾列會被讀成押中漲幅。
  // s＝對錯欄；after＝「兩週後」欄（「事件結果｜↑／↓／～ 股價」）
  function ledgerVerdict(s, after = '') {
    const plain = h => h.replace(/<[^>]*>/g, '').trim();
    const t = s.trim(), then = plain(after);
    const price = /｜[^｜]*?(?:[↑↓]|(?:^|[\s｜])～(?=[\s（(]|$))/.test(then);
    const missed = /^未出現/.test(then), came = /^(?:部分)?出現/.test(then);
    const what = price ? '股價方向' : came ? '事件走向' : '';
    for (const [mark, word] of [['✅', '說中'], ['❌', '說錯'], ['～', '還沒有答案'], ['—', '無法驗證']]) {
      if (!t.startsWith(mark)) continue;
      const rest = t.slice(mark.length).replace(/^\s*(?:仍懸|不可驗證|判對|判錯)/, '')
        .replace(/^\s*（不可驗證(?:[：:]\s*([^）]*))?）/, (_, why) => (why ? `（${why}）` : ''))
        .replace(/\s*(📈|📉|⚖️?|〰️?)\s*(?:未定)?/gu, (_, d) => LEDGER_DIR[d]);
      const said = /^[✅❌]/u.test(mark) ? what + word : price && !/仍懸/.test(t) ? '股價大致持平，不算對錯' : word;
      return `${said}${missed ? '，等的事沒出現' : ''}${rest}`;
    }
    return t;
  }
  // r＝六格 HTML；today＝YYYY-MM-DD
  function ledgerRowHtml(r, today) {
    const pending = /^⏳/u.test(r[4].trim()) || /^⏳/u.test(r[5].trim());
    let after, verdict = '';
    if (pending) {
      const m = /^([\s\S]*?)（((?:\d{4}-)?\d{2}-\d{2})）\s*$/.exec(r[3]);
      const due = m ? (m[2].length > 5 ? m[2] : (m[2] < r[0].slice(5) ? Number(r[0].slice(0, 4)) + 1 : r[0].slice(0, 4)) + '-' + m[2]) : '';
      const when = !due ? '' : due <= today ? `${due.slice(5)} 已到期，等每週結算` : `${due.slice(5)} 對答案`;
      after = `<b>未結算</b>${when ? `，${when}` : ''}。看：${m ? m[1] : r[3]}`;
    } else {
      after = r[4];
      verdict = `<div><dt>結果</dt><dd><b>${ledgerVerdict(r[5], r[4])}</b></dd></div>`;
    }
    return `<li class="ledger__row"><div class="ledger__h"><span class="ledger__d">${r[0]}</span><span>${r[1]}</span></div>
<dl><div><dt>當時怎麼說</dt><dd>${ledgerWords(r[2])}</dd></div>${pending ? '' : `<div><dt>當時等什麼</dt><dd>${r[3]}</dd></div>`}<div><dt>後來怎樣</dt><dd>${after}</dd></div>${verdict}</dl></li>`;
  }
  function enhanceLedger(body, settled) {
    if (!body) return;
    const tbl = [...body.querySelectorAll('table')].find(t =>
      [...t.querySelectorAll('thead th')].map(th => th.textContent.trim()).join('|') === LEDGER_HEAD.join('|'));
    const rows = tbl ? [...tbl.querySelectorAll('tbody tr')].map(tr => [...tr.cells].map(c => c.innerHTML.trim())) : [];
    if (!rows.length || rows.some(r => r.length !== LEDGER_HEAD.length)) return;
    const today = new Date().toLocaleDateString('sv-SE');
    const open = rows.filter(r => /^⏳/u.test(r[4]) || /^⏳/u.test(r[5])), done = rows.filter(r => !open.includes(r))
      .concat((settled || []).map(r => r.map(c => mdToHtml(c).trim().replace(/^<p>([\s\S]*)<\/p>$/, '$1'))));
    const part = (h, small, list) => (list.length
      ? `<div class="wkids__h">${h}<small>${small}</small></div><ul class="ledger__list">${list.map(r => collapsePendingMeta(ledgerRowHtml(r, today))).join('')}</ul>` : '');
    const box = document.createElement('div');
    box.className = 'ledger';
    box.innerHTML = part('還沒對答案', `${open.length} 則`, open)
      + part('最近對過答案的', '依判讀日取最新幾則，不挑說中的', done);
    tbl.replaceWith(box);
  }

  // ── 逐則條目：標題拆「來源／發生了什麼／日期」、欄位排成標籤列、月份下列標題 ─────────
  // 只用在條目標題的來源名：研究單位與個人部落格。目錄不拿掉它們（可能是當事人），
  // 這裡字都還在、只是改小字，認錯的代價小。
  const ENTRY_SOURCES = new Set(['simon willison', 'metr', 'google gtig', 'gitguardian', 'cycode', 'endor labs', 'wiz',
    'vulncheck', 'crowdstrike', 'telefónica', 'gnet', 'aisle', 'embracethered', 'orcarouter', 'anthropic frontier red team',
    'anthropic alignment science 部落格', 'anthropic 官方研究', 'anthropic 研究團隊', 'anthropic research', 'anthropic changelog']);
  // 事件標題多以媒體名開頭的四個安全子頁
  const ENTRY_HEAD_PAGES = new Set(['ai-agent-safety-product-vulns', 'ai-agent-safety-prompt-injection',
    'ai-agent-safety-injection-defense', 'ai-agent-safety-cyber']);
  const isEntrySource = s => isSourcePrefix(s) || s.replace(/（[^）]*）/g, '').split(/[／、]/).some(x => {
    const n = x.trim().replace(/\s*等$/, '').toLowerCase();
    return ENTRY_SOURCES.has(n) || /^(github issue #\d+|(dev\.to|reddit) .+)$/.test(n);
  });
  // 標題 HTML → { src, title, date }（各段都帶原本的標點）；沒有帶日期的尾端括號就回 null。
  // 三段接起來一字不差：標題的 id、錨點與網址都靠 textContent 還原，不能少字。
  function splitEntryHead(html) {
    const t = html.trim(), tail = splitTailParen(t);
    if (!tail || !/\d{4}-\d{2}/.test(tail[1].replace(/<[^>]*>/g, ''))) return null;
    const date = t.slice(tail[0].length), i = splitHtmlTop(tail[0], '：')[0].length;
    const cut = i < tail[0].length && isEntrySource(tail[0].slice(0, i).replace(/<[^>]*>/g, '')) ? i + 1 : 0;
    return { src: tail[0].slice(0, cut), title: tail[0].slice(cut), date };
  }
  function entryHeadHtml(p) {
    const hide = s => `<span class="eh__p">${s}</span>`;
    const lead = (/^\s*/.exec(p.date) || [''])[0], d = p.date.slice(lead.length);
    return `${p.src ? `<span class="eh__src">${p.src.slice(0, -1)}${hide('：')}</span>` : ''}<span class="eh__t">${p.title}</span>`
      + `<span class="eh__date">${lead}${hide(d[0])}${d.slice(1, -1)}${hide(d.slice(-1))}</span>`;
  }
  function splitEntryHeads(heads) {
    heads.forEach(h => {
      const p = splitEntryHead(h.innerHTML);
      if (p) { h.innerHTML = entryHeadHtml(p); h.classList.add('eh'); }
    });
  }

  // 條目欄位：畫面順序與短標籤；沒列到的欄排在來源之前
  const ENTRY_FIELDS = [['核心模式', '做法'], ['可信度註記', '可信度'], ['與既有模式的關係', '關係'], ['成熟度', '成熟度'], ['主線', '主線'], ['來源', '來源']];
  function entryFieldOrder(names) {
    const at = n => { const i = ENTRY_FIELDS.findIndex(f => f[0] === n); return i < 0 ? ENTRY_FIELDS.length - 1.5 : i; };
    return names.map((n, i) => [n, i]).sort((a, b) => at(a[0]) - at(b[0]) || a[1] - b[1]).map(x => x[1]);
  }
  const isBlankField = s => /^[—–\-－\s]*$/.test(s);
  // 錨點預設排版：h4 條目＋下面那串「- **欄名：** 值」。回傳認得出來的條目標題
  function enhanceEntries(body) {
    if (!body) return [];
    const heads = [];
    body.querySelectorAll(':scope > h4').forEach(h => {
      const ul = h.nextElementSibling;
      if (!ul || ul.tagName !== 'UL') return;
      const lis = [...ul.children], keys = lis.map(li => {
        const b = (li.firstElementChild && li.firstElementChild.tagName === 'P' ? li.firstElementChild : li).firstChild;
        if (!b || b.nodeName !== 'STRONG') return '';
        // 冒號寫在粗體裡或粗體後面都有
        const t = b.textContent.trim(), m = /^(.{1,20})[：:]$/.exec(t);
        return m ? m[1] : t.length <= 20 && b.nextSibling && /^[：:]/.test(b.nextSibling.textContent) ? t : '';
      });
      if (!keys.includes('核心模式') || keys.includes('')) return;
      entryFieldOrder(keys).forEach(i => {
        const li = lis[i], host = li.firstElementChild.tagName === 'P' ? li.firstElementChild : li;
        host.firstChild.remove();
        if (host.firstChild && host.firstChild.nodeType === 3) host.firstChild.textContent = host.firstChild.textContent.replace(/^[：:]\s*/, '');
        if (isBlankField(li.textContent)) { li.remove(); return; }
        const v = document.createElement('div');
        v.className = 'ent__v';
        v.append(...li.childNodes);
        const k = document.createElement('span');
        k.className = 'ent__k';
        k.textContent = (ENTRY_FIELDS.find(f => f[0] === keys[i]) || [0, keys[i]])[1];
        li.append(k, v);
        ul.appendChild(li);
      });
      ul.className = 'ent';
      heads.push(h);
    });
    return heads;
  }
  // ── 月份底下的標題清單 ─────────────────────────────────────────────────────────
  // 收該月「全部」h4，和版型認不認得出欄位無關：少收又不說，讀者會以為那個月只有這些。
  // 標題多半只有日期的頁（各頁「時序」節）不列；要列的在 MONTH_DAY_PAGES，改取當天第一條粗體句當標題。
  const MONTH_DAY_PAGES = new Set(['code-quality-decline']);
  const MONTH_RE = /^\d{4}-\d{2}$/;
  const isDayHead = h => /^\d{4}-\d{2}-\d{2}.{0,12}$/.test(h.textContent.trim());
  // 節標題 → 它底下（到同級或更高的標題為止）某一級的標題
  function headsUnder(head, tag) {
    const out = [];
    for (let el = head.nextElementSibling; el && !(/^H[1-6]$/.test(el.tagName) && el.tagName <= head.tagName); el = el.nextElementSibling) {
      if (el.tagName === tag) out.push(el);
    }
    return out;
  }
  // 一則條目的標題 → { d: 'MM-DD', name }；只有日期的標題改取底下第一條粗體句
  function entryListName(h) {
    const text = h.textContent.replace(/\s+/g, ' ').trim();
    const d = /\d{4}-(\d{2}-\d{2})/.exec((h.querySelector('.eh__date') || h).textContent);
    let name = text;
    if (isDayHead(h)) {
      const lis = [];
      let first = null;
      for (let el = h.nextElementSibling; el && !/^H[1-6]$/.test(el.tagName); el = el.nextElementSibling) {
        first = first || el.querySelector('strong');
        if (el.tagName === 'UL') lis.push(...el.children);
      }
      if (first) name = first.textContent.replace(/[：:]\s*$/, '').trim() + (lis.length > 1 ? `（當天共 ${lis.length} 條）` : '');
    } else {
      const t = h.querySelector('.eh__t'), p = t ? null : splitEntryHead(h.innerHTML);
      if (t) name = t.textContent.trim();
      else if (p) name = p.title.replace(/<[^>]*>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").trim();
    }
    // 日期已經印在左邊：「✅ 2026-05-20：…」這種開頭的日期不重複
    if (d) name = name.replace(/^([^\p{L}\p{N}]*)\d{4}-\d{2}-\d{2}(?:[–~～／/-][\d-]+)?\s*[：:]\s*/u, '$1');
    return { d: d ? d[1] : '', name };
  }
  function headListHtml(id, label, title, heads) {
    const li = h => {
      const e = entryListName(h);
      return `<li><a href="${esc(routeHash({ view: 'page', id, anchor: headingAnchor(h) }))}" title="${esc(e.name)}"><span class="mlist__d">${e.d}</span><span class="mlist__t">${esc(e.name)}</span></a></li>`;
    };
    return `<nav class="mlist" aria-label="${esc(label)} 的條目"><div class="mlist__h">${title}</div><ul>${heads.map(li).join('')}</ul></nav>`;
  }
  function monthEntryLists(id, body) {
    const months = [...body.querySelectorAll(':scope > h2, :scope > h3')].filter(h => h.id && MONTH_RE.test(h.textContent.trim()))
      .map(h => ({ h, list: headsUnder(h, 'H4') }));
    const all = months.flatMap(m => m.list);
    const dayOnly = all.filter(isDayHead).length;
    if (dayOnly * 2 < all.length || MONTH_DAY_PAGES.has(id)) {
      months.filter(m => m.list.length > 1).forEach(({ h, list }) => {
        const month = h.textContent.trim();
        // 月份底下還分了組（封存頁）：月份下面先列各組與則數，標題清單放在各組下
        const subs = h.tagName === 'H2' ? headsUnder(h, 'H3').map(s => ({ h: s, list: headsUnder(s, 'H4') })).filter(s => s.list.length) : [];
        const loose = subs.length ? list.filter(x => !subs.some(s => s.list.includes(x))) : list;
        if (loose.length) h.insertAdjacentHTML('afterend', headListHtml(id, month, subs.length ? `沒分組的 ${loose.length} 則` : list.every(isDayHead) ? `這個月 ${list.length} 天有紀錄` : `這個月 ${list.length} 則`, loose));
        if (!subs.length) return;
        h.insertAdjacentHTML('afterend', `<nav class="mlist" aria-label="${esc(month)} 的分組"><div class="mlist__h">這個月 ${list.length} 則，分 ${subs.length} 組</div><ul>${subs.map(s =>
          `<li><a href="${esc(routeHash({ view: 'page', id, anchor: headingAnchor(s.h) }))}"><span class="mlist__d">${s.list.length} 則</span><span class="mlist__t">${esc(s.h.textContent.trim())}</span></a></li>`).join('')}</ul></nav>`);
        subs.filter(s => s.list.length > 1).forEach(s => s.h.insertAdjacentHTML('afterend', headListHtml(id, s.h.textContent.trim(), `${month} 這一組 ${s.list.length} 則`, s.list)));
      });
    }
    // 條目直接寫成 h3、多到目錄只剩「正在讀」一行的「技術彙整」節：同款清單放在節標題下
    [...body.querySelectorAll(':scope > h2')].filter(h => h.textContent.trim() === '技術彙整').forEach(h => {
      const subs = headsUnder(h, 'H3'), list = subs.filter(x => !/^\d{4}-\d{2}/.test(x.textContent.trim()));
      if (subs.length > TOC_SUB_MAX && list.length > 1) h.insertAdjacentHTML('afterend', headListHtml(id, h.textContent.trim(), `這一節 ${list.length} 則`, list));
    });
  }

  // ── 篩選列（已知問題、版本表、官方補了沒共用）──────────────────────────────────
  // items：[{ el, text }]，一條跨好幾個元素時用 els；note: true 是夾在條目間的說明句——不算條數，
  // 選了任何一個鈕就藏起來，關鍵字對得上時照樣找得到。groups：[{ key, label, all, opts: [{ v, label, test(item) }] }]。
  // 預設全部顯示；筆數 0 的鈕不畫。跳錨點落在被藏的條目時由 scrollToAnchor 叫 body._clearFilter 還原。
  function listFilter(body, items, groups, { search = '', unit = '條', note = '', after = null } = {}) {
    const state = { q: '' };
    const real = items.filter(it => !it.note);
    const box = document.createElement('div');
    box.className = 'lfilt';
    const chip = (g, v, label, n) => `<button type="button" class="domain-chip${v ? '' : ' domain-chip--active'}" data-fk="${g.key}" data-fv="${esc(v)}" aria-pressed="${!v}">${esc(label)} ${n}</button>`;
    box.innerHTML = `${search ? `<input type="search" class="rboard__search lfilt__q" placeholder="${esc(search)}" aria-label="${esc(search)}">` : ''}
${groups.map(g => `<div class="entl__filter"><span class="entl__k">${esc(g.label)}</span><div class="domain-chips" role="group" aria-label="依${esc(g.label)}篩選">${chip(g, '', '全部', real.length)}${
      g.opts.map(o => [o, real.filter(o.test).length]).filter(x => x[1]).map(([o, n]) => chip(g, o.v, o.label, n)).join('')}</div></div>`).join('')}
<p class="lfilt__n" aria-live="polite"></p>`;
    const draw = () => {
      let n = 0, extra = 0;
      const words = state.q.toLowerCase().split(/\s+/).filter(Boolean);
      items.forEach(it => {
        const on = groups.every(g => !state[g.key] || (!it.note && g.opts.find(o => o.v === state[g.key]).test(it)))
          && words.every(w => it.text.toLowerCase().includes(w));
        (it.els || [it.el]).forEach(el => el.classList.toggle('lf-off', !on));
        if (on) { if (it.note) extra++; else n++; }
      });
      const active = n + extra < items.length;
      box.querySelector('.lfilt__n').textContent = !active ? note : `顯示 ${n}／${real.length} ${unit}${
        extra ? `，另有 ${extra} 段說明` : n ? '' : '，換個條件試試'}${note ? `。${note}` : ''}`;
      if (after) after(active);
      tocRefresh();
    };
    const press = b => {
      state[b.dataset.fk] = b.dataset.fv;
      box.querySelectorAll(`[data-fk="${b.dataset.fk}"]`).forEach(x => {
        x.classList.toggle('domain-chip--active', x === b);
        x.setAttribute('aria-pressed', String(x === b));
      });
    };
    box.addEventListener('click', e => { const b = e.target.closest('[data-fk]'); if (b) { press(b); draw(); } });
    const q = box.querySelector('.lfilt__q');
    if (q) q.addEventListener('input', () => { state.q = q.value; draw(); });
    body._clearFilter = () => {
      if (q) q.value = '';
      state.q = '';
      box.querySelectorAll('[data-fv=""]').forEach(press);
      draw();
    };
    draw();
    return box;
  }

  // 已知問題頁：狀態看條目開頭的標記，平台只能照字面比對
  const ISSUE_STATES = [['未修復', '未修復'], ['已修復', '已修復']];
  const ISSUE_PLATFORMS = [['Windows', /windows|powershell|wsl/i], ['macOS', /macos|\bmac\b/i], ['Linux', /linux|ubuntu/i],
    ['VS Code', /vs ?code/i], ['Desktop', /desktop|桌面版/i], ['Cowork', /cowork/i]];
  // 條目 → 未修復／已修復／其他；沒有狀態的說明句回 ''。
  // 狀態詞優先；只有記號沒有狀態詞的（「🔴 某某：見下方 #123」這種指路行）照記號算
  function issueState(t) {
    const m = /^[^\p{L}\p{N}]*(未修復|已修復|已恢復|已變更|官方|待查證|查無官方)/u.exec(t);
    if (m) return m[1] === '未修復' ? '未修復' : /^已(?:修復|恢復)$/.test(m[1]) ? '已修復' : '其他';
    const mark = /^(🔴|✅|⛔|🔎|❓)/u.exec(t);
    return !mark ? '' : mark[1] === '🔴' ? '未修復' : mark[1] === '✅' ? '已修復' : '其他';
  }
  function enhanceIssuePage(body) {
    const h2 = body && [...body.querySelectorAll(':scope > h2')].find(h => h.textContent.trim() === '已知問題');
    if (!h2) return;
    const items = [], groups = [];
    let cur = null;
    for (let el = h2.nextElementSibling; el && el.tagName !== 'H2'; el = el.nextElementSibling) {
      if (el.tagName === 'H3') { cur = { els: [el], items: [] }; groups.push(cur); continue; }
      if (!cur) continue;
      cur.els.push(el);
      if (el.tagName !== 'UL') continue;
      [...el.children].forEach(li => {
        const state = issueState(li.textContent.trim()), it = { el: li, text: li.textContent, state, note: !state };
        cur.items.push(it); items.push(it);
      });
    }
    if (items.length < 20) return;
    const box = listFilter(body, items, [
      { key: 's', label: '狀態', opts: ISSUE_STATES.concat([['其他', '其他']]).map(([v, label]) => ({ v, label, test: it => it.state === v })) },
      { key: 'p', label: '平台', opts: ISSUE_PLATFORMS.map(([v, re]) => ({ v, label: v, test: it => re.test(it.text) })) },
    ], {
      search: '找 issue 號或關鍵字', note: '平台依條目文字判斷，沒寫平台的不會列進去。',
      // 一組全被藏起來時，標題與說明也一起藏
      after: on => groups.forEach(g => {
        const none = on && !g.items.some(it => !it.el.classList.contains('lf-off'));
        g.els.forEach(el => el.classList.toggle('lf-off', none));
      }),
    });
    h2.after(box);
  }

  // 計費事故頁：每則事故是一個 h4，狀態是標題開頭的記號。總表那幾列有對得上的事故就加連結
  const BILL_STATES = [['🔴', '未解'], ['⛔', '官方拒修'], ['⚖️', '司法中'], ['✅', '已修'], ['⏸', '擱置']];
  function billState(title) {
    const hit = BILL_STATES.find(s => title.startsWith(s[0]));
    return hit ? hit[1] : '沒標狀態';
  }
  const issueNos = text => (String(text).match(/#\d{3,}/g) || []);
  function enhanceBillingPage(id, body) {
    const h4s = body ? [...body.querySelectorAll(':scope > h4')] : [];
    if (h4s.length < 10) return;
    const items = h4s.map(h => {
      const els = [h];
      for (let el = h.nextElementSibling; el && !/^(H[1-6]|HR)$/.test(el.tagName); el = el.nextElementSibling) els.push(el);
      return { el: h, els, text: els.map(e => e.textContent).join(' '), state: billState(h.textContent.trim()) };
    });
    const prevH2 = h => { let el = h; while (el && el.tagName !== 'H2') el = el.previousElementSibling; return el; };
    const first = prevH2(h4s[0]);
    if (!first) return;
    const heads = [...new Set(h4s.map(prevH2))].map(h2 => ({ h2, items: items.filter(it => prevH2(it.el) === h2) }));
    first.after(listFilter(body, items, [{ key: 's', label: '狀態', opts: BILL_STATES.map(s => s[1]).concat('沒標狀態')
      .map(v => ({ v, label: v, test: it => it.state === v })) }], {
      search: '找 issue 號或關鍵字', unit: '則',
      after: on => heads.slice(1).forEach(g => g.h2.classList.toggle('lf-off', on && g.items.every(it => it.el.classList.contains('lf-off')))),
    }));
    const tbl = [...body.querySelectorAll('table')].find(t => (t.querySelector('thead th') || {}).textContent === '事故');
    if (!tbl) return;
    tbl.querySelectorAll('tbody tr').forEach(tr => {
      const nos = issueNos(tr.textContent);
      const h = nos.map(n => h4s.find(x => issueNos(x.textContent).includes(n))).find(Boolean);
      if (h) tr.cells[0].insertAdjacentHTML('beforeend', ` <a class="gapgo" href="${esc(routeHash({ view: 'page', id, anchor: headingAnchor(h) }))}">看細節</a>`);
    });
  }

  // 版本頁：通道現況一行＋版本表篩選（只用 CLI 的人不必跳過 SDK 列）
  function newerThanLatest(versions, ch) {
    const top = ch && parseCcVersion(ch.latest || ch.stable);
    return top ? versions.filter(v => cmpVersion(parseCcVersion(v), top) > 0) : [];
  }
  function enhanceReleasesPage(body, ch) {
    const tbl = body && [...body.querySelectorAll('table')].find(t => /^版本\|發布日/.test([...t.querySelectorAll('thead th')].map(x => x.textContent.trim()).join('|')));
    if (!tbl) return;
    const items = [...tbl.querySelectorAll('tbody tr')].map(tr => ({ el: tr, text: tr.textContent, ver: tr.cells[0].textContent.trim() }));
    const cli = it => !!parseCcVersion(it.ver);
    tbl.before(listFilter(body, items, [{ key: 'k', label: '看哪種', opts: [
      { v: 'cli', label: 'Claude Code CLI', test: cli }, { v: 'sdk', label: 'SDK 與其他', test: it => !cli(it) },
      { v: 'warn', label: '有 ⚠️ 的', test: it => it.text.includes('⚠️') }] }], { unit: '列' }));
    if (!ch) return;
    const newer = newerThanLatest(items.filter(cli).map(it => it.ver.replace(/^v/, '')), ch);
    const p = document.createElement('p');
    p.className = 'rchan';
    p.innerHTML = `<b>stable ${esc(ch.stable)}</b>${ch.latest ? `<b>latest ${esc(ch.latest)}</b>` : ''}${ch.checked ? `<span>${esc(ch.checked)} 查證</span>` : ''}${
      newer.length ? `<span class="rchan__more">查證之後又記錄 ${newer.length} 版：${newer.map(esc).join('、')}，還沒核對在哪條通道</span>` : ''}`;
    const callout = body.querySelector(':scope > blockquote');
    if (callout) callout.after(p); else body.prepend(p);
  }

  // 官方補了沒：狀態篩選、⟨G-nn⟩ 換成跳到細節的連結、核對日整欄相同就抽成一句
  function enhanceGapPage(id, body) {
    const tbl = body && [...body.querySelectorAll('table')].find(t => (t.querySelector('thead th') || {}).textContent === '你痛的是什麼');
    if (!tbl) return;
    const slot = {};
    body.querySelectorAll('li').forEach(li => {
      const m = /^⟨G-(\d+[a-z]?)⟩/.exec(li.textContent.trim());
      if (m && !slot[m[1]]) { slot[m[1]] = `gap-g-${m[1]}`; li.id = slot[m[1]]; }
    });
    tbl.querySelectorAll('td').forEach(td => {
      td.innerHTML = td.innerHTML.replace(/⟨G-(\d+[a-z]?)⟩/g, (m, n) => (slot[n]
        ? `<a class="gapgo" href="${esc(routeHash({ view: 'page', id, anchor: slot[n] }))}">看細節</a>` : m));
    });
    const trs = [...tbl.querySelectorAll('tbody tr')], heads = [...tbl.querySelectorAll('thead th')];
    const col = heads.findIndex(th => th.textContent.trim() === '核對日');
    const days = new Set(trs.map(tr => (tr.cells[col] ? tr.cells[col].textContent.trim() : '')));
    let note = '';
    if (col >= 0 && days.size === 1 && /^\d{4}-\d{2}-\d{2}$/.test([...days][0])) {
      note = `全表核對到 ${[...days][0]}。`;
      [heads[col], ...trs.map(tr => tr.cells[col])].forEach(c => c.classList.add('lf-off'));
    }
    const items = trs.map(tr => ({ el: tr, text: tr.textContent, st: tr.cells[1].textContent.trim() }));
    tbl.before(listFilter(body, items, [{ key: 'g', label: '官方', opts: [['❌', '還沒補'], ['🧪', '補一半'], ['✅', '已補']]
      .map(([v, label]) => ({ v, label, test: it => it.st.startsWith(v) })) }], { unit: '列', note }));
  }

  // 沒有自己標題的條目（清單項）也要能被連到：拿條目開頭的粗體字當錨點。
  // 值＝第幾個粗體字是條目名（已知問題頁的第一個是狀態）。
  const LEAD_ITEM_PAGES = { 'claude-code-known-issues': 1, 'enterprise-tool-tracker': 0 };
  function tagLeadItems(id, body) {
    const nth = LEAD_ITEM_PAGES[id];
    if (nth === undefined || !body) return;
    body.querySelectorAll('li').forEach(li => {
      const b = li.querySelectorAll('strong')[nth];
      const slug = b && headingSlug(b.textContent);
      if (slug && !li.id && !document.getElementById(slug)) li.id = slug;
    });
  }

  // ── 模型頁頂的陣容條：現行四款一列、同族各代一列 ──────────────────────────────
  // 資料：build_web.py build_model_lineup。手機只留同族那一列與一句說明，頁頂 callout 才落在第一屏。
  function modelBarHtml(item) {
    const L = (window.WIKI_DATA || {}).modelLineup;
    if (!L || !item.modelRole) return '';
    const tab = (m, label, note) => `<a class="wfam__tab${m.id === item.id ? ' is-on' : ''}" href="${esc(routeHash({ view: 'page', id: m.id }))}"${m.id === item.id ? ' aria-current="page"' : ''} title="${esc(m.name)}">${esc(label)}${note ? `<small>${esc(note)}</small>` : ''}</a>`;
    const pickHref = esc(routeHash({ view: 'page', id: 'model-comparison' }));
    const fam = L.families[item.modelFamily] || [];
    const me = fam.find(m => m.id === item.id), now = fam[0];
    const line = item.modelRole === '限定機構' ? `本頁的模型只開放給授權機構，一般帳號不能用；能用的看<a href="${pickHref}">選型對照</a>。`
      : item.modelRole !== '現行' && me ? `本頁是${item.modelRole === 'Legacy' ? ' Legacy' : '前代'}${me.retire ? `，退役${esc(me.retire)}` : ''}；新專案看 <a href="${esc(routeHash({ view: 'page', id: now.id }))}">${esc(now.name)}</a>。`
      : '';
    return `<div class="mline${fam.length || line ? '' : ' mline--now-only'}">
<nav class="wfam mline__now" aria-label="現行模型"><span class="mline__k">現行</span>${L.current.map(m => tab(m, m.name, m.position)).join('')}<a class="wfam__tab mline__pick" href="${pickHref}">選型對照</a></nav>
${fam.length ? `<nav class="wfam mline__fam" aria-label="${esc(item.modelFamily)} 各代"><span class="mline__k">${esc(item.modelFamily)}</span>${fam.map(m => tab(m, m.name.replace(item.modelFamily + ' ', ''), m.role)).join('')}</nav>` : ''}
${line ? `<p class="mline__note">${line}</p>` : ''}
</div>`;
  }

  // ── Markdown → HTML (+ wikilink resolution) — shared by wiki 詳頁與週報 ───────
  // opts.short：只顯示末段名稱（如 topics/model-comparison → model-comparison）並加
  // detail__wikilink--short class。**目前無呼叫端** `[2026-08-30]`——原本唯一的使用者是
  // 週報判準欄，該欄已依使用者裁決不再渲染；對應 CSS 已一併移除，故此路徑現無樣式。
  // 保留參數本身（一個三元式）以免日後需要時重寫；要再用須同時補回 CSS。
  // slug → 中文頁名（查無則回傳 null）；wikilink 按鈕優先顯示中文名，
  // 冷讀者不需自己完成 slug ↔ 中文名的對映（2026-07-28 讀者 review）
  function wikiPageName(id) {
    const wdata = window.WIKI_DATA || {};
    if (id === 'feature-radar') return '功能熱度雷達';
    const hit = (wdata.entities || []).find(e => e.id === id) || (wdata.topics || []).find(t => t.id === id);
    return (hit && hit.name) ? hit.name : null;
  }

  // 內嵌到 onclick 屬性裡的 JS 字面值：反斜線／引號／< 都得中和，
  // 否則錨點含引號的頁面會把整段 handler 打斷。
  function jsStr(s) {
    return String(s)
      .replace(/\\/g, '\\\\')
      .replace(/'/g, "\\'")
      .replace(/"/g, '\\x22')
      .replace(/</g, '\\x3C');
  }

  // [[頁面#錨點|別名]] 三段拆解。marked 在表格內會把 \| 還原成 |，表格外則原樣
  // 留著反斜線，兩種都要吃掉（語法契約見 CLAUDE.md「連結與嵌入語法」）。
  function parseWikilink(raw) {
    const s = String(raw).replace(/\\([|#])/g, '$1');
    const bar    = s.indexOf('|');
    const alias  = bar >= 0 ? s.slice(bar + 1).trim() : '';
    const target = (bar >= 0 ? s.slice(0, bar) : s).trim();
    const hash   = target.indexOf('#');
    return {
      page:   (hash >= 0 ? target.slice(0, hash) : target).trim(),
      anchor: hash >= 0 ? target.slice(hash + 1).trim() : '',
      alias,
    };
  }

  // 渲染出來的 wikilink 一律是帶 data-wl-* 的按鈕，不掛 onclick：點擊／滑過／鍵盤 focus
  // 由下方「就地預覽」的委派處理器接手（點一下浮出預覽，預覽裡的「前往」才走路由換頁；
  // 鍵盤 Enter 直接前往）。三種目標：
  //   data-wl-page（＋data-wl-anchor） wiki 頁／某一段
  //   data-wl-date                     站上有的日報（[[news/YYYY-MM-DD]]）
  //   data-wl-self（＋data-wl-anchor） [[#本頁標題]]
  function wikilinkButtonHtml(raw, opts = {}) {
    const { page: p, anchor, alias } = parseWikilink(raw);
    const cls = 'detail__wikilink detail__wikilink--link' + (opts.short ? ' detail__wikilink--short' : '');
    const aria = 'aria-expanded="false" aria-haspopup="dialog"';
    // [[#標題]] — 同頁段落跳轉，不離開目前頁面
    if (!p) {
      if (!anchor) return '';
      return `<button type="button" class="${cls}" data-wl-self="1" data-wl-anchor="${esc(anchor)}" ${aria}>${esc(alias || anchor)}</button>`;
    }
    // news/ 連結：站上有那天的日報才變成真連結，沒有就維持純文字
    if (p.startsWith('news/')) {
      const date = p.slice(5);
      if (digestEntry(date)) {
        return `<button type="button" class="${cls} detail__wikilink--news" data-wl-date="${esc(date)}" ${aria}>${esc(alias || date + ' 日報')}</button>`;
      }
      return `<span class="detail__wikilink">${esc(alias || p)}</span>`;
    }
    const wiId = wikilinkTargetId(p);
    const label = alias || wikiPageName(wiId) || (opts.short ? p.split('/').pop() : p);
    return `<button type="button" class="${cls}" data-wl-page="${esc(wiId)}"${anchor ? ` data-wl-anchor="${esc(anchor)}"` : ''} ${aria}>${esc(label)}</button>`;
  }

  // wikilink 路徑 → 頁 id（entities/x、topics/x、根頁 feature-radar／overview／feature-radar-archive-*）
  function wikilinkTargetId(p) {
    if (p.startsWith('entities/')) return p.slice(9);
    if (p.startsWith('topics/')) return p.slice(7);
    return p;
  }

  // 頁 id → openWikiPage 的 type（只影響詳頁的型別標籤 fallback）
  function wikiTypeOf(id) {
    if (id === 'feature-radar') return 'radar';
    if (id === 'overview' || id === 'index' || /^feature-radar-archive/.test(id)) return 'overview';
    const wdata = window.WIKI_DATA || {};
    return (wdata.topics || []).some(t => t.id === id) ? 'topic' : 'entity';
  }

  function digestIndexList() { return (window.WIKI_DATA || {}).digestIndex || []; }
  let _digestByDate = null, _digestByDateSrc = null;
  function digestEntry(date) {
    const idx = digestIndexList();
    if (_digestByDateSrc !== idx) { _digestByDate = new Map(idx.map(d => [d.date, d])); _digestByDateSrc = idx; }
    return _digestByDate.get(date) || null;
  }
  function latestDigestDate() {
    return digestIndexList().reduce((m, d) => (d.date > m ? d.date : m), '');
  }

  // 交給 marked 之前的共同前處理（所有 marked.parse 都走這裡）。
  // 程式碼先抽成佔位符，裡面的 [[…]] 與 ** 是作者要原樣顯示的字，不替換。
  function prepMarkdown(md) {
    const codes = [];
    const hide = m => { codes.push(m); return `\uE000${codes.length - 1}\uE001`; };
    let out = String(md || '')
      .replace(/^([ \t]*)(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t]*\2[ \t]*$/gm, hide)
      .replace(/(?<!`)(`+)(?!`)((?:(?!\n[ \t]*\n)[\s\S])*?[^`])\1(?!`)/g, hide);
    out = fixCjkBold(out).replace(/\[\[([^\]]+)\]\]/g, (_, p) => `<WIKILINK>${p}</WIKILINK>`);
    return out.replace(/\uE000(\d+)\uE001/g, (_, i) => codes[+i]);
  }

  // CommonMark 的粗體規則假設詞與詞之間有空格：「**狀態：**還在吵」收尾的 ** 前面是標點、
  // 後面緊接文字，不算收尾，星號就直接印出來。這種配對改寫成 <strong>，其餘留給 marked。
  // 逐段（硬換行的續行算同一段；表格逐格）配對；該段的 ** 不成雙就整段不動。
  function fixCjkBold(md) {
    const P = /[\p{P}\p{S}\uE000\uE001]/u, W = /^$|\s/;
    const seg = t => {
      const at = [];
      for (const m of t.matchAll(/(?<![*\\])\*\*(?!\*)/g)) at.push(m.index);
      if (!at.length || at.length % 2) return t;
      let out = '', from = 0;
      for (let i = 0; i < at.length; i += 2) {
        const a = at[i], b = at[i + 1], inner = t.slice(a + 2, b);
        const pre = t.slice(0, a).slice(-1), post = t.slice(b + 2, b + 3);
        const first = inner.slice(0, 1), last = inner.slice(-1);
        if (W.test(first) || W.test(last)) continue;
        const openBad = P.test(first) && !W.test(pre) && !P.test(pre);
        const closeBad = P.test(last) && !W.test(post) && !P.test(post);
        if (!openBad && !closeBad) continue;
        out += t.slice(from, a) + '<strong>' + inner + '</strong>';
        from = b + 2;
      }
      return out + t.slice(from);
    };
    return md.split(/\n(?=\s*(?:\n|$|[-*+] |\d+[.)] |#|>|\|))/).map(b => (!b.includes('**') ? b
      : /^\s*\|/.test(b) ? b.split(/(?<!\\)\|/).map(seg).join('|') : seg(b))).join('\n');
  }

  function linkifyWikilinks(html) {
    return html.replace(/<WIKILINK>([^<]+)<\/WIKILINK>/g, (_, p) => wikilinkButtonHtml(p));
  }

  // 純內文片段（無 H1／無 meta 前綴）→ HTML，供週報期刊版面各段落使用
  // 週報專文（W40 起深挖改為多篇記者專文，每篇是 `#### 專欄｜標題`）：把專欄名拆成上方小字，
  // 讀者一眼看出這篇是哪位記者的。沒有「｜」的 h4 原樣保留（舊期單篇深挖不受影響）。
  function weeklyDeskHeads(html) {
    return html.replace(/<h4([^>]*)>([^<｜]{1,12})｜([\s\S]*?)<\/h4>/g,
      (m, attrs, desk, title) => `<h4${attrs} class="weekly-desk"><span class="weekly-desk__name">${desk.trim()}</span><span class="weekly-desk__title">${title.trim()}</span></h4>`);
  }

  function mdToHtml(md) {
    if (!md) return '';
    if (typeof marked === 'undefined') {
      return `<pre style="white-space:pre-wrap;font-size:var(--fs-small)">${esc(md)}</pre>`;
    }
    return linkifyWikilinks(marked.parse(prepMarkdown(md)));
  }

  // 表格儲存格等單行文字（不包 <p>）：跳脫＋解析 wikilink，不跑完整 marked
  // 另轉兩種行內 markdown：`code` 與 [文字](http…)。先把 code 抽成佔位符，
  // 免得 code 裡的方括號被當成連結；連結只認 http(s)，其餘原樣留字。
  function weeklyInlineText(text) {
    const codes = [];
    let out = esc(text || '').replace(/`([^`\n]+)`/g, (_, c) => {
      codes.push(c);
      return `\u0000${codes.length - 1}\u0000`;
    });
    out = out.replace(/\[\[([^\]]+)\]\]/g, (_, p) => wikilinkButtonHtml(p));
    out = out.replace(/\[([^\]\n]+)\]\((https?:\/\/[^\s)]+)\)/g,
      (_, label, url) => `<a href="${url}" target="_blank" rel="noopener">${label}</a>`);
    return out.replace(/\u0000(\d+)\u0000/g, (_, i) => `<code>${codes[+i]}</code>`);
  }

  // 頭條敘事 deck：取 §H2 title 冒號後半（如「一、頭條敘事：X」→「X」）；
  // 無冒號則去掉「頭條敘事」前綴後渲染；再取不到就不渲染（淡週容忍，見 P1-2）。
  function weeklyHeadlineDeck(title) {
    if (!title) return '';
    const idx = title.search(/[：:]/);
    if (idx !== -1 && idx < title.length - 1) return title.slice(idx + 1).trim();
    const stripped = title.replace(/^[一二三四五六七八九十百]+[、.]?\s*頭條敘事\s*/, '').trim();
    return (stripped && stripped !== title) ? stripped : '';
  }

  // 段首粗體導語（如「**產品定位：**…」）升級為 run-in 錨點樣式——純渲染層處理，
  // 不動 wiki markdown 來源。判準：段落開頭 <strong> 且內容以全形冒號結尾。
  function markRunInLeads(html) {
    return html.replace(/<p><strong>([^<]*：)<\/strong>/g, '<p><strong class="run-in-lead">$1</strong>');
  }

  // ── 懸置標記的渲染層摺疊 ────────────────────────────────────────────────
  // markdown 來源不動（Obsidian 與 scripts/check_pending_markers.py 照舊吃四段式），
  // 只在網站上把「機器區」收起來：`❓ **待查證**（標 …｜查 …｜複 …｜訊 …）｜**題目**：內文`
  // 渲染成「❓ 待查證 ⋯ 題目：內文」，metadata 進 title（hover 可看）。
  // 語法規格見 `.claude/rules/wiki-ingest-format.md`「懸置標記語法」節；
  // 本組 regex 與該節的機械契約由 src/tests/test_pending_render_contract.py 對帳。
  const PENDING_KINDS = '待查證|查無官方';
  const PENDING_META_FIELDS = ['標', '查', '複', '訊'];
  // marked 產出的形狀：<strong>待查證</strong>（標 2026-08-07｜查 A、B｜複 …）｜<strong>題目</strong>：
  // 類別詞的粗體是規格要求，但表格儲存格裡的存量寫法有不加粗的，兩種都要吃；
  // 括號必須以「標」或「查」開頭才算 metadata，否則會誤吞正常的括號補述。
  const PENDING_META_RE =
    /((?:<strong>)?(?:待查證|查無官方)(?:<\/strong>)?)（((?:標|查)[^）]*)）(｜)?/g;
  const QID_RE = /(<li>\s*)?⟨Q-(\d+)⟩/g;

  // metadata 括號內含 wikilink 按鈕（探針常寫成 [[topics/x]]）——title 只能放純文字，
  // 故先剝掉標籤再入 title，按鈕本身連同括號一起收起來。
  function pendingMetaTitle(inner) {
    return inner.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
  }

  function collapsePendingMeta(html) {
    return html.replace(PENDING_META_RE, (_, kind, inner, bar) => {
      const title = pendingMetaTitle(inner);
      // 原文的「｜」是題目分隔符，留著；沒有它的（細節區條列）後面直接接「：」，
      // 此時不補空白，否則會渲染成「查無官方⋯ ：」那樣的懸空空格。
      return `${kind}<span class="pending-meta" tabindex="0" title="${esc(title)}">⋯</span>${bar || ''}`;
    });
  }

  // 表格儲存格裡的 ⟨Q-nn⟩ 短標記：把同頁「懸置細節」區該筆的首句掛進 title，
  // 讀者不必為了一個代號捲到頁尾。細節區條列本身（<li>⟨Q-nn⟩…）保留原樣不加 title。
  function pendingDetailMap(md) {
    const map = {};
    const re = /^\s*-\s*⟨Q-(\d+)⟩\s*(.+)$/gm;
    let m;
    while ((m = re.exec(md || '')) !== null) {
      const plain = m[2]
        .replace(/\[\[(?:[^\]|]+\|)?([^\]]+)\]\]/g, '$1')
        .replace(/\*{1,3}([^*]+)\*{1,3}/g, '$1')
        .replace(/（(?:標|查)[^）]*）/g, '')
        .trim();
      const first = plain.split(/[。\n]/)[0].trim();
      if (first) map[m[1]] = first.slice(0, 200);
    }
    return map;
  }

  function annotateQids(html, detailMap) {
    return html.replace(QID_RE, (whole, liPrefix, n) => {
      if (liPrefix || !detailMap[n]) return whole;
      return `<span class="pending-qid" tabindex="0" title="${esc(detailMap[n])}">⟨Q-${n}⟩</span>`;
    });
  }

  // 標頭欄位（**狀態：** …）在詳頁另有 metaRows 呈現，正文要剝掉。
  // 舊版只剝「緊接在 H1 下方」的一串欄位行：模板允許 H1 下先寫一句「這是什麼」，
  // 那句一出現，後面的欄位就全漏進正文（2026-10-23 發現，當時 10 頁中招）。
  // 標頭區＝H1 之後、第一個 `## `／`---`／`> ` 之前；區內欄位行全剝，其餘（那一句）保留。
  function stripHeaderFields(md) {
    const end = md.search(/^(?:## |---\s*$|> )/m);
    const head = end < 0 ? md : md.slice(0, end);
    const tail = end < 0 ? '' : md.slice(end);
    return head.replace(/^[ \t]*\*\*[^*\n]+[：:]\*\*[^\n]*(?:\n|$)/gm, '').replace(/^\s*\n+/, '') + tail;
  }

  function renderMarkdownBody(raw, opts = {}) {
    let md = raw || '';
    // H1 前可能有空行（frontmatter 與標題之間多一行的頁）——不吃掉的話正文會再印一次大標題
    md = md.replace(/^\s*#[^#][^\n]*\n/, '');
    if (opts.stripMeta !== false) {
      md = stripHeaderFields(md);
    }
    if (typeof marked === 'undefined') {
      return `<pre style="white-space:pre-wrap;font-size:var(--fs-small)">${esc(md)}</pre>`;
    }
    const detailMap = pendingDetailMap(md);
    const html = addHeadingIds(markRunInLeads(linkifyWikilinks(marked.parse(prepMarkdown(md)))));
    return annotateQids(collapsePendingMeta(html), detailMap);
  }

  // 這版 marked 不產生標題 id（headerIds 已移除），所以 md 內的 `[文字](#錨點)` 在站上
  // 全部是死連結。長頁面若要有可點的目錄就得自己補 id——slug 規則對齊 GitHub：
  // 轉小寫、去標點、空白換連字號，中日韓字元原樣保留。
  function headingSlug(text) {
    return text
      .replace(/<[^>]*>/g, '')
      .trim()
      .toLowerCase()
      .replace(/[^\w一-鿿\- ]/g, '')
      .trim()
      .replace(/\s+/g, '-');
  }

  function addHeadingIds(html) {
    const seen = new Set();
    return html.replace(/<h([2-4])>([\s\S]*?)<\/h\1>/g, (m, level, inner) => {
      let id = headingSlug(inner);
      if (!id) return m;
      let n = 1;
      while (seen.has(id)) id = `${headingSlug(inner)}-${n++}`;
      seen.add(id);
      return `<h${level} id="${id}">${inner}</h${level}>`;
    });
  }

  // [[頁面#錨點]] 的落地點：錨點文字走 headingSlug 對上 addHeadingIds 產的 id。
  // 對不上就不捲（頁面標題改名是常態，讀者停在頁首仍讀得到內容）。
  // 目錄對重名標題用的是 addHeadingIds 產的 id（如 `2026-11-1`），故 slug 對不上時再試原字串當 id。
  window.scrollToAnchor = function (anchorText) {
    const raw = String(anchorText || '');
    const id = headingSlug(raw);
    const el = (id && document.getElementById(id)) || (raw && document.getElementById(raw));
    if (!el) return false;
    // 落點被頁內篩選藏起來：先還原篩選
    const host = el.closest('.detail__body');
    if (host && host._clearFilter && el.closest('.lf-off')) host._clearFilter();
    // 刻意用瞬移不用 smooth：跨頁跳段常是數千 px，平滑動畫既慢又暈。
    // 扣掉所有黏在頂部的列（導覽列＋詳頁工具列＋窄螢幕目錄列），否則標題會被壓在底下。
    const top = el.getBoundingClientRect().top + window.scrollY - stickyOffset() - 12;
    window.scrollTo(0, Math.max(0, Math.round(top)));
    return true;
  };

  // 標題元素 → 網址用的錨點：能還原成同一個 id 就用標題原文，重名標題（id 帶 -1）用 id
  function headingAnchor(el) {
    const text = el.textContent.replace(/\s+/g, ' ').trim();
    return headingSlug(text) === el.id ? text : el.id;
  }

  // wiki 單頁正文裡 `[文字](#錨點)` 的 href → 和目錄同一種路由網址，
  // 這樣才會進瀏覽歷史、扣掉黏頂列、能複製網址。不是頁內錨點回 null。
  function inPageHash(href, id, anchorOf) {
    if (!/^#[^/]/.test(href || '')) return null;
    let raw = href.slice(1);
    try { raw = decodeURIComponent(raw); } catch (e) { /* 壞的百分號編碼：照原字串 */ }
    return routeHash({ view: 'page', id, anchor: anchorOf(raw) || raw });
  }
  function routeInPageLinks(id, body) {
    if (!body) return;
    const anchorOf = raw => {
      const el = document.getElementById(raw);
      return el && /^H[2-4]$/.test(el.tagName) ? headingAnchor(el) : raw;
    };
    body.querySelectorAll('a[href^="#"]').forEach(a => {
      const h = inPageHash(a.getAttribute('href'), id, anchorOf);
      if (h) a.setAttribute('href', h);
    });
  }

  // 視窗頂端被黏性元素蓋住的高度：詳頁工具列（它自己黏在導覽列下方）＋窄螢幕目錄列
  function stickyOffset() {
    const bar = document.querySelector('#view-detail.is-active .detail__topbar');
    let y;
    if (bar) y = (parseFloat(getComputedStyle(bar).top) || 0) + bar.offsetHeight;
    else { const nav = document.querySelector('.nav'); y = nav ? nav.offsetHeight : 0; }
    const m = document.querySelector('#view-detail.is-active .wtoc-m');
    if (m && m.offsetHeight) { const s = m.querySelector('summary'); y += s ? s.offsetHeight : 0; }
    return y;
  }

  // ── 目錄短標籤 ──────────────────────────────────────────────────────────────
  // 標題常寫成「來源名：發生了什麼（日期，補充）」，目錄只印中間那段；完整標題放 title。
  // 冒號前不一定是來源，也可能是人名或產品（「Jack Clark：」「Claude Code v2.1.352：」），
  // 所以只拿掉認得的來源名與網域；認不得就留著。
  const TOC_LABEL_MAX = 18;   // 全形字數；半形字算半個
  const TOC_SOURCES = new Set(['官方', 'anthropic 官方', 'anthropic 官方部落格', 'anthropic blog',
    'abc news', 'ap news', 'axios', 'bankinfosecurity', "barron's", 'bbc', 'benzinga', 'biggo finance', 'billboard',
    'bloomberg', 'bloomberg government', 'business insider', 'cbs', 'cbs news', 'citywire', 'cnbc', 'cnn', 'coindesk',
    'coinpaper', 'cso online', 'decrypt', 'dev.to', 'devops.com', 'esecurity planet', 'euronews', 'fast company',
    'fedscoop', 'ff news', 'financial times', 'forbes', 'fortune', 'fox business', 'fox news', 'ft', 'gizmodo',
    'google news', 'hacker news', 'hollywood reporter', 'ibd', 'lesswrong', 'morningstar', 'nasdaq', 'nbc news',
    'notebookcheck', 'novara media', 'npr', 'ny post', 'nyt', 'pitchbook', 'politico', 'reuters', 'riabiz',
    'semianalysis', 'tbij', 'techcrunch', 'techrepublic', 'techspot', 'telegraph', 'the decoder', 'the defiant',
    'the guardian', 'the hacker news', 'the i paper', 'the independent', 'the information', 'the new stack',
    'the register', 'the times', 'times of india', 'triblive', 'washington post', 'wccftech', 'wsj',
    'yahoo finance', 'zerohedge',
    // 安全頁常見的媒體（2026-12-25 掃四個安全子頁的標題前綴補上）
    'ai weekly', 'bleepingcomputer', 'cio', 'cisco blogs', 'cloud computing news', 'computer weekly', 'cybernews',
    'cybersecuritynews', 'dark reading', 'gbhackers', 'gbhackers news', 'gulf news', 'gurufocus', 'hackernoon', 'hackread',
    'help net security', 'homeland411', 'how-to geek', 'ieee spectrum 投書', 'it brief asia', 'it brief uk',
    'martin cid magazine', 'medianama', 'moneycontrol', 'nh business review', 'officechai', 'ooda loop', 'reddit',
    'sc media', 'search engine journal', 'security boulevard', 'seeking alpha', 'show hn', 'siliconangle', 'sitepoint',
    'sq magazine', 'startup fortune', 'tech times', 'techradar', 'teiss', 'the atlantic', 'the verge', "tom's hardware",
    'venturebeat', 'zdnet', '朝日新聞', '조선일보']);
  // 尾端成對括號段：回 [前文, 括號內文]；沒有就回 null。括號可巢狀。
  function splitTailParen(t) {
    if (!/[）)]$/.test(t)) return null;
    let depth = 0;
    for (let i = t.length - 1; i >= 0; i--) {
      if (/[）)]/.test(t[i])) depth++;
      else if (/[（(]/.test(t[i]) && --depth === 0) {
        const head = t.slice(0, i).trim();
        return head ? [head, t.slice(i + 1, -1)] : null;
      }
    }
    return null;
  }
  function isSourcePrefix(s) {
    return s.replace(/（[^）]*）|\([^)]*\)|《[^》]*》/g, '').split(/[／/、＋]/).some(x => {
      const n = x.trim().replace(/\s*獨家$/, '').toLowerCase();
      return TOC_SOURCES.has(n) || /^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(n) && !/^v?\d/.test(n);
    });
  }
  // 目錄標籤的寬度：全形算 1、半形算 0.5
  function labelWidth(t) {
    let w = 0;
    for (const ch of t) w += ch.codePointAt(0) < 0x2000 ? 0.5 : 1;
    return w;
  }
  function clipLabel(t, max) {
    let w = 0, out = '';
    for (const ch of t) {
      w += ch.codePointAt(0) < 0x2000 ? 0.5 : 1;
      // 斷在英文字中間就退到前一個字，除非那個字佔了大半
      const cut = /[A-Za-z]/.test(ch) ? out.replace(/[A-Za-z]+$/, '') : out;
      if (w > max) return (cut.length > out.length / 2 ? cut : out).replace(/[\s，、。：；（(「／/·—-]+$/, '') + '…';
      out += ch;
    }
    return out;
  }
  // withDate：條目標題（h3）的括號以日期開頭時，把「月-日」提到最前面。
  // keepParen：留著尾端括號（同名標題只差在括號裡，如「最新功能（2026-12）」）。
  // 括號只在「裡面是日期或條數」或「留著會超過上限」時才剝：「Alibaba（Qwen）」的 Qwen 正是讀者要找的字。
  // 月份標題（YYYY-MM 開頭）的標籤就是月份：括號照剝，裡面的日期也不提前。
  function tocLabel(text, withDate, keepParen) {
    const full = String(text || '').replace(/\s+/g, ' ').trim();
    let t = full.replace(/^[\p{Extended_Pictographic}\uFE0F\u200D\s]+/u, '') || full, date = '', p;
    const month = /^\d{4}-\d{2}/.test(t);
    while (!keepParen && (p = splitTailParen(t))) {
      if (!month && !/\d{2}-\d{2}|\d+ ?[條則]/.test(p[1]) && labelWidth(t) <= TOC_LABEL_MAX) break;
      const d = p[1].match(/^(?:\d{4}-)?(\d{2}-\d{2})(?!\d)/);
      if (d && !month) date = d[1];
      t = p[0];
    }
    const m = t.match(/^([^：]{1,80})：\s*(.+)$/);
    if (m && isSourcePrefix(m[1])) t = m[2];
    t = clipLabel(t, TOC_LABEL_MAX);
    return withDate && date ? `${date} ${t}` : t;
  }

  // 投資判讀的目錄項：日期＋線名（線名由 enhanceJudgements 寫在 data-toc-line）
  function tocJudgeLabel(text, line) {
    const d = /(\d{2}-\d{2})）$/.exec(text);
    return `${d ? d[1] + ' ' : ''}${clipLabel(line, TOC_LABEL_MAX)}`;
  }

  // ── 頁內目錄（wiki 單頁）────────────────────────────────────────────────────
  // 桌機：正文右側黏性目錄；≤860px：黏在工具列下方的下拉，摺疊時顯示目前所在節。
  // h2 少於 3 個且標題總數少於 6 的短頁不顯示。目錄項是真的路由連結（#/wiki/<id>/<標題>），點擊走 go()。
  // h2 永遠列出；h3 只在目前讀到的那個 h2 底下展開，其餘 h2 只標則數。
  // 一節的 h3 超過 TOC_SUB_MAX 就不列，改印一行「正在讀：〈短名〉」跟著捲動換。
  // 收的是目錄，正文一律不收合（全庫三百多個錨點指向月份標題，收合會打壞跳轉與頁內搜尋——已裁決）。
  const TOC_SUB_MAX = 12;
  let toc = null;
  function tocReset() {
    toc = null;
    const d = document.querySelector('#view-detail .detail');
    if (d) d.classList.remove('detail--wtoc');
  }
  function tocTopVar() {
    const bar = document.querySelector('#view-detail .detail__topbar');
    if (!bar || !bar.offsetHeight) return;
    const y = (parseFloat(getComputedStyle(bar).top) || 0) + bar.offsetHeight;
    document.documentElement.style.setProperty('--wtoc-top', Math.round(y) + 'px');
  }
  // 標題清單 → 以 h2 分組。第一個 h2 之前的 h3 自成一組（head 為 null）。
  function tocGroups(items) {
    const groups = [];
    items.forEach(it => {
      if (!it.sub) groups.push({ head: it, subs: [] });
      else {
        if (!groups.length) groups.push({ head: null, subs: [] });
        groups[groups.length - 1].subs.push(it);
      }
      it.grp = groups.length - 1;
    });
    return groups;
  }
  function tocListHtml(groups, hrefOf) {
    const link = (it, cls, extra) => `<a class="wtoc__a${cls}" href="${esc(hrefOf(it))}" data-for="${esc(it.id)}" title="${esc(it.text)}"><span class="wtoc__t">${esc(it.label)}</span>${extra || ''}</a>`;
    return groups.map((g, k) => {
      const n = g.subs.length;
      const count = n ? `<span class="wtoc__n" aria-label="${n} 則">${n}</span>` : '';
      const subs = !n ? '' : n > TOC_SUB_MAX
        ? '<a class="wtoc__a wtoc__a--sub wtoc__a--now" hidden></a>'
        : `<div class="wtoc__subs"${g.head ? ' hidden' : ''}>${g.subs.map(it => link(it, ' wtoc__a--sub')).join('')}</div>`;
      return `<div class="wtoc__grp" data-grp="${k}">${g.head ? link(g.head, '', count) : ''}${subs}</div>`;
    }).join('');
  }
  function buildToc(id) {
    const content = $('#detail-content');
    const detail = document.querySelector('#view-detail .detail');
    const body = content && content.querySelector('.detail__body');
    if (!body || !detail) return;
    const heads = Array.from(body.querySelectorAll(':scope > h2[id], :scope > h3[id]'));
    // 短頁（h2 少於 3）不顯示；但 h2 少、底下 h3 一長串的長頁（如已知問題：2 個 h2、十幾組 h3）照樣要有
    if (heads.filter(h => h.tagName === 'H2').length < 3 && heads.length < 6) return;
    const items = heads.map(h => {
      const text = h.textContent.replace(/\s+/g, ' ').trim();
      const sub = h.tagName === 'H3';
      return { el: h, id: h.id, text, anchor: headingAnchor(h), sub, label: h.dataset.tocLine ? tocJudgeLabel(text, h.dataset.tocLine) : tocLabel(text, sub) };
    });
    const groups = tocGroups(items);
    // 同一層縮短後撞名的，把括號留回來
    [groups.map(g => g.head).filter(Boolean), ...groups.map(g => g.subs)].forEach(level => {
      const seen = {};
      level.forEach(it => { seen[it.label] = (seen[it.label] || 0) + 1; });
      level.forEach(it => { if (seen[it.label] > 1) it.label = tocLabel(it.text, it.sub, true); });
    });
    const hrefOf = it => routeHash({ view: 'page', id, anchor: it.anchor });
    const links = tocListHtml(groups, hrefOf);
    const main = document.createElement('div');
    main.className = 'wtoc-main';
    while (content.firstChild) main.appendChild(content.firstChild);
    const aside = document.createElement('aside');
    aside.className = 'wtoc';
    aside.setAttribute('aria-label', '本頁目錄');
    aside.innerHTML = `<div class="wtoc__h">本頁目錄</div><nav class="wtoc__list">${links}</nav>`;
    const wrap = document.createElement('div');
    wrap.className = 'wtoc-wrap';
    wrap.appendChild(main);
    wrap.appendChild(aside);
    content.appendChild(wrap);
    const m = document.createElement('details');
    m.className = 'wtoc-m';
    m.innerHTML = `<summary><span class="wtoc-m__label">本頁目錄</span><span class="wtoc-m__cur"></span></summary><nav class="wtoc-m__list">${links}</nav>`;
    m.addEventListener('click', e => { if (e.target.closest('a')) m.open = false; });
    body.parentNode.insertBefore(m, body);
    detail.classList.add('detail--wtoc');
    toc = { items, groups, hrefOf, aside, m, cur: null };
    tocTopVar();
    tocSpy();
  }
  // 只留目前這一組展開；則數與展開後的清單二選一
  function tocShow(box, cur) {
    box.querySelectorAll('.wtoc__grp').forEach(el => {
      const g = toc.groups[+el.dataset.grp], on = +el.dataset.grp === cur.grp;
      el.classList.toggle('is-open', on);
      const subs = el.querySelector('.wtoc__subs'), n = el.querySelector('.wtoc__n'), now = el.querySelector('.wtoc__a--now');
      if (subs) { subs.hidden = !on && !!g.head; if (n) n.hidden = on; }
      if (now) {
        now.hidden = !(on && cur.sub);
        if (!now.hidden) {
          now.dataset.for = cur.id;
          now.setAttribute('href', toc.hrefOf(cur));
          now.title = cur.text;
          now.textContent = `正在讀：${cur.label}`;
        }
      }
    });
    box.querySelectorAll('.wtoc__a').forEach(a => {
      const on = !a.hidden && a.dataset.for === cur.id;
      a.classList.toggle('is-on', on);
      if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
    });
  }
  // 讀到哪一節：最後一個捲過 line 的標題。被篩選藏起來的標題沒有版面盒、top 是 0，不能算讀過
  function tocCurrent(items, line) {
    const shown = items.filter(it => it.el.getClientRects().length);
    let cur = shown[0] || items[0];
    for (const it of shown) { if (it.el.getBoundingClientRect().top <= line) cur = it; else break; }
    return cur;
  }
  function tocSpy() {
    if (!toc || !document.querySelector('#view-detail.is-active')) return;
    const cur = tocCurrent(toc.items, stickyOffset() + 24);
    if (toc.cur === cur.id) return;
    toc.cur = cur.id;
    [toc.aside, toc.m].forEach(box => tocShow(box, cur));
    const label = toc.m.querySelector('.wtoc-m__cur');
    const head = toc.groups[cur.grp].head;
    if (label) label.textContent = cur.sub && head ? `${clipLabel(head.label, 8)} › ${cur.label}` : cur.label;
    // 側欄自己會捲（長目錄）：讓目前節留在側欄可視範圍內，只捲側欄、不動視窗
    const a = toc.aside.querySelector('.wtoc__a.is-on'), box = toc.aside;
    if (a && box.scrollHeight > box.clientHeight + 2) {
      if (a.offsetTop < box.scrollTop + 30 || a.offsetTop + a.offsetHeight > box.scrollTop + box.clientHeight - 30) {
        box.scrollTop = Math.max(0, a.offsetTop - box.clientHeight / 3);
      }
    }
  }
  function tocRefresh() { if (toc) { toc.cur = null; tocSpy(); } }
  let _tocTick = false;
  window.addEventListener('scroll', () => {
    if (!toc || _tocTick) return;
    _tocTick = true;
    setTimeout(() => { _tocTick = false; tocSpy(); }, 60);
  }, { passive: true });
  window.addEventListener('resize', () => { tocTopVar(); tocRefresh(); closePeek(); });

  // ── 正文連結就地預覽 ─────────────────────────────────────────────────────────
  // 對 wiki 單頁、日報、週報裡渲染出來的 wikilink（wikilinkButtonHtml 產的 data-wl-* 按鈕）生效。
  // 可 hover 的裝置：滑過 180ms 浮出、離開 250ms 後關閉；點擊（含觸控）：點一下浮出並釘住，
  // 浮層裡的「前往」才換頁；鍵盤：focus 浮出、Enter 直接前往。Esc 與點外面關閉。
  // 內容只用已載入的 WIKI_DATA（不為預覽去抓整頁 markdown）。
  const WL_SEL = '.detail__wikilink--link[data-wl-page], .detail__wikilink--link[data-wl-date], .detail__wikilink--link[data-wl-self]';
  const WL_HOVER_MQ = window.matchMedia ? window.matchMedia('(hover: hover) and (pointer: fine)') : null;
  const wlCanHover = () => !!(WL_HOVER_MQ && WL_HOVER_MQ.matches);  // 每次現查：平板接鍵鼠、裝置模擬會變
  const peek = { el: null, for: null, pinned: false, openT: 0, closeT: 0 };

  function closePeek() {
    clearTimeout(peek.openT); clearTimeout(peek.closeT);
    if (peek.el) peek.el.remove();
    if (peek.for) { peek.for.setAttribute('aria-expanded', 'false'); peek.for.removeAttribute('aria-controls'); }
    peek.el = null; peek.for = null; peek.pinned = false;
  }

  function wlHref(wl) {
    const ds = wl.dataset;
    if (ds.wlDate) return routeHash({ view: 'daily', id: ds.wlDate });
    if (ds.wlPage) return routeHash({ view: 'page', id: ds.wlPage, anchor: ds.wlAnchor || '' });
    if (ds.wlSelf && curRoute && curRoute.view === 'page') return routeHash({ view: 'page', id: curRoute.id, anchor: ds.wlAnchor || '' });
    return '';
  }
  function wlActivate(wl) {
    const h = wlHref(wl);
    if (h) go(h);
    else if (wl.dataset.wlAnchor) scrollToAnchor(wl.dataset.wlAnchor);
  }

  function peekData(wl) {
    const ds = wl.dataset;
    if (ds.wlDate) {
      const e = digestEntry(ds.wlDate);
      if (!e) return null;
      const n = e.kind === 'reader' ? `當天更新 ${e.itemCount || 0} 頁` : `${e.articleCount || 0} 則新聞`;
      return { kind: '日報', name: `${ds.wlDate} 日報`, sec: '', gist: e.preview || '', date: n, go: '前往這一天' };
    }
    const latest = latestDigestDate();
    let id = ds.wlPage, self = false;
    if (ds.wlSelf) {
      if (!curRoute || curRoute.view !== 'page') {
        return { kind: '本頁', name: ds.wlAnchor || '', sec: '', gist: '', date: '', go: '前往這一段' };
      }
      id = curRoute.id; self = true;
    }
    const info = pageInfo(id);
    let kind;
    const curPage = curRoute && curRoute.view === 'page' ? curRoute.id : null;
    const fam = curPage ? familyOf(curPage) : null;
    if (self || id === curPage) kind = '本頁';
    else if (fam && fam.members.includes(id)) kind = id === fam.root ? '同家族 · 母頁' : '同家族 · 子題';
    else if (info.role === 'archive') kind = '封存頁';
    else kind = info.domain ? info.domain.replace(/^[^\s]+\s/, '') : 'wiki';
    const date = info.date ? `${info.newsDate === undefined ? '更新 ' : ''}${info.date}${(info.newsDate || info.date) === latest ? ' · 最新' : ''}` : '';
    return {
      kind, name: info.name, sec: ds.wlAnchor ? `§ ${ds.wlAnchor}` : '',
      gist: info.gist, date, go: ds.wlAnchor ? '前往這一段' : '前往這一頁',
    };
  }

  function openPeek(wl, pinned) {
    if (peek.for === wl) { if (pinned) peek.pinned = true; return; }
    closePeek();
    const d = peekData(wl);
    if (!d) return;
    const el = document.createElement('div');
    el.className = 'wpeek';
    el.id = 'wpeek';
    el.setAttribute('role', 'dialog');
    el.setAttribute('aria-label', `${d.name} 預覽`);
    el.innerHTML = `<div class="wpeek__kind">${esc(d.kind)}</div>
<div class="wpeek__name">${esc(d.name)}</div>
${d.sec ? `<div class="wpeek__sec">${esc(d.sec)}</div>` : ''}
${d.gist ? `<div class="wpeek__gist">${esc(d.gist)}</div>` : ''}
<div class="wpeek__foot"><span class="wpeek__date">${esc(d.date)}</span><button type="button" class="wpeek__go">${esc(d.go)} →</button></div>`;
    document.body.appendChild(el);
    // 定位：夾在視窗內（不造成橫向捲動），下方放不下就翻到上方
    const rects = wl.getClientRects();
    const first = rects[0] || wl.getBoundingClientRect(), last = rects[rects.length - 1] || first;
    const vw = document.documentElement.clientWidth, vh = window.innerHeight;
    const w = el.offsetWidth, h = el.offsetHeight;
    const left = Math.max(8, Math.min(first.left, vw - w - 8));
    let top = last.bottom + 6;
    if (top + h > vh - 8 && first.top - h - 6 >= stickyOffset() + 4) top = first.top - h - 6;
    el.style.left = Math.round(left + window.scrollX) + 'px';
    el.style.top = Math.round(top + window.scrollY) + 'px';
    peek.el = el; peek.for = wl; peek.pinned = !!pinned;
    wl.setAttribute('aria-expanded', 'true');
    wl.setAttribute('aria-controls', 'wpeek');
  }

  document.addEventListener('click', e => {
    const goBtn = e.target.closest && e.target.closest('.wpeek__go');
    if (goBtn && peek.for) { const wl = peek.for; closePeek(); wlActivate(wl); return; }
    const wl = e.target.closest && e.target.closest(WL_SEL);
    if (wl) {
      e.preventDefault();
      if (e.ctrlKey || e.metaKey) { const h = wlHref(wl); if (h) window.open(h, '_blank'); return; }
      if (e.detail === 0) { closePeek(); wlActivate(wl); return; }  // 鍵盤 Enter／空白鍵：直接前往
      if (peek.for === wl) { if (peek.pinned) closePeek(); else peek.pinned = true; return; }
      openPeek(wl, true);
      return;
    }
    if (peek.el && !peek.el.contains(e.target)) closePeek();
  });
  document.addEventListener('mouseover', e => {
    if (!wlCanHover() || !e.target.closest) return;
    const wl = e.target.closest(WL_SEL);
    if (wl || (peek.el && peek.el.contains(e.target))) clearTimeout(peek.closeT);
    if (wl && peek.for !== wl && !peek.pinned) {
      clearTimeout(peek.openT);
      peek.openT = setTimeout(() => openPeek(wl, false), 180);
    }
  });
  document.addEventListener('mouseout', e => {
    if (!wlCanHover() || !e.target.closest) return;
    const wl = e.target.closest(WL_SEL);
    const fromPeek = peek.el && peek.el.contains(e.target);
    if (!wl && !fromPeek) return;
    const to = e.relatedTarget;
    if (to && ((wl && wl.contains(to)) || (peek.el && peek.el.contains(to)) || (peek.for && peek.for.contains(to)))) return;
    clearTimeout(peek.openT);
    if (peek.el && !peek.pinned) { clearTimeout(peek.closeT); peek.closeT = setTimeout(closePeek, 250); }
  });
  document.addEventListener('focusin', e => {
    const wl = e.target.closest && e.target.closest(WL_SEL);
    if (wl && wl.matches(':focus-visible')) { clearTimeout(peek.closeT); openPeek(wl, false); return; }
    if (peek.el && !peek.pinned && !peek.el.contains(e.target)) closePeek();
  });
  // Esc 先關預覽（capture：搶在「Esc 關詳頁」之前，並擋下它）
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape' || !peek.el) return;
    closePeek();
    e.stopPropagation();
  }, true);

  // ── Weekly reports — journal layout（期刊版面，見 web-reader-design.md）──────
  function weeklySectionHeader(labelChars, en) {
    const spaced = esc(labelChars.split('').join(' '));
    const enHtml = en ? `<span class="section__h-en">${esc(en)}</span>` : '';
    return `<div class="section__h weekly-section__h"><span class="section__h-label">${spaced}</span>${enHtml}</div>`;
  }

  // 從 H1（如「本週深挖 · 2026-W30（07-20 ～ 07-26）」）萃取括號內日期區間；
  // 找不到就回傳空字串，masthead 優雅省略那一段（不強求所有週報標題都帶日期）。
  function weeklyDateRangeFromName(name) {
    const m = /[（(]([^）)]+)[）)]/.exec(name || '');
    return m ? m[1] : '';
  }

  // 由本期 id 推算下一週 id，供「回收槽」顯示——純前端字串運算，非真正的曆法
  // 換算（ISO 週偶有 53 週，這裡不處理，UI 標籤用途足夠）。
  function weeklyNextWeekId(id) {
    const m = /^(\d{4})-W(\d{2})$/.exec(id || '');
    if (!m) return '';
    let year = parseInt(m[1], 10);
    let week = parseInt(m[2], 10) + 1;
    if (week > 52) { week = 1; year += 1; }
    return `${year}-W${String(week).padStart(2, '0')}`;
  }

  function weeklyPrevWeekId(id) {
    const m = /^(\d{4})-W(\d{2})$/.exec(id || '');
    if (!m) return '';
    let year = parseInt(m[1], 10);
    let week = parseInt(m[2], 10) - 1;
    if (week < 1) { week = 52; year -= 1; }
    return `${year}-W${String(week).padStart(2, '0')}`;
  }

  // 「本週數字」說明文字取第一個句號之前；無句號的長文字才硬截斷。
  function weeklyTruncateStat(desc) {
    const d = desc || '';
    const periodIdx = d.indexOf('。');
    if (periodIdx !== -1) {
      const head = d.slice(0, periodIdx + 1);
      return { text: head, truncated: head.length < d.length };
    }
    if (d.length > 48) return { text: d.slice(0, 48) + '…', truncated: true };
    return { text: d, truncated: false };
  }

  // w：fetchWeekly() 回傳的單期週報物件。有結構化欄位（§A）時走期刊版面；
  // 舊 build（無 sections／無 lede）時 fallback 回整段 markdown 渲染，不可白屏。
  function renderWeeklyJournal(w) {
    const s = w.sections || {};
    const hasStructured = !!(w.lede || s.headline || s.discussion || s.nextweek || s.numbers);
    if (!hasStructured) {
      return `<div class="weekly-journal weekly-journal--legacy">
  <div class="weekly-card weekly-card--latest">
    <div class="weekly-card__id">${esc(w.id)}</div>
    <h2 class="weekly-card__title">${esc(w.name)}</h2>
    <div class="detail__body">${renderMarkdownBody(w.markdown)}</div>
  </div>
</div>`;
    }

    const dateRange = weeklyDateRangeFromName(w.name);
    const parts = [];

    parts.push(`<div class="weekly-journal">
  <div class="weekly-masthead">
    <div class="weekly-masthead__kicker">WEEKLY · ${esc(w.id)}${dateRange ? ' · ' + esc(dateRange) : ''}</div>
    <h1 class="weekly-masthead__title">本週<em>深挖</em></h1>
  </div>`);

    if (w.lede) {
      parts.push(`
  <div class="weekly-lede">
    <div class="weekly-lede__kicker">本週一句話</div>
    <blockquote class="weekly-lede__text">${esc(w.lede)}</blockquote>
  </div>`);
    }

    if (s.headline) {
      const deck = weeklyHeadlineDeck(s.headline.title);
      parts.push(`
  <div class="weekly-section">
    ${weeklySectionHeader('頭條敘事', 'headline')}${deck ? `
    <div class="weekly-headline__deck">${esc(deck)}</div>` : ''}
    <div class="weekly-headline">${mdToHtml(s.headline.body)}</div>
  </div>`);
    }

    // 本週要動的事緊接在頭條之後（2026-12-22）：它是全刊最短、讀者最用得上的一段，
    // 原本排在兩篇專文之後，讀者要先讀三千多字才看得到。markdown 裡它仍是第二節的一個 h3。
    if (s.discussion && s.discussion.actions) {
      parts.push(`
  <div class="weekly-section weekly-section--actions">
    <div class="weekly-actions">
      <div class="weekly-actions__kicker">本週要動的事 · TO DO</div>
      <div class="weekly-actions__body">${mdToHtml(s.discussion.actions)}</div>
    </div>
  </div>`);
    }

    if (s.discussion) {
      const d = s.discussion;
      parts.push(`
  <div class="weekly-section">
    ${weeklySectionHeader('技術討論', 'discussion & deep dive')}`);
      if (d.versionNote) {
        parts.push(`
    <div class="weekly-version">
      <span class="weekly-version__pill">本週版本</span>
      <div class="weekly-version__text">${mdToHtml(d.versionNote)}</div>
    </div>`);
      }
      // W41 起「本週版本」改題為「本週官方出了什麼」：新功能與新產品有固定位置，「這週最值得試的一項」與破壞性變更提醒是其中一行
      if (d.official) {
        parts.push(`
    <div class="weekly-official">
      <div class="weekly-official__kicker">本週官方出了什麼 · SHIPPED</div>
      <div class="weekly-official__body">${mdToHtml(d.official)}</div>
    </div>`);
      }
      if (d.roundup) {
        parts.push(`
    <div class="weekly-roundup">${mdToHtml(d.roundup)}</div>`);
      }
      if (d.deepDive) {
        parts.push(`
    <div class="weekly-deepdive">
      <div class="weekly-deepdive__kicker">深挖專欄 · DEEP DIVE</div>
      <h3 class="weekly-deepdive__title">${esc(d.deepDive.title)}</h3>
      <div class="weekly-deepdive__body">${weeklyDeskHeads(mdToHtml(d.deepDive.body))}</div>
    </div>`);
      }
      parts.push(`
  </div>`);
    }

    // 判準不渲染 `[2026-08-30 使用者裁決]`：它是給 check_weekly_ledger 的凍結契約
    // （尾端還掛著 ｜查證：探針關鍵字），不是給讀者的內容。markdown 與 JSON 照舊保留，
    // 凍結與逐條結算機制零改動；螢幕上只留「待回收 · Wnn」那一句——那是本節對讀者的承諾。
    if (s.nextweek) {
      const nextId = weeklyNextWeekId(w.id);
      const prevId = s.nextweek.recapFrom || weeklyPrevWeekId(w.id);
      const recap = s.nextweek.recap || [];
      parts.push(`
  <div class="weekly-section">
    ${weeklySectionHeader('下週看什麼', 'next week')}${s.nextweek.intro ? `
    <div class="weekly-nextweek__intro">${esc(s.nextweek.intro)}</div>` : ''}`);

      // 補寫期不開預告（check_weekly_ledger BACKFILL_HEADING_RE），沒有預告就不印標頭與空容器
      const forecasts = s.nextweek.forecasts || [];
      if (forecasts.length) {
        parts.push(`
    <div class="weekly-bets__head">
      <span class="weekly-bets__dir">→ 下週盯這些</span>
      <span class="weekly-bets__title">本期新立的預告 · 待回收 · ${esc(nextId)}</span>
    </div>
    <div class="weekly-bets">`);
        // 「待回收 · Wnn」只在上面標頭印一次；每張卡不再重複，類型標籤也不上螢幕
        forecasts.forEach(fc => {
          parts.push(`
      <div class="weekly-bet">
        <div class="weekly-bet__forecast">${weeklyInlineText(fc.forecast)}</div>
      </div>`);
        });
        parts.push(`
    </div>`);
      }

      // 本節目的是「提醒下週有哪些消息值得關注」（2026-08-30 使用者裁定），故新預告在上、
      // 回收在下——回收段是服務前瞻的篩選器（哪些舊線死了可以放下），不是帳本本身。
      // 兩者仍需一眼分得開：缺少方向標示會讓讀者無從判斷哪張是回頭看（2026-W31 回報的問題）。
      if (recap.length) {
        parts.push(`
    <div class="weekly-ledger">
      <div class="weekly-ledger__head">
        <span class="weekly-ledger__dir">↩ 上週的線</span>
        <span class="weekly-ledger__title">上一期（${esc(prevId)}）預告的下場</span>
      </div>${s.nextweek.recapIntro ? `
      <div class="weekly-ledger__intro">${weeklyInlineText(s.nextweek.recapIntro)}</div>` : ''}`);
        // 只展開有結果的線；還沒結果的收成一行（2026-12-22：W51 四列全是「續盯」，讀者整張表跳過）。
        // 完整的帳仍在 markdown，由 check_weekly_ledger 逐條核對。
        const isOpen = rc => /續盯/.test(rc.result || '') && !/[✅❌]/.test(rc.result || '');
        const shortName = t => { const m = /\*\*(.+?)\*\*/.exec(t || ''); return (m ? m[1] : (t || '')).split(/[：:]/)[0].replace(/`/g, ''); };
        recap.filter(rc => !isOpen(rc)).forEach(rc => {
          parts.push(`
      <div class="weekly-ledger__row">
        <div class="weekly-ledger__forecast">${weeklyInlineText(rc.forecast)}</div>
        <div class="weekly-ledger__result">${weeklyInlineText(rc.result)}</div>
      </div>`);
        });
        const stillOpen = recap.filter(isOpen);
        if (stillOpen.length) {
          parts.push(`
      <div class="weekly-ledger__open">還沒結果、繼續盯的 ${stillOpen.length} 條：${stillOpen.map(rc => weeklyInlineText(shortName(rc.forecast))).join('、')}</div>`);
        }
        parts.push(`
    </div>`);
      }

      parts.push(`
  </div>`);
    }

    if (s.numbers) {
      parts.push(`
  <div class="weekly-section weekly-colophon">
    ${weeklySectionHeader('本週數字', 'numbers')}
    <div class="weekly-stats">`);
      (s.numbers.stats || []).forEach(st => {
        const { text, truncated } = weeklyTruncateStat(st.desc);
        parts.push(`
      <div class="weekly-stat"${truncated ? ` title="${esc(st.desc)}"` : ''}>
        <div class="weekly-stat__value">${esc(st.value)}</div>
        <div class="weekly-stat__desc">${weeklyInlineText(text)}</div>
      </div>`);
      });
      parts.push(`
    </div>
  </div>`);
    }

    (w.extraSections || []).forEach(ex => {
      parts.push(`
  <div class="weekly-section weekly-section--extra">
    ${weeklySectionHeader(ex.title, '')}
    <div class="weekly-extra">${mdToHtml(ex.body)}</div>
  </div>`);
    });

    if (w.footer) {
      parts.push(`
  <div class="weekly-footer">${esc(w.footer)}</div>`);
    }

    parts.push(`
</div>`);
    return parts.join('');
  }

  async function renderWeekly() {
    const container = $('#weekly-content');
    if (!container) return;
    const shellHead = document.getElementById('weekly-shell-head');
    const index = (window.WIKI_DATA || {}).weeklyIndex || [];
    const subEl = $('#weekly-sub');
    if (!index.length) {
      // 空狀態：沒有期刊 masthead 可顯示，殼層大標留著才不會整頁空白
      if (shellHead) shellHead.style.display = '';
      if (subEl) subEl.textContent = '';
      container.innerHTML = `<div class="weekly-empty">尚無週報 — 週報機制已建置，第一份將於本週產出後顯示於此。</div>`;
      return;
    }
    // 最新一期已自帶期刊 masthead（「本週深挖」），與殼層大標重複——整組隱藏（P1-1）
    if (shellHead) shellHead.style.display = 'none';
    if (subEl) subEl.textContent = '';
    const [latest, ...older] = index;
    container.innerHTML = `
<div class="weekly-latest" id="weekly-latest-slot"></div>
${older.length ? `<div class="weekly-list-count">共 ${index.length} 份週報 · 最新一份預設展開</div><div class="weekly-list-h">歷週</div><div class="weekly-list">${older.map(w => `
  <a href="${esc(routeHash({ view: 'weekly-issue', id: w.id }))}" class="weekly-row">
    <div class="weekly-row__id">${esc(w.id)}</div>
    <div class="weekly-row__preview">${esc(w.preview || '')}</div>
  </a>`).join('')}</div>` : ''}`;

    const slot = $('#weekly-latest-slot');
    if (!slot) return;
    slot.innerHTML = `<div style="padding:40px;text-align:center;color:var(--ink-3);font-family:var(--font-body);font-size:var(--fs-small)">載入中…</div>`;
    try {
      const w = await fetchWeekly(latest.id);
      slot.innerHTML = renderWeeklyJournal(w);
      makeTablesSortable(slot);
    } catch (e) {
      slot.innerHTML = `<div style="padding:40px;text-align:center;color:var(--ink-3);font-family:var(--font-body);font-size:var(--fs-small)">載入失敗：${esc(latest.id)}.json</div>`;
      console.error(e);
    }
  }

  // 詳頁的公開入口：全部只推一筆路由，實際渲染由 route() 呼叫 render*Page
  window.openWeeklyPage = function (id) { go(routeHash({ view: 'weekly-issue', id })); };
  window.openDigestPage = function (date) { go(routeHash({ view: 'daily', id: date })); };
  window.openWikiPage = function (id, type, anchor) { go(routeHash({ view: 'page', id, anchor: anchor || '' })); };

  // 詳頁換內容前的共同準備：顯示詳頁、清掉上一頁留下的目錄版面
  function beginDetail(key, crumbText, mono) {
    showView('detail');
    if (currentDetail === key) return false;  // 同一頁（換錨點、從別頁返回）：不重畫
    currentDetail = '';
    const crumb = $('#detail-breadcrumb');
    if (crumb) {
      crumb.textContent = crumbText;
      crumb.style.cssText = mono ? 'font-family:var(--font-mono);font-size:var(--fs-meta);color:var(--tan-7)' : '';
    }
    tocReset();
    setDetailLoading('載入中…');
    return true;
  }

  async function renderWeeklyPage(id, seq) {
    if (!beginDetail('weekly:' + id, id, true)) return;
    let w;
    try {
      w = await fetchWeekly(id);
    } catch (e) {
      if (seq === routeSeq) setDetailLoading(`載入失敗：${esc(id)}.json`);
      console.error(e);
      return;
    }
    if (seq !== routeSeq) return;
    $('#detail-content').innerHTML = renderWeeklyJournal(w);
    makeTablesSortable($('#detail-content'));
    currentDetail = 'weekly:' + id;
  }

  // ── Open wiki entity/topic as full page ──────────────────────────────────────
  async function renderWikiPage(id, type, seq) {
    if (!beginDetail('page:' + id, id, false)) return;
    const crumb = $('#detail-breadcrumb');

    let item;
    // feature-radar is embedded in data.js — no fetch needed
    const inlineRadar = (window.WIKI_DATA || {}).radar;
    if (id === 'feature-radar' && inlineRadar?.markdown) {
      item = inlineRadar;
    } else {
      try {
        item = await fetchWiki(id);
      } catch(e) {
        if (seq === routeSeq) setDetailLoading(`載入失敗：${esc(id)}.json`);
        console.error(e);
        return;
      }
    }
    if (seq !== routeSeq) return;

    // strip H1 + front-matter metadata, render markdown + wikilinks
    const bodyHtml = renderMarkdownBody(item.markdown || '');

    // 人物頁：build 端只給人物頁 anthropicRel 這個 key（值可為 null）；子頁（有 parent）不算
    const isPerson = isPersonPage(item);
    const metaRows = [];
    // dup＝頁頂 pill 已經印過同一個值；手機把 meta 壓成一行時不再印第二次（design.css .detail__meta-row--dup）
    if (item.entityType && !isPerson) metaRows.push({ label: '類型',     val: item.entityType, dup: true });
    if (item.status && !isPerson)     metaRows.push({ label: '狀態',     val: item.modelRole || statusLabelFull(item.status), dup: true });
    if (item.firstSeen)  metaRows.push({ label: '首次出現', val: item.firstSeen });
    if (item.startDate)  metaRows.push({ label: '開始日期', val: item.startDate });
    if (item.lastUpdated)metaRows.push({ label: '最後更新', val: item.lastUpdated });
    if (item.updateFreq) metaRows.push({ label: '更新頻率', val: item.updateFreq });

    const metaHtml = metaRows.map(r =>
      `<div class="detail__meta-row${r.dup ? ' detail__meta-row--dup' : ''}"><span class="detail__meta-label">${esc(r.label)}</span><span>${esc(r.val)}</span></div>`
    ).join('');

    const _pt = item.pageType || type;
    const typeLabel = _pt === 'entity' ? '實體' : _pt === 'radar' ? '熱度雷達' : _pt === 'overview' ? '總覽' : '議題';

    let trackerHtml = '';
    // ── 投資訊號母頁：事件時間軸放最上面（讀者要先看到「接下來盯什麼」）────
    const hasMarketBoard = id === 'market-signals' && Array.isArray(item.marketEvents) && item.marketEvents.length > 0;
    // 順序：先給最新幾則判讀全文（讀者來這頁是要讀判讀、學一課），再給事件時間軸
    if (id === 'market-signals' && Array.isArray(item.marketRoadmap) && item.marketRoadmap.length) {
      trackerHtml = renderMarketRoadmap(item.marketRoadmap);
    }
    if (id === 'market-signals' && Array.isArray(item.marketLatest) && item.marketLatest.length) {
      trackerHtml += renderMarketLatest(item.marketLatest);
    }
    if (hasMarketBoard) trackerHtml += renderMarketBoard(item.marketEvents);
    // ── 功能雷達：頁頂先給「最新功能怎麼用」，全覽表改成可篩選清單 ──────────
    const hasRadarBoard = id === 'feature-radar' && Array.isArray(item.radarFeatures) && item.radarFeatures.length > 0;
    if (hasRadarBoard) trackerHtml = renderRadarBoard(item.radarFeatures);

    // ── 子故事階層：麵包屑（往上）＋子頁連結（往下）——子頁不在列表，只從這裡到 ──
    const kbAll = buildKbList();
    const byId = Object.fromEntries(kbAll.map(i => [i.id, i]));
    const crumbs = [];
    let cur = item.parent ? byId[item.parent.split('/').pop()] : null;
    while (cur && crumbs.length < 8) { crumbs.unshift(cur); cur = cur.parent ? byId[cur.parent.split('/').pop()] : null; }
    if (crumb && crumbs.length) crumb.textContent = crumbs.map(c => c.name || c.id).join(' › ') + ' › ' + (item.name || id);
    const kids = kbAll.filter(i => i.parent && i.parent.split('/').pop() === id);
    const crumbHtml = crumbs.length
      ? `<div class="detail__crumbs">${crumbs.map(c => `<button class="wikilink" onclick="openWikiPage('${esc(c.id)}','${c._kbBaseType}')">${esc(c.name || c.id)}</button>`).join(' › ')} › <span>${esc(item.name || id)}</span></div>`
      : '';
    // 子頁分三種（pageRole 由 build_web.py parse_wiki 算，判準同 gen_wiki_frontmatter.py 的 page_role）：
    //   archive  — 封存頁 → 正文之後「更早的紀錄」
    //   redirect — 已併回母頁的殼 → 不顯示，內容已在本頁
    //   其餘     — 真子題 → 正文之前一行精簡連結，不擠掉頁頂 callout
    const archiveKids = kids.filter(k => k.pageRole === 'archive');
    const subKids = kids.filter(k => k.pageRole !== 'archive' && k.pageRole !== 'redirect');
    const kidLink = k => `<button class="detail__kid-link" onclick="openWikiPage('${esc(k.id)}','${k._kbBaseType}')">${esc(k.name || k.id)}</button>`;
    // 母頁的子題：每個子題一列＝頁名＋它自己的最新一句＋更新日（取代原本一行頁名連結）
    const latestDay = latestDigestDate();
    const subHtml = subKids.length
      ? `<section class="wkids${id === 'market-signals' ? ' wkids--tight' : ''}" aria-label="本頁的子題"><div class="wkids__h">本頁的子題<small>${subKids.length} 頁</small></div>${subKids.map(k => {
          const info = pageInfo(k.id);
          return wrowHtml(k.id, info.name, info.gist, info.date, '', false, !!latestDay && info.newsDate === latestDay);
        }).join('')}</section>`
      : '';
    const olderList = archiveKids.length
      ? `<p class="detail__older-note">從本頁搬出的原始條目，一字未刪，只是不放在主頁上。</p>
<ul class="detail__older-list">${archiveKids.map(k =>
          `<li>${kidLink(k)}${k.lastNewsUpdate ? `<span class="detail__older-date">條目記到 ${esc(k.lastNewsUpdate)}</span>` : ''}</li>`).join('')}</ul>`
      : '';
    // 人物頁維持原排列（更早的紀錄在關聯區之前）；其他頁「往回看」接在「往哪去」之後
    const olderHtml = olderList
      ? `<section class="detail__older"><div class="wiki__section-h">${isPerson ? '更早的紀錄' : '往回看 · 更早的紀錄'}</div>${olderList}</section>`
      : '';

    $('#detail-content').innerHTML = `
<div class="detail__type-row">
  ${statusPillHtml(item, true)}
  <span class="pill pill--gray">${esc(isPerson ? '人物' : (item.entityType || typeLabel))}</span>
  ${item.updateFreq ? `<span class="pill pill--weekly">🗓️ ${/每日/.test(item.updateFreq) ? '每日' : '週更'}</span>` : ''}
  ${matrixRoleChipHtml(item)}
</div>
${crumbHtml}
${familyBarHtml(id)}${modelBarHtml(item)}
<h1 class="detail__h1">${esc(item.name)}</h1>
${isPerson ? personHeadHtml(item) : (metaRows.length ? `<div class="detail__meta">${metaHtml}</div>` : '')}
${trackerHtml}
${subHtml}
<div class="detail__body">${bodyHtml}</div>
${isPerson ? `${olderHtml}
<div class="detail__minimap" id="detail-onward"></div>` : ''}
<div class="detail__minimap" id="detail-minimap"></div>
${isPerson ? '' : olderHtml}`;
    if (isPerson) {
      renderOnward(id, $('#detail-onward'), { beforeRel: true });
      renderPersonRel(id, $('#detail-minimap'));
    } else renderOnward(id, $('#detail-minimap'));
    makeTablesSortable($('#detail-content'));
    // 投資家族：免責先搬到標題下，正文第一個 callout 才會是當天的判讀
    if (isMarketPage(id)) placeMarketDisclaimer($('#detail-content'));
    leadCalloutFirst($('#detail-content .detail__body'));
    enhanceCallout($('#detail-content'));
    if (id === 'enterprise-tool-tracker' && item.enterpriseTracker) enhanceEnterprisePage($('#detail-content'), item.enterpriseTracker);
    if (item.vulnCheck) enhanceVulnCheck($('#detail-content'), item.vulnCheck);
    tagLeadItems(id, $('#detail-content .detail__body'));
    const bodyEl = $('#detail-content .detail__body');
    // 標題自己有段號（「3. 規劃改動」）就不加手機版的流水號
    bodyEl.querySelectorAll(':scope > h2').forEach(h => h.classList.toggle('h2--num', /^\d+\.\s/.test(h.textContent.trim())));
    const entries = enhanceEntries(bodyEl);
    if (ENTRY_HEAD_PAGES.has(id)) splitEntryHeads([...bodyEl.querySelectorAll('h4')]);
    else splitEntryHeads(entries);
    monthEntryLists(id, bodyEl);
    if (isMarketPage(id)) enhanceJudgements(bodyEl);
    if (item.marketSettled) enhanceLedger(bodyEl, item.marketSettled);
    if (id === 'claude-code-known-issues') enhanceIssuePage(bodyEl);
    if (id === 'pricing-incidents') enhanceBillingPage(id, bodyEl);
    if (id === 'claude-code-releases') enhanceReleasesPage(bodyEl, item.ccChannels);
    if (id === 'official-community-gap') enhanceGapPage(id, bodyEl);
    if (isPerson) enhancePersonAffects(bodyEl, item.affects);
    if (id === 'community-tech-tools') injectToolsInsights($('#detail-content'));
    if (id === 'market-signals') enhanceMarketPage($('#detail-content'), hasMarketBoard ? item.marketEvents : []);
    if (hasRadarBoard) enhanceRadarPage($('#detail-content'), item.radarFeatures, item.radarPicks);
    if (id === 'claude-code-experimental') foldNameOnlyFlags($('#detail-content'));
    familyBarScroll();
    routeInPageLinks(id, $('#detail-content .detail__body'));
    buildToc(id);
    markScrollTables();   // 上面幾個專屬渲染會新增或搬動表格，全部排定後再量一次
    currentDetail = 'page:' + id;
    // 錨點落點與捲動還原由 route() 在渲染完成後統一處理
  }

  // ── Open archive digest as full page ─────────────────────────────────────────
  async function renderDigestPage(date, seq) {
    if (!beginDetail('daily:' + date, date, true)) return;
    let d;
    try {
      d = await fetchDigest(date);
    } catch(e) {
      if (seq === routeSeq) setDetailLoading(`載入失敗：${esc(date)}.json`);
      console.error(e);
      return;
    }
    if (seq !== routeSeq) return;

    const wrapper = document.createElement('div');
    wrapper.className = 'feed';
    wrapper.style.cssText = 'max-width:100%;padding:0';
    renderDigest(d, wrapper);
    $('#detail-content').innerHTML = '';
    $('#detail-content').appendChild(wrapper);
    makeTablesSortable($('#detail-content'));
    currentDetail = 'daily:' + date;
  }

  // ── Close detail — 走瀏覽歷史；沒有站內歷史（直接開網址進來）才退回預設分頁 ──
  window.closeDetail = function () {
    if (curEntry && curEntry.depth > 0) history.back();
    else go('#/' + defaultBackView(curRoute));
  };

  // ── wiki 頁的共用資料：頁名、最新一句、更新日、領域、家族 ─────────────────────
  let _kbIdx = null, _kbIdxSrc = null;
  function kbIndex() {
    const src = window.WIKI_DATA || null;
    if (_kbIdxSrc !== src || !_kbIdx) {
      const list = buildKbList();
      const byId = {}, kids = {};
      list.forEach(i => { byId[i.id] = i; });
      list.forEach(i => {
        if (!i.parent) return;
        const pid = i.parent.split('/').pop();
        (kids[pid] = kids[pid] || []).push(i);
      });
      _kbIdx = { list, byId, kids };
      _kbIdxSrc = src;
    }
    return _kbIdx;
  }
  // 真子題（排除封存頁與已併回母頁的殼；判準同詳頁 subKids）
  function childKidsOf(id) {
    return (kbIndex().kids[id] || []).filter(k => k.pageRole !== 'archive' && k.pageRole !== 'redirect');
  }

  // 去掉 wikilink 與 markdown 記號，留一句可讀的純文字
  function plainMd(s) {
    return String(s || '')
      .replace(/\[\[([^\]]+)\]\]/g, (_, raw) => {
        const w = parseWikilink(raw);
        if (w.alias) return w.alias;
        if (!w.page) return w.anchor;
        if (w.page.startsWith('news/')) return w.page.slice(5);
        const id = wikilinkTargetId(w.page);
        return wikiPageName(id) || id;
      })
      .replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1')
      .replace(/%%[\s\S]*?%%/g, '')
      .replace(/\*\*|__|[*`]/g, '')
      .replace(/^\s*(?:>|#+|[-+]\s)\s*/gm, '')
      .replace(/\s+/g, ' ')
      .trim();
  }

  // 印在別處的「這頁最新一句」與那一句自己的日期（{text, date}）。
  // headlineDate＝那一句所在 callout 的日期（build_web.py）；它常比「最後新聞更新」新或舊，不能互相代替。
  // 人物頁印身分＋最近一件事；沒有可用的那件事就只印身分、不配日期。
  function pageSays(kb) {
    if (isPersonPage(kb) && kb.identity) {
      const p = kb.personLatest;
      return p ? { text: `${kb.identity}｜${plainMd(p.text)}`, date: p.date } : { text: kb.identity, date: '' };
    }
    return {
      text: plainMd(kb.latestHeadline || kb.summary),
      date: kb.headlineDate || kb.snapshotDate || kb.lastNewsUpdate || kb.lastUpdated || '',
    };
  }

  let _graphData = null;  // loadGraph() 成功後留一份，給預覽查非 kb 頁（overview 等）的名字
  function pageInfo(id) {
    const kb = kbIndex().byId[id];
    const radar = (window.WIKI_DATA || {}).radar;
    if (kb) {
      const say = pageSays(kb);
      return {
        id, name: kb.name || id, gist: say.text, date: say.date, newsDate: kb.lastNewsUpdate || '',
        domain: kb.domain || '', role: kb.pageRole || '', known: true,
      };
    }
    if (id === 'feature-radar' && radar) {
      return { id, name: radar.name || '功能熱度雷達', gist: plainMd(radar.summary), date: radar.lastUpdated || '', domain: '', role: '', known: true };
    }
    const g = _graphData && _graphData.nodes.find(n => n.id === id);
    return { id, name: (g && g.name) || wikiPageName(id) || id, gist: '', date: (g && g.lastNewsUpdate) || '', domain: (g && g.domain) || '', role: '', known: !!g };
  }

  // 頁頂家族切換列：子題頁＝母頁家族；有子題的母頁＝自己的家族；其餘沒有
  function familyOf(id) {
    const item = kbIndex().byId[id];
    if (!item) return null;
    let root = null;
    if (item.parent && item.pageRole !== 'archive' && item.pageRole !== 'redirect') {
      root = item.parent.split('/').pop();
    } else if (childKidsOf(id).length) {
      root = id;
    }
    if (!root || !kbIndex().byId[root]) return null;
    const kids = childKidsOf(root);
    if (!kids.length) return null;
    return { root, members: [root].concat(kids.map(k => k.id)) };
  }

  // 分頁標籤：子題名去掉母頁名前綴，取「：」前的短名；兄弟頁「：」前都一樣（如「社群做法：…」）時改取後半
  function familyTabLabels(fam) {
    const byId = kbIndex().byId;
    const rootName = (byId[fam.root].name || fam.root);
    const cut = s => (s.length > 18 ? s.slice(0, 17) + '…' : s);
    const heads = {}, tails = {};
    fam.members.forEach(m => {
      let n = byId[m].name || m;
      if (m !== fam.root && n.startsWith(rootName) && n.length > rootName.length) n = n.slice(rootName.length).replace(/^[\s：:·—-]+/, '');
      const i = n.search(/[：:]/);
      heads[m] = i > 0 ? n.slice(0, i).trim() : n;
      tails[m] = i > 0 ? n.slice(i + 1).trim() : '';
    });
    const kidHeads = fam.members.slice(1).map(m => heads[m]);
    const shared = kidHeads.length > 1 && kidHeads.every(h => h === kidHeads[0]);
    const out = {};
    fam.members.forEach(m => { out[m] = cut(m !== fam.root && shared && tails[m] ? tails[m] : heads[m]); });
    return out;
  }

  function familyBarHtml(id) {
    const fam = familyOf(id);
    if (!fam) return '';
    const byId = kbIndex().byId, latest = latestDigestDate(), labels = familyTabLabels(fam);
    const tabs = fam.members.map(m => {
      const it = byId[m], on = m === id;
      const dot = latest && it.lastNewsUpdate === latest
        ? `<span class="wfam__dot" role="img" aria-label="最新一期日報有更新" title="最新一期日報（${esc(latest)}）有更新"></span>` : '';
      return `<a class="wfam__tab${on ? ' is-on' : ''}" href="${esc(routeHash({ view: 'page', id: m }))}"${on ? ' aria-current="page"' : ''} title="${esc(it.name || m)}">${esc(labels[m])}${m === fam.root ? '<small>母頁</small>' : ''}${dot}</a>`;
    }).join('');
    return `<nav class="wfam" aria-label="${esc(byId[fam.root].name || fam.root)}：家族頁">${tabs}</nav>`;
  }
  // 窄螢幕橫捲時把目前分頁捲進可視範圍（只捲分頁列本身，不動視窗）
  function familyBarScroll() {
    document.querySelectorAll('#detail-content .wfam').forEach(bar => {
      const on = bar.querySelector('.is-on');
      if (!on || bar.scrollWidth <= bar.clientWidth) return;
      bar.scrollLeft = Math.max(0, on.offsetLeft - bar.offsetLeft - 16);
    });
  }

  // 「本頁的子題」「往哪去」共用的一列
  // ── 投資訊號母頁：事件時間軸＋倒數＋標的卡 ─────────────────────────────────
  // 資料：build_web.py parse_market_events() 從母頁「接下來要盯的事件」表讀出的 marketEvents。
  // 沒有資料時整組不畫，正文的表格照常顯示（enhanceMarketPage 只在有時間軸時才藏表）。
  const MARKET_DIR_ICON = {
    '正面': '<path d="M3 11l4-4 3 3 4-5"/><path d="M11 5h3v3"/>',
    '負面': '<path d="M3 5l4 4 3-3 4 5"/><path d="M11 11h3V8"/>',
    '兩面': '<path d="M3 6h10M10 3l3 3-3 3"/><path d="M13 11H3M6 8l-3 3 3 3"/>',
    '未定': '<path d="M2 9c1.5-3 3-3 4.5 0s3 3 4.5 0 2-2 3-1"/>',
  };
  function marketDirIcon(dir) {
    return `<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${MARKET_DIR_ICON[dir] || MARKET_DIR_ICON['未定']}</svg>`;
  }

  // 距今多久：exact 算天數；approx 只到月份，算月數；tbd 沒有日期
  function marketCountdown(ev, now) {
    const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    if (ev.precision === 'exact') {
      const [y, m, d] = ev.date.split('-').map(Number);
      const days = Math.round((new Date(y, m - 1, d) - today) / 86400000);
      if (days > 0) return { num: String(days), unit: '天後', past: false, sort: days };
      if (days === 0) return { num: '今', unit: '天', past: false, sort: 0 };
      return { num: String(-days), unit: '天前', past: true, sort: days };
    }
    if (ev.precision === 'approx') {
      const [y, m] = ev.date.split('-').map(Number);
      const months = (y - today.getFullYear()) * 12 + (m - 1 - today.getMonth());
      // 「約 02 至 03」這種區間，以結束月判斷過了沒
      const endM = ev.dateTo ? Number(ev.dateTo.split('-')[1]) : m;
      const endMonths = (y - today.getFullYear()) * 12 + (endM - 1 - today.getMonth());
      if (endMonths < 0) return { num: String(-endMonths), unit: '個月前', past: true, sort: endMonths * 30 };
      if (months <= 0) return { num: '本', unit: '月', past: false, sort: 1 };
      return { num: '約 ' + months, unit: '個月後', past: false, sort: months * 30 };
    }
    return { num: '未定', unit: '', past: false, sort: Infinity };
  }

  function marketEventHero(ev, cd, idx) {
    // 「為什麼重要。看 X」→ 拆成兩行；拆不出來就整段當一行
    const cut = ev.why.lastIndexOf('。看');
    const why = cut > 0 ? ev.why.slice(0, cut + 1) : ev.why;
    const watch = cut > 0 ? ev.why.slice(cut + 1).replace(/^看\s*/, '') : '';
    const who = (ev.who || []).map(w => (ev.tickers || []).includes(w)
      ? `<button type="button" class="mboard__who" data-mticker="${esc(w)}" title="跳到 ${esc(w)} 的標的卡">${esc(w)}</button>`
      : `<span class="mboard__who mboard__who--plain">${esc(w)}</span>`).join('');
    return `<div class="mboard__count${cd.past ? ' mboard__count--past' : ''}${ev.precision === 'tbd' ? ' mboard__count--tbd' : ''}">
  <span class="mboard__num">${esc(cd.num)}</span><span class="mboard__unit">${esc(cd.unit)}</span>
</div>
<div class="mboard__detail">
  <div class="mboard__when"><span class="mboard__date">${esc(ev.when)}</span>${ev.source ? `<span class="mboard__src">${esc(ev.source)}</span>` : (ev.precision === 'tbd' ? '<span class="mboard__src">日期還沒公布</span>' : '')}</div>
  <h3 class="mboard__title">${esc(ev.title)}</h3>
  <dl class="mboard__dl">
    <dt>為什麼重要</dt><dd>${esc(why)}</dd>
    ${watch ? `<dt>到時候看</dt><dd>${esc(watch)}</dd>` : ''}
    ${who ? `<dt>誰有感</dt><dd class="mboard__whos">${who}</dd>` : ''}
  </dl>
</div>`;
  }

  // 上市路線圖：一間公司從準備上市到上市之後依序走過的步驟。
  // 已完成的步驟收成一行（點了才展開），「下一步」與還沒到的攤開——讀者照著由上往下讀。
  function renderMarketRoadmap(steps) {
    const label = { done: '已完成', next: '現在在這', todo: '還沒到' };
    const done = steps.filter(s => s.status === 'done').length;
    const cur = steps.find(s => s.status === 'next');
    const items = steps.map(s => {
      const body = `<div class="mroad__body"><p class="mroad__what">${esc(s.what)}</p><p class="mroad__case"><span class="mroad__k">Anthropic</span>${esc(s.case)}</p></div>`;
      const head = `<span class="mroad__n" aria-hidden="true">${s.status === 'done' ? '<svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8.5l3.2 3.2L13 5"/></svg>' : s.n}</span>
<span class="mroad__name">${s.status === 'done' ? `<span class="mroad__num">${s.n}</span>` : ''}${esc(s.name)}</span>
<span class="mroad__st">${label[s.status]}</span>`;
      return s.status === 'done'
        ? `<li class="mroad__step mroad__step--done"><details><summary class="mroad__head">${head}<span class="mroad__brief">${esc(s.case)}</span></summary>${body}</details></li>`
        : `<li class="mroad__step mroad__step--${s.status}"><div class="mroad__head">${head}</div>${body}</li>`;
    }).join('');
    return `<section class="mroad" id="mroad" aria-label="上市路線圖">
<div class="wkids__h">上市路線圖<small>一間公司從準備上市到上市之後的 ${steps.length} 步，Anthropic 走完 ${done} 步${cur ? `，現在在第 ${cur.n} 步` : ''}</small></div>
<ol class="mroad__list">${items}</ol>
</section>`;
  }

  // 最新判讀：第一則全文攤開，其餘收成標題，點了才展開（方向不先講，排在六問之後）
  function renderMarketLatest(list) {
    const items = list.map((e, i) => {
      return `<details class="mlatest__item"${i === 0 ? ' open' : ''}>
<summary class="mlatest__sum">
  <span class="mlatest__date">${esc(e.date.slice(5))}</span>
  <span class="mlatest__title">${esc(e.title)}</span>
</summary>
<div class="mlatest__body">${renderMarkdownBody(e.markdown)}
<p class="mlatest__from">這則住在 <a class="wikilink" href="${esc(routeHash({ view: 'page', id: e.page }))}">${esc(e.pageName)}</a>，同一頁還有更早的判讀。</p></div>
</details>`;
    }).join('');
    return `<section class="mlatest" id="mlatest" aria-label="最新判讀">
<div class="wkids__h">最新判讀<small>最近 ${list.length} 則，有新課時最後附「一課」</small></div>
${items}
</section>`;
  }

  function renderMarketBoard(events) {
    const now = new Date();
    const cds = events.map(ev => marketCountdown(ev, now));
    // 預設選最近一件還沒發生、有日期的事；都沒有就選第一件
    let sel = -1;
    cds.forEach((cd, i) => { if (!cd.past && isFinite(cd.sort) && (sel < 0 || cd.sort < cds[sel].sort)) sel = i; });
    if (sel < 0) sel = 0;
    const nodes = events.map((ev, i) => {
      const cd = cds[i];
      const short = ev.precision === 'exact' ? ev.date.slice(5)
        : ev.precision === 'approx' ? ev.date.slice(2).replace('-', '/') + (ev.dateTo ? '–' + ev.dateTo.slice(5) : '')
        : '未定';
      return `<li class="mtl__item mtl__item--${ev.precision}${cd.past ? ' mtl__item--past' : ''}">
  <button type="button" class="mtl__btn${i === sel ? ' mtl__btn--on' : ''}" data-mev="${i}" aria-pressed="${i === sel}">
    <span class="mtl__date">${esc(short)}</span>
    <span class="mtl__dot" aria-hidden="true"></span>
    <span class="mtl__name">${esc(ev.title)}</span>
  </button>
</li>`;
    }).join('');
    return `<section class="mboard" id="mboard" aria-label="接下來要盯的事件">
<div class="wkids__h">接下來要盯的事件<small>${events.length} 件，點時間軸換一件看</small></div>
<div class="mboard__hero" id="mboard-hero" aria-live="polite">${marketEventHero(events[sel], cds[sel], sel)}</div>
<ol class="mtl" id="mboard-tl">${nodes}</ol>
<p class="mboard__legend"><span class="mtl__dot mtl__dot--exact"></span>日期已確定<span class="mtl__dot mtl__dot--approx"></span>大約時間<span class="mtl__dot mtl__dot--tbd"></span>還沒有日期</p>
</section>`;
  }

  // 渲染後接線：時間軸點選、正文事件表收起、「買得到的標的」三張表改成卡片（不給方向篩選：那是選股器的操作）
  function enhanceMarketPage(root, events) {
    if (!root) return;
    const body = root.querySelector('.detail__body');
    const board = root.querySelector('#mboard');
    const now = new Date();

    function selectEvent(i, scroll) {
      if (!board || !events[i]) return;
      board.querySelector('#mboard-hero').innerHTML = marketEventHero(events[i], marketCountdown(events[i], now), i);
      board.querySelectorAll('.mtl__btn').forEach(b => {
        const on = Number(b.dataset.mev) === i;
        b.classList.toggle('mtl__btn--on', on);
        b.setAttribute('aria-pressed', String(on));
      });
      if (scroll) board.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    function gotoCard(ticker) {
      const card = root.querySelector(`.mcard[data-ticker="${CSS.escape(ticker)}"]`) || root.querySelector('#mcard-ant');
      if (!card) return;
      card.scrollIntoView({ behavior: 'smooth', block: 'center' });
      card.classList.add('mcard--flash');
      setTimeout(() => card.classList.remove('mcard--flash'), 1800);
    }
    // 最新判讀：同一張六問卡（出處那行留在最後）
    root.querySelectorAll('.mlatest__body').forEach(b => {
      enhanceJudgement([...b.children].filter(el => !el.classList.contains('mlatest__from')));
    });
    if (board) {
      board.addEventListener('click', e => {
        const btn = e.target.closest('.mtl__btn');
        if (btn) { selectEvent(Number(btn.dataset.mev), false); return; }
        const who = e.target.closest('[data-mticker]');
        if (who) gotoCard(who.dataset.mticker);
      });
    }
    if (!body) return;

    const h2s = [...body.querySelectorAll('h2')];
    const sectionEls = h2 => {
      const out = [];
      for (let el = h2.nextElementSibling; el && el.tagName !== 'H2'; el = el.nextElementSibling) out.push(el);
      return out;
    };

    // 已被頁頂圖形取代的原始表：不再攤開渲染第二次（手機上狀態欄會被擠成直排），
    // 收進「展開原始表格」，比照功能雷達全覽表。原本只設 tbl.hidden，但
    // `.detail__body table { display: block }` 會蓋掉 hidden 屬性，表格其實一直看得到。
    // 表格可能被通用樣式包在橫捲容器裡，所以往下找一層、搬的時候連外層一起搬。
    const sectionTable = h2 => {
      for (const el of sectionEls(h2)) {
        if (el.tagName === 'TABLE') return el;
        if (el.tagName === 'DETAILS') continue;
        const inner = el.querySelector && el.querySelector('table');
        if (inner) return el;
      }
      return null;
    };
    const foldSourceTable = (holder, target, linkText, tail) => {
      if (!holder) return;
      const rows = holder.querySelectorAll('tbody tr').length;
      const back = document.createElement('p');
      back.className = 'mboard__back';
      back.innerHTML = `<button type="button" class="wikilink">${esc(linkText)}</button>${esc(tail)}`;
      back.querySelector('button').addEventListener('click', () => target.scrollIntoView({ behavior: 'smooth', block: 'start' }));
      const box = document.createElement('details');
      box.className = 'rboard__older msrc';
      box.innerHTML = `<summary>展開原始表格（${rows} 列）</summary>`;
      holder.before(back, box);
      box.appendChild(holder);
    };
    // 正文的路線圖表已由頁頂步驟圖取代
    const roadH2 = h2s.find(h => h.textContent.trim().startsWith('上市路線圖'));
    const road = root.querySelector('#mroad');
    if (road && roadH2) {
      foldSourceTable(sectionTable(roadH2), road, '十步的內容在頁頂的路線圖', '。');
    }
    // 正文的事件表已由頁頂時間軸取代：收起表格，留說明句與細節段
    const evH2 = h2s.find(h => h.textContent.trim().startsWith('接下來要盯的事件'));
    if (board && evH2) {
      foldSourceTable(sectionTable(evH2), board, '事件表在頁頂的時間軸', '，下面是各件事的細節。');
    }

    // 標的表 → 卡片
    const tkH2 = h2s.find(h => h.textContent.trim().startsWith('買得到的標的'));
    if (!tkH2) return;
    const els = sectionEls(tkH2);
    const byTicker = {};
    events.forEach((ev, i) => (ev.tickers || []).forEach(tk => (byTicker[tk] = byTicker[tk] || []).push(i)));
    const evLinks = tk => (byTicker[tk] || []).map(i =>
      `<button type="button" class="mcard__ev" data-mev="${i}">${esc(events[i].when.replace(/^約\s*/, '約 '))}　${esc(events[i].title)}</button>`).join('');
    const grids = [];
    els.filter(el => el.tagName === 'TABLE').forEach(tbl => {
      const rows = [...tbl.querySelectorAll('tbody tr')].filter(tr => tr.children.length === 4);
      if (!rows.length) return;
      const grid = document.createElement('div');
      grid.className = 'mcards';
      rows.forEach(tr => {
        const [c0, c1, c2, c3] = [...tr.children];
        const label = c0.textContent.trim();
        const m = label.match(/^(.*?)（[^：:）]*[：:]\s*([A-Z.]{1,6})）/);
        const name = m ? m[1].trim() : label;
        const ticker = m ? m[2] : '';
        const dm = c2.textContent.match(/(正面|負面|兩面|未定)/);
        const dir = dm ? dm[1] : '未定';
        // 方向格：「⚖️ 兩面，說明…」→ 記號與方向詞改由標籤呈現，留下說明
        const note = c2.innerHTML.replace(/^[^正負兩未]*(正面|負面|兩面|未定)[，,、；;：:\s]*/, '');
        const card = document.createElement('article');
        card.className = 'mcard';
        if (ticker) card.dataset.ticker = ticker;
        card.innerHTML = `<header class="mcard__head">
  <span class="mcard__ticker">${esc(ticker || name)}</span>
  ${ticker ? `<span class="mcard__name">${esc(name)}</span>` : ''}
</header>
<div class="mcard__body">
  <p class="mcard__row"><span class="mcard__k">關係</span><span class="mcard__v">${c1.innerHTML}</span></p>
  ${note.trim() ? `<p class="mcard__row"><span class="mcard__k">最近一則消息</span><span class="mcard__v">${note}${/\d{1,2}-\d{2}/.test(c2.textContent) ? '' : '（日期未載）'}</span></p>` : ''}
  <p class="mcard__row"><span class="mcard__k">方向</span><span class="mdir">${marketDirIcon(dir)}${dir}</span></p>
  <p class="mcard__row"><span class="mcard__k">接著看</span><span class="mcard__v">${c3.innerHTML}</span></p>
</div>
${ticker && byTicker[ticker] ? `<div class="mcard__evs"><span class="mcard__k">相關事件</span>${evLinks(ticker)}</div>` : ''}
<button type="button" class="mcard__more" aria-expanded="false">展開</button>`;
        grid.appendChild(card);
      });
      tbl.replaceWith(grid);
      grids.push(grid);
    });
    if (!grids.length) return;

    // ANT 本體區塊：給錨點，讓時間軸的「ANT」跳得到
    const antH3 = els.find(el => el.tagName === 'H3' && /ANT/.test(el.textContent));
    if (antH3) { antH3.id = antH3.id || 'mcard-ant'; if (antH3.id !== 'mcard-ant') antH3.insertAdjacentHTML('beforebegin', '<span id="mcard-ant"></span>'); }

    // 卡片：長文預設收三行，「展開」才全開；相關事件點了回頁頂時間軸
    grids.forEach(g => {
      g.addEventListener('click', e => {
        const ev = e.target.closest('.mcard__ev');
        if (ev) { selectEvent(Number(ev.dataset.mev), true); return; }
        const more = e.target.closest('.mcard__more');
        if (more) {
          const open = more.closest('.mcard').classList.toggle('mcard--open');
          more.textContent = open ? '收起' : '展開';
          more.setAttribute('aria-expanded', String(open));
        }
      });
    });
    // 內容本來就不到三行的卡片不需要「展開」
    requestAnimationFrame(() => {
      root.querySelectorAll('.mcard').forEach(c => {
        const clipped = [...c.querySelectorAll('.mcard__v')].some(v => v.scrollHeight > v.clientHeight + 2);
        if (!clipped) c.querySelector('.mcard__more').hidden = true;
      });
    });
  }

  // ── 功能雷達：最新功能怎麼用＋可篩選的全部功能 ─────────────────────────────
  // 資料：build_web.py parse_radar_features()（全覽表每列＋同月詳細條目配對）。
  const RADAR_VERDICT = {
    yes:   { label: '推薦',   cls: 'up',   icon: '<path d="M3 8.5l3.2 3.2L13 5"/>' },
    maybe: { label: '有條件', cls: 'mix',  icon: '<path d="M9 2L4 9h4l-1 5 5-7H8l1-5z"/>' },
    wait:  { label: '觀望',   cls: 'tbd',  icon: '<circle cx="8" cy="8" r="5.5"/><path d="M8 5v3.2l2 1.3"/>' },
    no:    { label: '不推薦', cls: 'down', icon: '<path d="M4 4l8 8M12 4l-8 8"/>' },
  };
  const RADAR_PRODUCT = { code: 'Claude Code', app: 'Claude 應用', api: 'API／SDK' };
  // 卡片上限 3：8 張卡在手機上佔五千多 px，把有期限的「⭐ 現在值得跟」「⏰ 倒數中」擠到很後面；
  // 其餘近期功能在下面的清單裡照樣找得到。
  const RADAR_NEW_DAYS = 14, RADAR_NEW_MAX = 3, RADAR_PAGE = 15;
  // 頁面順序（enhanceRadarPage 接線）：當日 callout → RADAR_LEAD 各節 → 功能卡片與清單 → 其餘正文 → RADAR_TAIL 各節。
  // markdown 的段落順序不動，只改畫面上的排列；節名用開頭比對，對不到就維持原位。
  const RADAR_LEAD = ['⭐ 現在值得跟', '⏰ 倒數中'];
  const RADAR_TAIL = ['評分說明'];

  function radarVerdictTag(v) {
    const d = RADAR_VERDICT[v] || RADAR_VERDICT.wait;
    return `<span class="mcard__dir mcard__dir--${d.cls}"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d.icon}</svg>${d.label}</span>`;
  }
  function radarHeat(n) {
    const k = Math.max(0, Math.min(5, n || 0));
    return `<span class="rheat" role="img" aria-label="熱度 ${k}／5" title="熱度 ${k}／5">${'<i class="on"></i>'.repeat(k)}${'<i></i>'.repeat(5 - k)}</span>`;
  }
  // 「快速上手」欄：第一個程式碼區塊是指令，其餘文字是補充
  function radarHow(f) {
    if (!f.how) return '';
    return `<div class="rfeat__how"><div class="rfeat__k">怎麼用</div>${renderMarkdownBody(f.how)}</div>`;
  }
  function radarDetail(f, withGist) {
    const row = (k, md) => md ? `<div class="rfeat__row"><div class="rfeat__k">${k}</div><div class="rfeat__v">${renderMarkdownBody(md)}</div></div>` : '';
    const body = [
      row('是什麼', f.what || (withGist ? f.gist : '')),
      radarHow(f),
      row('使用條件', f.req),
      row('適合誰', f.fit),
      row('要小心', f.warn),
    ].join('');
    const notes = f.notes ? `<details class="rfeat__notes"><summary>注意事項</summary><div class="rfeat__v">${renderMarkdownBody(f.notes)}</div></details>` : '';
    const more = f.anchor ? `<button type="button" class="rfeat__more" data-ranchor="${esc(f.anchor)}">看完整說明</button>` : '';
    if (!body && !notes) return `<p class="rfeat__none">這一項只有一行摘要，沒有詳細說明（較早的條目在封存頁）。</p>`;
    return body + notes + more;
  }
  function radarMeta(f) {
    return `<span class="rfeat__date">${esc(f.date)}</span><span class="rfeat__prod">${esc(RADAR_PRODUCT[f.product] || '')}</span>${f.status ? `<span class="rfeat__status">${esc(f.status)}</span>` : ''}`;
  }

  function renderRadarBoard(features) {
    const latest = features[0].date;
    const [y, m, d] = latest.split('-').map(Number);
    const cut = new Date(y, m - 1, d - RADAR_NEW_DAYS);
    const cutStr = `${cut.getFullYear()}-${String(cut.getMonth() + 1).padStart(2, '0')}-${String(cut.getDate()).padStart(2, '0')}`;
    // 最新功能：近兩週、有詳細說明的；同一天裡熱度高的排前面
    const fresh = features.map((f, i) => ({ f, i })).filter(x => x.f.date >= cutStr && x.f.anchor)
      .sort((a, b) => (a.f.date < b.f.date ? 1 : a.f.date > b.f.date ? -1 : b.f.heat - a.f.heat)).slice(0, RADAR_NEW_MAX);
    const cards = fresh.map(({ f, i }) => `<article class="rcard" data-ridx="${i}">
<div class="rfeat__meta">${radarMeta(f)}</div>
<header class="rcard__head"><h3 class="rcard__name">${inlineMd(f.name)}</h3>${radarVerdictTag(f.verdict)}${radarHeat(f.heat)}</header>
${radarDetail(f, true)}
</article>`).join('');
    const counts = {};
    features.forEach(f => { counts[f.verdict] = (counts[f.verdict] || 0) + 1; });
    const vchips = ['yes', 'maybe', 'wait', 'no'].filter(v => counts[v]).map(v =>
      `<button type="button" class="domain-chip" data-rv="${v}">${RADAR_VERDICT[v].label} ${counts[v]}</button>`).join('');
    const pchips = ['code', 'app', 'api'].map(p =>
      `<button type="button" class="rboard__pchip" data-rp="${p}" aria-pressed="false">${RADAR_PRODUCT[p]}</button>`).join('');
    // 篩選鈕在卡片區最前面；一旦篩選或搜尋，最新功能卡片讓位，結果清單直接接在篩選列下面
    return `<section class="rboard" id="rboard" aria-label="功能雷達">
<div class="wkids__h rboard__allh">全部功能<small>${features.length} 個，選一種或搜尋就直接列出</small></div>
<div class="domain-chips rboard__vchips" role="group" aria-label="依試用價值篩選">
  <button type="button" class="domain-chip domain-chip--active" data-rv="">全部 ${features.length}</button>${vchips}
</div>
<div class="rboard__tools">
  <div class="rboard__pchips" role="group" aria-label="依產品篩選">${pchips}</div>
  <input type="search" class="rboard__search" id="rboard-q" placeholder="找功能名稱或關鍵字" aria-label="搜尋功能">
</div>
<div class="rboard__fresh" id="rboard-fresh">
<div class="wkids__h">最新功能怎麼用<small>近 ${RADAR_NEW_DAYS} 天最新的 ${fresh.length} 個</small></div>
<div class="rcards">${cards || '<p class="rfeat__none">近兩週沒有新功能。</p>'}</div>
<div class="wkids__h rboard__listh">全部功能清單<small>點一列看怎麼用</small></div>
</div>
<ul class="rlist" id="rboard-list"></ul>
<div class="rboard__foot"><span id="rboard-count"></span><button type="button" class="rboard__morebtn" id="rboard-more">再看 ${RADAR_PAGE} 個</button></div>
</section>`;
  }

  // 單行文字的 markdown（行內碼、粗體）：功能名稱常帶 `/指令`
  function inlineMd(s) {
    return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  // 「現在值得跟的三件」標題下的兩行：有沒有重新比對、為什麼沒換、誰卡在觀望。
  // 資料由 build_web.py radar_pick_status 從全覽表照入選規則算；linkOf(anchor) 回詳細條目的網址，沒有就只印名字
  function radarPicksHtml(p, linkOf) {
    if (!p) return '';
    const md = d => esc((d || '').slice(5));
    const names = list => list.map(f => {
      const href = f.anchor ? linkOf(f.anchor) : '';
      return href ? `<a class="rpicks__name" href="${esc(href)}">${inlineMd(f.name)}</a>` : inlineMd(f.name);
    }).join('、');
    const verdict = (p.due || []).length ? `${names(p.due)} 已達標，還沒換上`
      : (p.runnerUp || []).length ? `${names(p.runnerUp)} 也達標，排在這三件之後`
      : '沒有新功能達標';
    return `<div class="rpicks">
<p>依 ${md(p.asOf)} 的評級重新比對，${verdict} · 上次更換 ${md(p.lastChanged)}</p>
${(p.waiting || []).length ? `<p>熱度夠，還在觀望：${names(p.waiting)}</p>` : ''}
</div>`;
  }

  function enhanceRadarPage(root, features, picks) {
    const board = root && root.querySelector('#rboard');
    if (!board) return;
    const body = root.querySelector('.detail__body');
    const list = board.querySelector('#rboard-list');
    const state = { v: '', p: '', q: '', shown: RADAR_PAGE, open: -1 };

    function matches(f) {
      if (state.v && f.verdict !== state.v) return false;
      if (state.p && f.product !== state.p) return false;
      if (state.q) {
        const hay = (f.name + ' ' + (f.gist || '') + ' ' + (f.what || '') + ' ' + (f.status || '')).toLowerCase();
        if (!state.q.split(/\s+/).every(w => hay.includes(w))) return false;
      }
      return true;
    }
    function draw() {
      const hits = features.map((f, i) => ({ f, i })).filter(x => matches(x.f));
      const page = hits.slice(0, state.shown);
      list.innerHTML = page.map(({ f, i }) => {
        const open = i === state.open;
        return `<li class="rrow${open ? ' rrow--open' : ''}">
<button type="button" class="rrow__btn" data-ridx="${i}" aria-expanded="${open}">
  <span class="rrow__date">${esc(f.date.slice(5))}</span>
  <span class="rrow__main"><span class="rrow__name">${inlineMd(f.name)}</span>${f.gist ? `<span class="rrow__gist">${inlineMd(f.gist)}</span>` : ''}</span>
  ${radarVerdictTag(f.verdict)}
</button>
${open ? `<div class="rrow__panel"><div class="rfeat__meta">${radarMeta(f)}${radarHeat(f.heat)}</div>${radarDetail(f, false)}</div>` : ''}
</li>`;
      }).join('') || '<li class="rfeat__none">沒有符合的功能，換個條件試試。</li>';
      board.querySelector('#rboard-count').textContent = hits.length ? `顯示 ${page.length}／${hits.length} 個` : '';
      board.querySelector('#rboard-more').hidden = hits.length <= state.shown;
      // 有篩選或搜尋時最新功能卡片讓位：結果緊接在篩選列下面，不必捲過卡片才看得到
      const fresh = board.querySelector('#rboard-fresh');
      if (fresh) fresh.hidden = !!(state.v || state.p || state.q);
    }
    function gotoEntry(anchor) {
      if (!body) return;
      const norm = s => s.replace(/\s+/g, '');
      const h = [...body.querySelectorAll('h3')].find(x => !x.closest('#rboard') && norm(x.textContent) === norm(anchor.replace(/`/g, '')));
      if (h) { h.style.scrollMarginTop = '110px'; h.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    }
    board.addEventListener('click', e => {
      const anchor = e.target.closest('[data-ranchor]');
      if (anchor) { gotoEntry(anchor.dataset.ranchor); return; }
      const vchip = e.target.closest('[data-rv]');
      if (vchip) {
        state.v = vchip.dataset.rv; state.shown = RADAR_PAGE; state.open = -1;
        board.querySelectorAll('[data-rv]').forEach(c => c.classList.toggle('domain-chip--active', c === vchip));
        draw(); return;
      }
      const pchip = e.target.closest('[data-rp]');
      if (pchip) {
        state.p = state.p === pchip.dataset.rp ? '' : pchip.dataset.rp; state.shown = RADAR_PAGE; state.open = -1;
        board.querySelectorAll('[data-rp]').forEach(c => c.setAttribute('aria-pressed', String(c.dataset.rp === state.p)));
        draw(); return;
      }
      const rowBtn = e.target.closest('.rrow__btn');
      if (rowBtn) { const i = Number(rowBtn.dataset.ridx); state.open = state.open === i ? -1 : i; draw(); return; }
      if (e.target.closest('#rboard-more')) { state.shown += RADAR_PAGE; draw(); }
    });
    board.querySelector('#rboard-q').addEventListener('input', e => {
      state.q = e.target.value.trim().toLowerCase(); state.shown = RADAR_PAGE; state.open = -1; draw();
    });
    draw();
    if (!body) return;

    const pickH2 = [...body.querySelectorAll('h2')].find(h => h.textContent.trim().startsWith(RADAR_LEAD[0]));
    if (pickH2) {
      const norm = t => t.replace(/[\s`]+/g, '');
      const h3s = [...body.querySelectorAll('h3')];
      pickH2.insertAdjacentHTML('afterend', radarPicksHtml(picks, a => {
        const h = h3s.find(x => norm(x.textContent) === norm(a));
        return h ? routeHash({ view: 'page', id: 'feature-radar', anchor: headingAnchor(h) }) : '';
      }));
    }

    // 頁首一疊「本日熱度更新」：留最新一則，其餘收進「更早的更新」
    const quotes = [];
    for (let el = body.firstElementChild; el && el.tagName !== 'H2'; el = el.nextElementSibling) {
      if (el.tagName === 'BLOCKQUOTE') quotes.push(el);
    }
    if (quotes.length > 1) {
      const box = document.createElement('details');
      box.className = 'rboard__older';
      box.innerHTML = `<summary>更早的更新（${quotes.length - 1} 則）</summary>`;
      quotes[0].after(box);
      quotes.slice(1).forEach(q => box.appendChild(q));
    }
    // 全覽表（上百列）已由上面的清單取代：預設收起，要看原表再展開
    const tblH2 = [...body.querySelectorAll('h2')].find(h => h.textContent.includes('功能全覽表'));
    if (tblH2) {
      let tbl = tblH2.nextElementSibling;
      while (tbl && tbl.tagName !== 'TABLE' && tbl.tagName !== 'H2') tbl = tbl.nextElementSibling;
      if (tbl && tbl.tagName === 'TABLE') {
        const box = document.createElement('details');
        box.className = 'rboard__older';
        box.innerHTML = `<summary>展開原始表格（${features.length} 列）</summary>`;
        const note = document.createElement('p');
        note.className = 'mboard__back';
        note.innerHTML = '這張表已改成<button type="button" class="textbtn">上面可篩選的功能清單</button>。';
        note.querySelector('button').addEventListener('click', () => board.querySelector('.rboard__allh').scrollIntoView({ behavior: 'smooth', block: 'start' }));
        tbl.before(note, box);
        box.appendChild(tbl);
      }
    }
    // 畫面順序：當日 callout → ⭐ → ⏰ → 功能卡片與清單 → 其餘正文 → 評分說明（頁尾）。
    // 有期限的東西先給讀者；卡片區原本插在正文之前，把這三段推到六千多 px 之後。
    // 只搬 DOM：標題 id 不變（錨點照舊），目錄在這之後才建，順序跟著畫面走。
    const topH2s = [...body.querySelectorAll(':scope > h2')];
    const sectionOf = name => {
      const h = topH2s.find(x => x.textContent.trim().startsWith(name));
      if (!h) return [];
      const out = [h];
      for (let el = h.nextElementSibling; el && el.tagName !== 'H2'; el = el.nextElementSibling) out.push(el);
      return out;
    };
    const slot = document.createElement('div');
    if (topH2s.length) topH2s[0].before(slot); else body.appendChild(slot);
    RADAR_LEAD.forEach(name => sectionOf(name).forEach(el => slot.before(el)));
    slot.replaceWith(board);
    RADAR_TAIL.forEach(name => sectionOf(name).forEach(el => body.appendChild(el)));
  }

  // ── 實驗功能頁：只有名字的旗標（階＝1）收進一個可展開的區塊 ─────────────────
  // 旗標追蹤表三百多列裡九成是「只在程式本體出現過名字」，手機上把有證據的二十幾列埋掉。
  // 只改畫面：markdown 與資料不動（scripts/build_flags_mentions.py 靠那張表對帳）。
  // 這收的是表格列，不是標題區段——「內容一律不收合」保護的錨點都指向標題，不受影響。
  // 找得到：<details> 內的文字瀏覽器頁內搜尋會自動展開（Chromium）；另給一個旗標名稱篩選框。
  const FLAG_TIER_COL = '階', FLAG_NAME_COL = '旗標', FLAG_FOLD_MIN = 10;
  function foldNameOnlyFlags(root) {
    const body = root && root.querySelector('.detail__body');
    if (!body) return;
    const table = [...body.querySelectorAll('table')].find(t => {
      const heads = [...t.querySelectorAll('thead th')].map(th => th.textContent.trim());
      return heads.includes(FLAG_NAME_COL) && heads.includes(FLAG_TIER_COL);
    });
    if (!table) return;
    const heads = [...table.querySelectorAll('thead th')];
    const tierCol = heads.findIndex(th => th.textContent.trim() === FLAG_TIER_COL);
    const bare = [...table.querySelectorAll('tbody tr')].filter(tr => /^1(\D|$)/.test((tr.cells[tierCol]?.textContent || '').trim()));
    if (bare.length < FLAG_FOLD_MIN) return;

    // 旗標名可在底線處換行：主表不讓一欄不可斷的代號把證據欄擠成直排，收合表不讓它蓋到「首見」欄
    table.classList.add('flagtable');
    const nameCol = heads.findIndex(th => th.textContent.trim() === FLAG_NAME_COL);
    table.querySelectorAll('tbody tr').forEach(tr => {
      tr.cells[nameCol]?.querySelectorAll('code').forEach(c => {
        if (!c.children.length) c.innerHTML = esc(c.textContent).replace(/_/g, '_<wbr>');
      });
    });

    const fold = document.createElement('table');
    fold.className = 'flagfold__table';
    const thead = table.querySelector('thead').cloneNode(true);
    const tbody = document.createElement('tbody');
    bare.forEach(tr => tbody.appendChild(tr));
    fold.append(thead, tbody);
    // 這些列的「階」與兩個證據欄都是空的：欄位留在 DOM，畫面上不佔寬度
    const isBlank = td => /^[—\-－\s]*$/.test(td.textContent);
    const fths = [...thead.querySelectorAll('th')];
    fths.forEach((th, col) => {
      if (col !== tierCol && !bare.every(tr => !tr.cells[col] || isBlank(tr.cells[col]))) return;
      th.classList.add('flagfold__skip');
      bare.forEach(tr => tr.cells[col] && tr.cells[col].classList.add('flagfold__skip'));
    });
    fths.forEach((th, col) => {
      th.classList.remove('sort-asc', 'sort-desc');
      th.addEventListener('click', () => sortTable(fold, col, th, fths));
    });

    const box = document.createElement('details');
    box.className = 'rboard__older flagfold';
    box.id = 'flagfold';
    box.innerHTML = `<summary>只有名字的旗標（${bare.length}）</summary>
<p class="flagfold__note">這些旗標只在程式本體裡出現過名字，官方與社群都還沒有說法；有說法的 ${table.querySelectorAll('tbody tr').length} 個在上面的表。</p>
`;
    box.appendChild(fold);
    // 表格可能被通用樣式包在橫捲容器裡：接在最外層容器之後
    let holder = table;
    while (holder.parentElement && holder.parentElement !== body) holder = holder.parentElement;
    holder.after(box);
    flagSearch(body, holder, [
      { name: '有說法的', rows: [...table.querySelectorAll('tbody tr')], at: holder },
      { name: '只有名字的', rows: bare, at: box, open: box },
      ...flagOtherAreas(body, table, fold),
    ]);
  }
  // 旗標散在四處：追蹤表的兩段、「代號旗標」表、「已消失」清單。只搜其中一處，讀者會以為查無資料
  function flagOtherAreas(body, ...known) {
    const sec = name => {
      const h = [...body.querySelectorAll('h2')].find(x => x.textContent.trim() === name), els = [];
      for (let el = h && h.nextElementSibling; el && el.tagName !== 'H2'; el = el.nextElementSibling) els.push(el);
      return { h, els };
    };
    const code = sec('代號旗標'), gone = sec('已消失');
    const trs = code.els.flatMap(el => [...el.querySelectorAll('tbody tr')]).filter(tr => !known.some(t => t.contains(tr)));
    const lis = gone.els.filter(el => el.tagName === 'UL').flatMap(ul => [...ul.children]);
    return [{ name: '代號旗標', rows: trs, at: code.h }, { name: '已消失', rows: lis, at: gone.h }].filter(a => a.rows.length);
  }
  function flagSearch(body, before, areas) {
    const total = areas.reduce((n, a) => n + a.rows.length, 0);
    const box = document.createElement('div');
    box.className = 'lfilt flagq';
    box.innerHTML = `<input type="search" class="rboard__search lfilt__q" placeholder="找旗標名稱或關鍵字" aria-label="在全部旗標裡找">
<p class="lfilt__n" aria-live="polite"></p>`;
    before.before(box);
    const q = box.querySelector('input'), out = box.querySelector('.lfilt__n');
    const draw = () => {
      const w = q.value.trim().toLowerCase();
      const hits = areas.map(a => a.rows.filter(r => {
        const on = !w || r.textContent.toLowerCase().includes(w);
        r.classList.toggle('lf-off', !on);
        return on;
      }).length);
      const n = hits.reduce((x, y) => x + y, 0);
      areas.forEach((a, i) => { const t = a.rows[0] && a.rows[0].closest('table'); if (t) t.classList.toggle('lf-off', !hits[i]); });   // 沒中的表不留空表頭
      areas.forEach((a, i) => { if (a.open) a.open.open = !!w && hits[i] > 0; });
      out.innerHTML = !w ? `一次搜 ${areas.map(a => `${esc(a.name)} ${a.rows.length} 個`).join('、')}。`
        : n ? `找到 ${n}／${total} 個：${areas.map((a, i) => (hits[i] ? `<button type="button" class="textbtn" data-area="${i}">${esc(a.name)} ${hits[i]}</button>` : '')).filter(Boolean).join('、')}。點區名跳過去。`
          : `${areas.map(a => esc(a.name)).join('、')}都沒有，換個字試試。`;
    };
    q.addEventListener('input', draw);
    out.addEventListener('click', e => {
      const b = e.target.closest('[data-area]');
      if (!b) return;
      const y = areas[+b.dataset.area].at.getBoundingClientRect().top + window.scrollY - stickyOffset() - 12;
      window.scrollTo(0, Math.max(0, Math.round(y)));
    });
    body._clearFilter = () => { q.value = ''; draw(); };
    draw();
  }

  function wrowHtml(id, name, gist, date, why, hidden, fresh) {
    const dot = fresh ? '<span class="wfam__dot" role="img" aria-label="最新一期日報有更新" title="最新一期日報有更新"></span>' : '';
    return `<a class="wrow" href="${esc(routeHash({ view: 'page', id }))}"${hidden ? ' hidden' : ''}>
  <span class="wrow__name">${esc(name)}</span>
  ${gist ? `<span class="wrow__gist">${esc(gist)}</span>` : '<span class="wrow__gist"></span>'}
  <span class="wrow__meta">${esc(date || '')}${dot}</span>
  ${why ? `<span class="wrow__why">${esc(why)}</span>` : ''}
</a>`;
  }

  // ── 頁底「往哪去」：互相引用／引用本頁／也談到同樣主題 ─────────────────────
  // 資料：graph.json 的 edges {s,d,body}（body＝正文連結數）與節點 alsoSee。
  // 不列：本頁、封存頁、redirect 殼、feature-radar 月封存、同家族（已在頁頂切換列）。
  function onwardGroups(id, graph, kbById, exclude) {
    const skip = x => x === id || exclude.has(x) || /^feature-radar-archive/.test(x) ||
      !!(kbById[x] && (kbById[x].pageRole === 'archive' || kbById[x].pageRole === 'redirect'));
    const nodes = new Set(graph.nodes.map(n => n.id));
    const out = new Map(), inn = new Map();
    graph.edges.forEach(e => {
      if (!(e.body > 0) || e.s === e.d) return;
      if (e.s === id) out.set(e.d, (out.get(e.d) || 0) + e.body);
      else if (e.d === id) inn.set(e.s, (inn.get(e.s) || 0) + e.body);
    });
    const mutual = [], inbound = [];
    inn.forEach((m, x) => {
      if (skip(x) || !nodes.has(x)) return;
      const o = out.get(x) || 0;
      if (o > 0) mutual.push({ id: x, out: o, in: m });
      else inbound.push({ id: x, out: 0, in: m });
    });
    mutual.sort((a, b) => (b.out + b.in) - (a.out + a.in) || (a.id < b.id ? -1 : 1));
    inbound.sort((a, b) => b.in - a.in || (a.id < b.id ? -1 : 1));
    const listed = new Set(mutual.concat(inbound).map(r => r.id));
    const me = graph.nodes.find(n => n.id === id);
    const topical = ((me && me.alsoSee) || [])
      .filter(r => r && !listed.has(r.id) && !skip(r.id) && nodes.has(r.id))
      .map(r => ({ id: r.id, out: out.get(r.id) || 0, shared: r.shared || [] }));
    return { mutual, inbound, topical };
  }

  const ONWARD_SHOW = 5;
  // beforeRel：人物頁，下面緊接 renderPersonRel 的關聯區。星圖鈕與「你可能也想看」
  // （和第三組同一份 alsoSee）那裡已經有，這裡不重複印。
  async function renderOnward(id, host, { beforeRel = false } = {}) {
    if (!host) return;
    let data;
    try { data = await loadGraph(); } catch (e) { host.remove(); return; }
    if (!host.isConnected) return;
    _graphData = data;
    const fam = familyOf(id);
    const exclude = new Set(fam ? fam.members : []);
    childKidsOf(id).forEach(k => exclude.add(k.id));
    const g = onwardGroups(id, data, kbIndex().byId, exclude);
    const nameOf = x => (data.nodes.find(n => n.id === x) || {}).name || x;
    const row = (r, why, i) => {
      const info = pageInfo(r.id);
      return wrowHtml(r.id, info.name, info.gist, info.date, why, i >= ONWARD_SHOW);
    };
    const group = (key, title, rows, whyOf) => {
      if (!rows.length) return '';
      const more = rows.length - ONWARD_SHOW;
      return `<div class="wgo__grp" data-wgo="${key}">
<div class="wgo__h">${esc(title)}<small>${rows.length} 頁${more > 0 ? `，列前 ${ONWARD_SHOW}` : ''}</small></div>
${rows.map((r, i) => row(r, whyOf(r), i)).join('')}
${more > 0 ? `<button type="button" class="wgo__more" aria-expanded="false" data-more="${more}">再列 ${more} 頁</button>` : ''}
</div>`;
    };
    if (beforeRel) g.topical = [];
    const inMap = !beforeRel && data.nodes.some(n => n.id === id);
    const body = group('mutual', '互相引用', g.mutual, r => (r.out === r.in ? `互相引用各 ${r.out} 處` : `本頁引用它 ${r.out} 處，它引用本頁 ${r.in} 處`))
      + group('inbound', '引用本頁', g.inbound, r => `引用本頁 ${r.in} 處`)
      + group('topical', '也談到同樣主題', g.topical, r => (r.shared.length ? `都談到 ${r.shared.map(nameOf).join('、')}` : `本頁引用它 ${r.out} 處`));
    if (!body && !inMap) { host.remove(); return; }
    host.classList.add('wgo');
    host.innerHTML = `<div class="wiki__section-h">往哪去${inMap ? `<button class="map__link-btn" type="button" onclick="openMapAt('${esc(id)}')">在星圖上看 →</button>` : ''}</div>${body}`;
    host.addEventListener('click', e => {
      const b = e.target.closest('.wgo__more');
      if (!b) return;
      const grp = b.closest('.wgo__grp');
      const open = b.getAttribute('aria-expanded') !== 'true';
      grp.querySelectorAll('.wrow').forEach((el, i) => { if (i >= ONWARD_SHOW) el.hidden = !open; });
      b.setAttribute('aria-expanded', String(open));
      b.textContent = open ? '收合' : `再列 ${b.dataset.more} 頁`;
    });
    tocRefresh();
  }

  // ── Search ───────────────────────────────────────────────────────────────────
  let _searchIdx  = -1;      // keyboard-selected result index
  let _searchCorpus = null;  // null = not yet loaded

  // ── Search log (local-only query footprint) ───────────────────────────────────
  const SEARCH_LOG_KEY   = 'claude-news-search-log';
  const SEARCH_LOG_LIMIT = 200;
  const SEARCH_LOG_DEBOUNCE_MS = 800;
  let _searchLogTimer = null;

  function todayStr() {
    const d = new Date();
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  }

  function readSearchLog() {
    try {
      const raw = localStorage.getItem(SEARCH_LOG_KEY);
      const arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (e) {
      return [];
    }
  }

  function writeSearchLog(arr) {
    try {
      localStorage.setItem(SEARCH_LOG_KEY, JSON.stringify(arr));
    } catch (e) {
      // localStorage unavailable (private mode etc.) — silently skip
    }
  }

  // Record a finalized query (debounced caller). Dedupes same query+day, updates hits.
  function logSearchQuery(q, hits) {
    const query = q.trim();
    if (!query) return;
    let log;
    try {
      log = readSearchLog();
    } catch (e) {
      return;
    }
    const d = todayStr();
    const existingIdx = log.findIndex(entry => entry.q === query && entry.d === d);
    if (existingIdx >= 0) {
      log[existingIdx].hits = hits;
      // move updated entry to front (most recent activity first)
      const [entry] = log.splice(existingIdx, 1);
      log.unshift(entry);
    } else {
      log.unshift({ q: query, hits, d });
    }
    if (log.length > SEARCH_LOG_LIMIT) log = log.slice(0, SEARCH_LOG_LIMIT);
    writeSearchLog(log);
  }

  function scheduleSearchLog(q, hits) {
    if (_searchLogTimer) clearTimeout(_searchLogTimer);
    _searchLogTimer = setTimeout(() => {
      logSearchQuery(q, hits);
      renderZeroHitPanel();
    }, SEARCH_LOG_DEBOUNCE_MS);
  }

  function getZeroHitLog() {
    return readSearchLog().filter(e => e.hits === 0).slice(0, 10);
  }

  function renderZeroHitPanel() {
    const wrap = $('#search-zerohit');
    if (!wrap) return;
    const items = getZeroHitLog();
    if (!items.length) { wrap.innerHTML = ''; wrap.classList.remove('is-visible'); return; }
    wrap.classList.add('is-visible');
    const rows = items.map(e => {
      const [, m, day] = (e.d || '').split('-');
      const md = (m && day) ? `${m}/${day}` : e.d;
      return `<div class="search-zerohit__row"><span class="search-zerohit__q">${esc(e.q)}</span><span class="search-zerohit__d">${esc(md || '')}</span></div>`;
    }).join('');
    wrap.innerHTML = `
      <button class="search-zerohit__toggle" type="button" onclick="toggleZeroHitPanel()" aria-expanded="false">
        <svg class="search-zerohit__chev" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>
        查無結果的搜尋（${items.length}）
      </button>
      <div class="search-zerohit__body">
        <div class="search-zerohit__list">${rows}</div>
        <div class="search-zerohit__actions">
          <button class="search-zerohit__btn" type="button" onclick="copyZeroHitLog()">複製清單</button>
          <button class="search-zerohit__btn" type="button" onclick="clearZeroHitLog()">清除</button>
        </div>
      </div>`;
  }

  window.toggleZeroHitPanel = function () {
    const wrap = $('#search-zerohit');
    if (!wrap) return;
    const open = wrap.classList.toggle('is-open');
    const btn = wrap.querySelector('.search-zerohit__toggle');
    if (btn) btn.setAttribute('aria-expanded', String(open));
  };

  window.copyZeroHitLog = function () {
    const items = getZeroHitLog();
    const text = items.map(e => `${e.q} · ${e.d}`).join('\n');
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).catch(() => {});
    }
  };

  window.clearZeroHitLog = function () {
    try {
      const log = readSearchLog().filter(e => e.hits !== 0);
      writeSearchLog(log);
    } catch (e) { /* ignore */ }
    renderZeroHitPanel();
  };

  // Load search-index.json once; fallback to metadata-only corpus on error
  async function loadSearchCorpus() {
    if (_searchCorpus) return;
    try {
      const r = await fetch('data/search-index.json');
      _searchCorpus = await r.json();
    } catch (e) {
      console.warn('[search] index load failed, falling back to metadata', e);
      const data = window.WIKI_DATA || {};
      _searchCorpus = [
        ...(data.entities || []).map(e => ({ ...e, type: 'entity', text: e.summary || '' })),
        ...(data.topics   || []).map(t => ({ ...t, type: 'topic',  text: t.summary || '' })),
      ];
    }
  }

  // Extract a snippet of text around the first keyword match
  function getSnippet(text, q, context = 90) {
    const lower = text.toLowerCase();
    const qi    = lower.indexOf(q.toLowerCase());
    if (qi < 0) return '';
    const start   = Math.max(0, qi - 25);
    const end     = Math.min(text.length, qi + q.length + context);
    let snippet   = text.slice(start, end).replace(/\n/g, ' ').trim();
    if (start > 0)              snippet = '…' + snippet;
    if (end < text.length)      snippet += '…';
    return snippet;
  }

  // q 可以是字串或詞陣列（拆詞搜尋時每個命中的詞都標）；長詞先比，避免短詞搶走長詞的一段
  function highlight(text, q) {
    const terms = (Array.isArray(q) ? q : [q]).filter(Boolean).map(t => esc(t));
    if (!terms.length || !text) return esc(text);
    terms.sort((a, b) => b.length - a.length);
    const re = new RegExp('(' + terms.map(t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')', 'gi');
    return esc(text).replace(re, '<mark>$1</mark>');
  }

  // 查詢拆詞：以空白分詞。含中文的詞整串找不到時，退回它的片段——
  // 中文連續段切成 2 字元滑動片段、英數段原樣——讓「MCP 怎麼設定」這種問句也有結果。
  function searchTerms(q) {
    const CJK = /[\u3400-\u9fff]/;
    return String(q || '').toLowerCase().split(/\s+/).filter(Boolean).map(t => {
      const grams = [];
      if (CJK.test(t)) {
        const runs = t.match(/[\u3400-\u9fff]+|[^\u3400-\u9fff]+/g) || [];
        if (runs.length > 1 || t.length > 2) {
          runs.forEach(run => {
            if (CJK.test(run) && run.length > 2) {
              for (let i = 0; i < run.length - 1; i++) grams.push(run.slice(i, i + 2));
            } else {
              grams.push(run);
            }
          });
        }
      }
      return { t, grams };
    });
  }

  // 搜尋排序（純函式，src/tests/test_web_search.py 直接跑這段）：
  // 每個詞都要命中（AND）；欄位分數照舊（頁名＞id＞摘要＞內文），內文命中次數加分；
  // 封存頁與舊日報降權，讓現行 wiki 頁排在前面；同分時日期新的在前。
  // dates：{ wiki 頁 id: 最後新聞更新日 }，日報與週報用自己的 id 當日期。
  function rankSearch(corpus, q, dates) {
    const lq = String(q || '').trim().toLowerCase();
    const terms = searchTerms(lq);
    if (!terms.length) return [];
    const multi = terms.length > 1;
    const wholeWord = (hay, t) => {
      if (!/^[a-z0-9]/.test(t) || !/[a-z0-9]$/.test(t)) return true;   // 中文沒有詞界，子字串就算
      let i = -1;
      while ((i = hay.indexOf(t, i + 1)) !== -1) {
        const before = i ? hay[i - 1] : '', after = hay[i + t.length] || '';
        if (!/[a-z0-9]/.test(before) && !/[a-z0-9]/.test(after)) return true;
      }
      return false;
    };
    const fieldScore = (f, t) => {
      if (f.name === t || f.id === t) return 100;
      // 多詞查詢裡，英數詞只咬到別的字的一部分（mode 咬到 model）不算頁名命中；
      // 單詞查詢保留邊打邊找的前綴行為。
      const nameOk = f.name.includes(t) && (!multi || wholeWord(f.name, t));
      const idOk = f.id.includes(t) && (!multi || wholeWord(f.id, t));
      if (nameOk && f.name.startsWith(t)) return 80;
      if (idOk && f.id.startsWith(t)) return 70;
      if (nameOk) return 50;
      if (idOk) return 40;
      if (f.summary.includes(t)) return 20;
      if (f.text.includes(t)) return 10;
      return 0;
    };
    const countBonus = (hay, t) => {
      let n = 0, i = 0;
      while (n < 60 && (i = hay.indexOf(t, i)) !== -1) { n++; i += t.length; }
      return Math.log2(1 + n) * 2;
    };
    const digestIds = corpus.filter(x => x.type === 'digest').map(x => x.id).sort();
    const newestDigest = digestIds.length ? digestIds[digestIds.length - 1] : '';
    const recentCut = newestDigest
      ? new Date(new Date(newestDigest + 'T00:00:00Z').getTime() - 7 * 86400000).toISOString().slice(0, 10)
      : '';
    const recentWeeks = corpus.filter(x => x.type === 'weekly').map(x => x.id).sort().slice(-2);
    const out = [];
    corpus.forEach(item => {
      const f = {
        name: (item.name || '').toLowerCase(), id: (item.id || '').toLowerCase(),
        summary: (item.summary || '').toLowerCase(), text: (item.text || '').toLowerCase(),
      };
      let total = 0, nameHit = false;
      const hits = [];
      for (const { t, grams } of terms) {
        let s = fieldScore(f, t);
        if (s) {
          if (s >= 40) nameHit = true;
          s += countBonus(f.text, t);
          hits.push(t);
        } else if (grams.length) {
          let sub = 0;
          grams.forEach(g => {
            const gs = fieldScore(f, g);
            if (gs) { sub += gs + countBonus(f.text, g); hits.push(g); }
          });
          s = (sub / grams.length) * 0.5;   // 片段比對是退路，分數打對折
        }
        if (!s) return;
        total += s;
      }
      let score = total / terms.length;
      if (terms.length > 1) {
        const ps = fieldScore(f, lq);        // 整句原樣出現再加分
        if (ps) { score += ps * 0.5 + countBonus(f.text, lq); hits.unshift(lq); if (ps >= 40) nameHit = true; }
      }
      const type = item.type || item.pageType || 'entity';
      const archived = /-archive(-|$)/.test(f.id) || f.name.includes('封存');
      let date = (dates && dates[item.id]) || '';
      if (type === 'digest' || type === 'weekly') date = item.id || '';
      if (archived) score *= 0.3;
      else if (type === 'digest') score *= (recentCut && item.id >= recentCut) ? 0.8 : 0.5;
      else if (type === 'weekly') score *= recentWeeks.includes(item.id) ? 0.9 : 0.5;
      out.push({ item, score, nameHit, hits, date });
    });
    out.sort((a, b) => (b.score - a.score) || (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));
    return out.slice(0, 10);
  }

  function runSearch(q) {
    const results = $('#search-results');
    if (!results) return;
    _searchIdx = -1;
    if (!q.trim()) {
      results.innerHTML = '';
      if (_searchLogTimer) { clearTimeout(_searchLogTimer); _searchLogTimer = null; }
      return;
    }

    if (!_searchCorpus) {
      results.innerHTML = '<div class="search-empty">索引載入中…</div>';
      // 補一次載入並在完成後重跑當前查詢，避免訊息永遠停在「載入中」
      loadSearchCorpus().then(() => {
        const cur = $('#search-input');
        if (_searchCorpus && cur && cur.value.trim() === q.trim()) runSearch(q);
      });
      return;
    }

    const _wd = window.WIKI_DATA || {};
    const dates = {};
    [...(_wd.entities || []), ...(_wd.topics || [])].forEach(p => {
      dates[p.id] = p.lastNewsUpdate || p.lastUpdated || '';
    });
    const scored = rankSearch(_searchCorpus, q, dates);

    scheduleSearchLog(q, scored.length);

    if (!scored.length) {
      results.innerHTML = `<div class="search-empty">找不到「${esc(q)}」相關結果</div>`;
      return;
    }

    results.innerHTML = scored.map(({ item, nameHit, hits }, i) => {
      const pageType  = item.type || item.pageType || 'entity';
      const isRadar   = pageType === 'radar';
      const isDigest  = pageType === 'digest';
      const isWeekly  = pageType === 'weekly';
      const typeCls   = (pageType === 'topic' || isDigest || isWeekly) ? 'topic' : 'entity';
      const typeLabel = isDigest ? '日報' : (isWeekly ? '週報' : (isRadar ? '雷達' : (pageType === 'overview' ? '總覽' : (pageType === 'topic' ? '議題' : '實體'))));

      // For name/summary hits show summary; for content hits show match context
      let snippetHtml = '';
      if (!nameHit && item.text) {
        const lowText = item.text.toLowerCase();
        const at = hits.find(h => lowText.includes(h));
        const raw = at ? getSnippet(item.text, at) : '';
        if (raw) snippetHtml = `<div class="search-result__snippet">${highlight(raw, hits)}</div>`;
      } else if (item.summary) {
        snippetHtml = `<div class="search-result__summary">${esc(item.summary.slice(0, 90))}…</div>`;
      }

      const pill   = item.pill   || 'gray';
      const status = item.status || '';
      const pillHtml = status
        ? `<span class="search-result__pill"><span class="pill pill--${pill}">${esc(statusLabelShort(status))}</span></span>`
        : '';
      return `<div class="search-result" data-idx="${i}" data-id="${esc(item.id)}" data-pagetype="${esc(pageType)}"
                   onclick="pickSearch('${esc(item.id)}','${esc(pageType)}')">
  <span class="search-result__type search-result__type--${typeCls}">${typeLabel}</span>
  <div class="search-result__body">
    <div class="search-result__name">${highlight(item.name || item.id, hits)}</div>
    ${snippetHtml}
  </div>
  ${pillHtml}
</div>`;
    }).join('');
  }

  function navigateSearch(dir) {
    const items = $$('#search-results .search-result');
    if (!items.length) return;
    items.forEach(el => el.classList.remove('is-selected'));
    _searchIdx = (_searchIdx + dir + items.length) % items.length;
    items[_searchIdx].classList.add('is-selected');
    items[_searchIdx].scrollIntoView({ block: 'nearest' });
  }

  function confirmSearch() {
    const sel = $('#search-results .search-result.is-selected') || $('#search-results .search-result');
    if (sel) sel.click();
  }

  window.pickSearch = function (id, pageType) {
    closeSearch();
    if (pageType === 'digest') { openDigestPage(id); return; }
    if (pageType === 'weekly') { openWeeklyPage(id); return; }
    openWikiPage(id, pageType);
  };

  window.openSearch = function () {
    const overlay = $('#search-overlay');
    if (!overlay) return;
    overlay.classList.add('is-open');
    document.body.style.overflow = 'hidden';
    const input = $('#search-input');
    if (input) { input.value = ''; input.focus(); }
    const results = $('#search-results');
    if (results) results.innerHTML = '';
    _searchIdx = -1;
    // Pre-load search corpus in background (no-op if already loaded)
    loadSearchCorpus();
    renderZeroHitPanel();
  };

  window.closeSearch = function () {
    const overlay = $('#search-overlay');
    if (!overlay) return;
    overlay.classList.remove('is-open');
    document.body.style.overflow = '';
  };

  // wire up search input on DOMContentLoaded (below)

  // ── Tools insights panel ─────────────────────────────────────────────────────
  let _toolsFilterActive = 'all';

  // 工具總表＝首欄表頭是「工具」的那張。頁上不只一張表（最前面是症狀表），不能取第一張。
  function findToolsTable(body) {
    return Array.from(body.querySelectorAll('table')).find(t => {
      const th = t.querySelector('thead th');
      return th && th.textContent.trim() === '工具';
    }) || null;
  }

  window._setToolsFilter = function (key) {
    _toolsFilterActive = key;
    // Update filter button styles
    $$('.tools-insights__filter-btn').forEach(btn => {
      btn.classList.toggle('is-active', btn.dataset.filter === key);
    });
    // Show/hide table rows
    const body = $('#detail-content .detail__body');
    const table = body && findToolsTable(body);
    if (!table) return;
    const rows = Array.from(table.querySelectorAll('tbody tr'));
    rows.forEach(row => {
      if (key === 'all') { row.style.display = ''; return; }
      const cells = row.cells;
      const adoptCell = cells[2] ? cells[2].textContent.trim() : '';
      const typeCell  = cells[1] ? cells[1].textContent.trim() : '';
      let show = false;
      if (key === 'adopted')        show = adoptCell.includes('✅');
      else if (key === 'niche')     show = adoptCell.includes('⚡');
      else if (key === 'watching')  show = adoptCell.includes('⏳');
      else if (key === 'skeptical') show = adoptCell.includes('⚠️');
      else show = typeCell === key;
      row.style.display = show ? '' : 'none';
    });
  };

  function injectToolsInsights(container) {
    const body = container.querySelector('.detail__body');
    if (!body) return;
    const table = findToolsTable(body);
    if (!table) return;
    const rows = Array.from(table.querySelectorAll('tbody tr'));
    if (!rows.length) return;

    let inactive = 0;
    let adopted = 0, niche = 0, watching = 0;
    const typeCount = {};

    // Schema: 工具 | 類型 | 採用(✅⚡⏳⚠️❌) | 首次出現 | 簡介
    rows.forEach(row => {
      const cells = row.cells;
      if (cells.length < 3) return;
      const adopt = cells[2].textContent.trim();
      const type  = cells[1].textContent.trim();
      if (adopt.includes('✅')) adopted++;
      else if (adopt.includes('⚡')) niche++;
      else if (adopt.includes('⏳')) watching++;
      else if (adopt.includes('⚠️')) inactive++;
      if (type) typeCount[type] = (typeCount[type] || 0) + 1;
    });

    const total = rows.length;
    const topTypes = Object.entries(typeCount).sort((a, b) => b[1] - a[1]).slice(0, 6);
    const filterBtns = [
      { key: 'all',      label: `全部 ${total}` },
      { key: 'adopted',  label: `廣泛採用 ${adopted}`, n: adopted },
      { key: 'niche',    label: `小圈子 ${niche}`, n: niche },
      { key: 'watching', label: `觀望 ${watching}`, n: watching },
      { key: 'skeptical',label: `存疑 ${inactive}`, n: inactive },
    ].filter(f => f.n !== 0);   // 筆數 0 的鈕點了只會得到空表
    topTypes.forEach(([t]) => filterBtns.push({ key: t, label: `${t} ${typeCount[t]}` }));

    const panel = document.createElement('div');
    panel.className = 'tools-insights';
    panel.innerHTML = `
<div class="tools-insights__filter-bar">
  ${filterBtns.map(f => `<button class="tools-insights__filter-btn${f.key === 'all' ? ' is-active' : ''}" data-filter="${esc(f.key)}" onclick="_setToolsFilter('${f.key.replace(/'/g, "\\'")}')">${esc(f.label)}</button>`).join('')}
</div>`;
    // 緊貼它要篩的那張表（表格本身不包容器，見 markScrollTables）
    table.before(panel);
    _toolsFilterActive = 'all';

    // Auto-sort by adoption (col 2) descending on load: ✅ → ⚡ → ⏳ → ⚠️
    const ths = Array.from(table.querySelectorAll('thead th'));
    if (ths.length > 2) {
      ths[2].classList.add('sort-asc'); // prime for descending on first call
      sortTable(table, 2, ths[2], ths);
    }
  }

  // ── Callout 顯示修正 ─────────────────────────────────────────────────────────
  // 頁首 delta-first callout（"> **標題**（YYYY-MM-DD）\n> 說明…"）經 marked 轉出
  // 後是單一 <p>，描述文字過長時讀起來是一堵文字牆。這裡把標題行之後的描述
  // 依「；」拆成條列；沒有「；」可拆但仍過長時，改成可摺疊（預設收合前 3 行）。
  const CALLOUT_DESC_THRESHOLD = 120;

  // 頁頂框的樣式與摺疊都認「正文第一個引用」。帶日期的動態前面若排了「查無官方／待查證」的查證註記，
  // 註記會被畫成頁頂動態、真正的動態反而沒樣式：把註記移到動態後面，內容不刪。
  function leadCalloutFirst(body) {
    const first = body.querySelector(':scope > blockquote');
    if (!first || !/^\s*\S{0,3}\s*(?:查無官方|待查證)/.test(first.textContent)) return;
    const lead = personCallout(body);
    if (lead && lead !== first) first.before(lead);
  }

  function enhanceCallout(container) {
    const bq = container.querySelector('.detail__body > blockquote:first-of-type');
    if (!bq) return;
    const p = bq.querySelector('p');
    if (!p) return;
    const br = p.querySelector('br');
    if (!br) return;

    // 收集 <br> 之後的節點（=標題／日期之後的描述文字）——可能混雜文字節點與
    // 內嵌元素（如 wikilink 按鈕），拆條列／摺疊時必須保留這些元素節點本身，
    // 不能只取 textContent 重建（那樣會把 wikilink 按鈕壓扁成純文字）。
    const descNodes = [];
    for (let node = br.nextSibling; node; node = node.nextSibling) descNodes.push(node);
    if (!descNodes.length) return;
    const totalLen = descNodes.map(n => n.textContent || '').join('').trim().length;
    if (totalLen <= CALLOUT_DESC_THRESHOLD) return;

    // 攤平成 token 序列：文字節點依「；」切開（保留分隔符本身），元素節點整個複製保留
    const tokens = [];
    descNodes.forEach(node => {
      if (node.nodeType === Node.TEXT_NODE) {
        const segs = (node.textContent || '').split('；');
        segs.forEach((seg, i) => {
          if (seg) tokens.push({ text: seg });
          if (i < segs.length - 1) tokens.push({ text: '；', isBreak: true });
        });
      } else {
        tokens.push({ node: node.cloneNode(true) });
      }
    });

    // 依「；」分組——每個 isBreak token 之後另起一組
    const groups = [[]];
    tokens.forEach(tok => {
      groups[groups.length - 1].push(tok);
      if (tok.isBreak) groups.push([]);
    });
    while (groups.length && groups[groups.length - 1].length === 0) groups.pop();

    descNodes.forEach(n => n.remove());
    br.remove();

    const appendTokens = (host, group) => {
      group.forEach(tok => host.appendChild(tok.node ? tok.node : document.createTextNode(tok.text)));
    };

    if (groups.length > 1) {
      const ul = document.createElement('ul');
      ul.className = 'callout-list';
      groups.forEach(group => {
        const li = document.createElement('li');
        appendTokens(li, group);
        ul.appendChild(li);
      });
      bq.appendChild(ul);
    } else {
      const span = document.createElement('span');
      span.className = 'callout__desc';
      appendTokens(span, groups[0] || []);
      p.appendChild(document.createElement('br'));
      p.appendChild(span);
      bq.classList.add('is-foldable');
      const toggle = document.createElement('button');
      toggle.type = 'button';
      toggle.className = 'callout__toggle';
      toggle.textContent = '展開全文 ▾';
      toggle.onclick = () => {
        const expanded = bq.classList.toggle('is-expanded');
        toggle.textContent = expanded ? '收合 ▴' : '展開全文 ▾';
      };
      bq.appendChild(toggle);
    }
  }

  // ── Sortable tables ──────────────────────────────────────────────────────────
  // 開頭是數字的格（可帶「約」「<」、正負號、$ 與千分位）→ 數值；K／M／B、萬／億／兆換算。
  // 日期與三段版本號不是數量，回 null。
  const NUM_UNIT = { K: 1e3, M: 1e6, B: 1e9, T: 1e12, 萬: 1e4, 億: 1e8, 兆: 1e12 };
  function cellNumber(t) {
    if (/^\d{4}[-/.年]\d|^\d{1,2}[-/]\d{2}(?!\d)|^\d+\.\d+\.\d/.test(t)) return null;
    const m = /^(?:約|[~～≈<>≤≥])?\s*([+\-−–]?)\s*(?:US)?\$?\s*(\d[\d,]*(?:\.\d+)?)\s*(?:([KMBT])(?![A-Za-z])|([萬億兆]))?/.exec(t);
    if (!m) return null;
    const v = Number(m[2].replace(/,/g, '')) * (NUM_UNIT[m[3] || m[4]] || 1);
    return /[-−–]/.test(m[1]) ? -v : v;
  }
  function cellSortValue(text) {
    const t = text.trim();
    const fires = (t.match(/🔥/g) || []).length;
    if (fires > 0) return fires;
    // 程度詞（可帶圖示，如「⚠️ 高」）：圖示只是裝飾，同一個圖示底下仍有高低
    const level = t.replace(/^[^\p{L}\p{N}]+/u, '');
    if (/^[高中低]$/.test(level)) return { 高: 3, 中: 2, 低: 1 }[level];
    const num = cellNumber(t);
    if (num !== null) return num;
    // Activity circles
    if (t.includes('🟢')) return 3;
    if (t.includes('🟡')) return 2;
    if (t.includes('🔴')) return 1;
    if (t.includes('⚫')) return 0;
    // Trial value
    if (t.includes('✅')) return 3;
    if (t.includes('⚡')) return 2;
    if (t.includes('⏳')) return 1;
    if (t.includes('⚠️')) return 0;
    if (t.includes('❌')) return -1;
    // Date strings sort lexicographically (YYYY-MM-DD or MM-DD)
    if (/^\d{2,4}-\d{2}(-\d{2})?$/.test(t)) return t;
    // 版本號逐段補零，字串比較才會是 2.1.9 在 2.1.352 前面
    if (/^v?\d+\.\d+\.\d+/i.test(t)) return t.toLowerCase().replace(/^v/, '').replace(/\d+/g, d => d.padStart(6, '0'));
    return t.toLowerCase();
  }
  // 同欄混了數字與文字（「—」「未公開」）：文字一律排在數字後面，升冪降冪都一樣
  function compareCells(a, b, dir) {
    const av = cellSortValue(a), bv = cellSortValue(b), an = typeof av === 'number', bn = typeof bv === 'number';
    if (an && bn) return (av - bv) * dir;
    if (an !== bn) return an ? -1 : 1;
    return av.localeCompare(bv, 'zh-TW') * dir;
  }

  function sortTable(table, col, activeTh, ths) {
    const tbody = table.querySelector('tbody');
    if (!tbody) return;
    const wasAsc = activeTh.classList.contains('sort-asc');
    const dir = wasAsc ? -1 : 1;
    ths.forEach(th => th.classList.remove('sort-asc', 'sort-desc'));
    activeTh.classList.add(dir === 1 ? 'sort-asc' : 'sort-desc');
    const rows = Array.from(tbody.querySelectorAll('tr'));
    rows.sort((a, b) => compareCells(a.cells[col]?.textContent || '', b.cells[col]?.textContent || '', dir));
    rows.forEach(r => tbody.appendChild(r));
  }

  function makeTablesSortable(container) {
    container.querySelectorAll('.detail__body table').forEach(table => {
      const ths = Array.from(table.querySelectorAll('thead th'));
      if (!ths.length) return;
      ths.forEach((th, col) => {
        th.classList.add('sortable');
        th.addEventListener('click', () => sortTable(table, col, th, ths));
      });
    });
    markScrollTables();
  }

  // 寬表第一欄固定：只給真的橫向捲得動的表掛 .tbl-scroll（樣式在 design.css）。
  // ResizeObserver 讓轉向、改視窗寬、原本收著後來展開的表都會重量一次。
  // 同一個寬度下只量一次：掛上 class 會讓第一欄變窄，再量會在「溢出／不溢出」之間來回跳。
  // 兩欄表的第一欄在手機上會被擠成兩個字一行，兩種情形要保寬度：
  // 'ask'＝速答表（表頭「你會問」，問句長短不一，給最小寬、可折行）；'short'＝第一欄全是 8 字內短詞（不換行）。
  function kvTableKind(rows) {
    if (!rows.length || !rows.every(r => r.length === 2)) return '';
    if (rows[0][0] === '你會問') return 'ask';
    return rows.every(r => r[0].length <= 8) ? 'short' : '';
  }
  let _tblRO = null;
  function markScrollTables() {
    const mark = t => {
      const cw = t.clientWidth;
      if (!cw || t._tblCw === cw) return;
      t._tblCw = cw;
      t.classList.remove('tbl-scroll');
      if (t.scrollWidth <= cw + 1) return;
      // 第一欄固定寬：原寬，上限四成可視寬、下限 72px（太窄會變直排）
      const first = t.querySelector('tr > :first-child');
      const w = first ? first.getBoundingClientRect().width : 0;
      t.style.setProperty('--tbl-col1', Math.round(Math.max(72, Math.min(w, cw * 0.4))) + 'px');
      t.classList.add('tbl-scroll');
    };
    if (_tblRO) _tblRO.disconnect();
    else if (typeof ResizeObserver !== 'undefined') _tblRO = new ResizeObserver(es => es.forEach(e => mark(e.target)));
    document.querySelectorAll('.detail__body table').forEach(t => {
      const kv = kvTableKind(Array.from(t.rows, r => Array.from(r.cells, c => c.textContent.trim())));
      if (kv) t.classList.add('tbl-kv');
      if (kv === 'ask') t.classList.add('tbl-kv--ask');
      mark(t);
      if (_tblRO) _tblRO.observe(t);
    });
  }

  // ── Init ─────────────────────────────────────────────────────────────────────
  document.addEventListener('DOMContentLoaded', () => {
    // keyboard shortcuts
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape') {
        const overlay = $('#search-overlay');
        if (overlay && overlay.classList.contains('is-open')) { closeSearch(); return; }
        const detail = $('#view-detail');
        if (detail && detail.classList.contains('is-active')) closeDetail();
      }
      if (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
        e.preventDefault();
        openSearch();
      }
      // Arrow keys in search
      if ($('#search-overlay')?.classList.contains('is-open')) {
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
          e.preventDefault();
          navigateSearch(e.key === 'ArrowDown' ? 1 : -1);
        }
        if (e.key === 'Enter') {
          e.preventDefault();
          confirmSearch();
        }
      }
    });

    // search input live handler
    const searchInput = $('#search-input');
    if (searchInput) {
      searchInput.addEventListener('input', () => runSearch(searchInput.value));
    }

    // marked.js config
    if (typeof marked !== 'undefined') {
      marked.setOptions({ breaks: true, gfm: true });
      marked.use({ tokenizer: { url: bareUrlToken } });
    }

    // render today on load
    viewReady.today = renderLatestDigest();
    rendered.today = true;

    // dynamically update ABOUT "last ingest" from digestIndex
    const digestIdx = window.WIKI_DATA && window.WIKI_DATA.digestIndex;
    if (digestIdx && digestIdx.length > 0) {
      const latest = digestIdx[0];
      const dateFmt = latest.date.replace(/-/g, '·'); // "2026·05·22"
      const lastEl  = $('.about__prov-last');
      const subEl   = $('.about__prov-lastsub');
      if (lastEl) lastEl.innerHTML = `<em>${dateFmt}</em>`;
      if (subEl)  subEl.textContent = `${latest.articleCount} articles · 10 sources · curated daily`;
    }

    // 依網址落到正確的頁（直接開網址、重新整理、PWA 啟動都走這裡）；捲動位置由路由自己還原
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    route();
  });

  // ── Map：wiki 連結地圖（data/graph.json，d3 首次開啟才載入）────────────────────
  // 讀者視角：頁名、領域、被引用數、距上次新聞。維運診斷（孤兒、盲區）不在此頁。
  // 領域色取既有語意 token（ochre/info/success/warn/danger/ink），單一強調色原則的
  // 例外比照「emoji 只允許在資料值」：顏色在這裡是資料值，不是 UI 強調。
  // 玩法（2026-09-04 使用者點名）：疊層（今天動過／來源餵養）、兩點連連看、隨機漫步、
  // 詳頁小星圖。不做足跡（不留任何瀏覽紀錄）、不做時光機。
  const MAP_DOMAIN_TOKEN = {
    '🤖 模型': '--ochre-9', '🛠️ 工具/功能': '--info', '💼 商業': '--success',
    '🏛️ 政策/安全': '--danger', '🌐 社群': '--warn', '👤 人物': '--ink-3', '💻 開發實務': '--info', '': '--ink-2',
  };
  const MAP_CHIPS = ['全部', '🤖 模型', '🛠️ 工具/功能', '💼 商業', '🏛️ 政策/安全', '🌐 社群', '👤 人物', '💻 開發實務'];
  let mapState = null;
  let graphPromise = null;

  function loadD3() {
    if (window.d3) return Promise.resolve(window.d3);
    return new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = 'https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js';
      s.onload = () => resolve(window.d3);
      s.onerror = () => reject(new Error('d3 載入失敗'));
      document.head.appendChild(s);
    });
  }
  function loadGraph() {
    if (!graphPromise) {
      graphPromise = fetch('data/graph.json').then(r => { if (!r.ok) throw new Error('graph.json ' + r.status); return r.json(); })
        .catch(e => { graphPromise = null; throw e; });
    }
    return graphPromise;
  }

  function mapCss(name) {
    return getComputedStyle(document.documentElement).getPropertyValue(name).trim() || '#888';
  }
  function mapAgeOpacity(days) {
    if (days == null) return 0.85;
    if (days <= 7) return 1; if (days <= 30) return 0.78; if (days <= 90) return 0.55; return 0.35;
  }
  function mapRadius(n, mode) {
    if (mode === 'lines') return 3.5 + Math.sqrt((n.lines || 0) / 30);
    if (mode === 'age')   return 3.5 + Math.min(n.daysSinceNews == null ? 60 : n.daysSinceNews, 180) / 16;
    return 3.5 + Math.sqrt(n.inBody || 0) * 2.1;
  }
  function mapOpenable(n) {
    return n.pageType === 'entity' || n.pageType === 'topic' || n.id === 'feature-radar' || n.id === 'overview';
  }
  function mapColor(n) { return mapCss(MAP_DOMAIN_TOKEN[n.domain] || '--ink-2'); }

  // 疊層：{type:'none'|'today'|'source'|'set', slug?, ids?, label?}
  function mapOverlayHit(n) {
    const o = mapState.overlay;
    if (!o || o.type === 'none') return true;
    if (o.type === 'today') return !!n.lastNewsUpdate && n.lastNewsUpdate === mapState.latestNews;
    if (o.type === 'source') return !!(n.sources && n.sources[o.slug]);
    if (o.type === 'set') return o.ids.has(n.id);
    return true;
  }


  // 關聯領域：鄰居（正文邊）按領域計數，畫成一列小條——回答「這個人／這頁跟哪些領域有關」
  function mapDomainMix(nodeId, edges, byId, excludeSelfDomain) {
    const cnt = new Map();
    edges.forEach(e => {
      const a = e.source?.id ?? e.source ?? e.s, b = e.target?.id ?? e.target ?? e.d;
      if (a !== nodeId && b !== nodeId) return;
      const other = byId.get(a === nodeId ? b : a);
      if (!other || !other.domain) return;
      cnt.set(other.domain, (cnt.get(other.domain) || 0) + 1);
    });
    const rows = [...cnt.entries()].sort((x, y) => y[1] - x[1]);
    const total = rows.reduce((s, r) => s + r[1], 0);
    if (!total) return '';
    return `<div class="map__mix" title="鄰居頁按領域計數">${rows.map(([d, c]) =>
      `<span class="map__mix-item"><i class="map__mix-dot" style="background:${mapCss(MAP_DOMAIN_TOKEN[d] || '--ink-2')}"></i>${esc(d.replace(/^[^\s]+\s/, ''))} <b>${Math.round(c / total * 100)}%</b></span>`).join('')}</div>`;
  }
  function mapLegendHtml() {
    return Object.entries(MAP_DOMAIN_TOKEN).filter(([d]) => d).map(([d, tok]) =>
      `<span class="map__legend-item"><i class="map__mix-dot" style="background:${mapCss(tok)}"></i>${esc(d.replace(/^[^\s]+\s/, ''))}</span>`).join('');
  }

  async function renderMap() {
    const canvas = $('#map-canvas');
    if (!canvas) return;
    canvas.innerHTML = '<div class="map__loading">載入星圖…</div>';
    let d3, data;
    try {
      [d3, data] = await Promise.all([loadD3(), loadGraph()]);
    } catch (e) {
      canvas.innerHTML = `<div class="map__loading">星圖暫時無法載入（${esc(e.message)}）。</div>`;
      return;
    }
    const nodes = data.nodes.map(n => Object.assign({}, n));
    const byId = new Map(nodes.map(n => [n.id, n]));
    const edgesAll = data.edges.filter(e => byId.has(e.s) && byId.has(e.d))
      .map(e => ({ source: e.s, target: e.d, body: e.body, tpl: e.tpl, part: e.part, n: e.body + e.tpl + e.part }));

    mapState = { d3, nodes, byId, edgesAll, domain: '全部', size: 'in', bodyOnly: true, selected: null, query: '',
                 overlay: { type: 'none' }, latestNews: data.latestNews || '', sourcesMeta: data.sources || [],
                 generated: data.generated || '', pathFrom: null, path: null, pendingSelect: mapState?.pendingSelect || null };
    mapUpdateSub();

    // chips
    const chipWrap = $('#map-domains');
    chipWrap.innerHTML = MAP_CHIPS.map(c => `<button class="domain-chip${c === '全部' ? ' domain-chip--active' : ''}" data-map-domain="${esc(c)}">${esc(c.replace(/^[^\s]+\s/, ''))}</button>`).join('');
    chipWrap.querySelectorAll('[data-map-domain]').forEach(b => b.addEventListener('click', () => {
      mapState.domain = b.dataset.mapDomain;
      chipWrap.querySelectorAll('.domain-chip').forEach(x => x.classList.toggle('domain-chip--active', x === b));
      mapRestyle();
    }));
    // 疊層下拉：無／今天動過／各來源
    const ov = $('#map-overlay');
    ov.innerHTML = `<option value="none">無</option><option value="today">最新一天動過的頁（${esc(mapState.latestNews)}）</option>` +
      mapState.sourcesMeta.filter(s => s.count > 0).map(s => `<option value="src:${esc(s.slug)}">來源：${esc(s.name)}（${s.count}）</option>`).join('');
    ov.onchange = () => {
      const v = ov.value;
      mapState.overlay = v === 'none' ? { type: 'none' } : v === 'today' ? { type: 'today' } : { type: 'source', slug: v.slice(4), label: ov.options[ov.selectedIndex].textContent };
      mapUpdateSub(); mapRestyle();
    };
    $('#map-size').onchange = e => { mapState.size = e.target.value; mapRestyle(true); };
    $('#map-body-only').onchange = e => { mapState.bodyOnly = e.target.checked; mapRebuildLinks(); };
    $('#map-random').onclick = () => mapRandomStep();
    const find = $('#map-find');
    find.oninput = () => { mapState.query = find.value.trim().toLowerCase(); mapRestyle(); };
    find.onkeydown = ev => {
      if (ev.key !== 'Enter' || !mapState.query) return;
      const hit = nodes.find(n => n.name.toLowerCase().includes(mapState.query) || n.id.includes(mapState.query));
      if (hit) mapSelect(hit, true);
    };

    // svg
    const isMobile = window.innerWidth < 720;
    const W = canvas.clientWidth || 900;
    const H = isMobile ? Math.max(420, Math.round(window.innerHeight * 0.62)) : Math.min(720, Math.max(480, window.innerHeight - 300));
    canvas.innerHTML = '';
    const svg = d3.select(canvas).append('svg').attr('width', W).attr('height', H).attr('viewBox', `0 0 ${W} ${H}`).attr('class', 'map__svg');
    const root = svg.append('g');
    const linkG = root.append('g').attr('class', 'map__links');
    const pulseG = root.append('g').attr('class', 'map__pulses');
    const nodeG = root.append('g').attr('class', 'map__nodes');
    const labelG = root.append('g').attr('class', 'map__labels');
    const zoom = d3.zoom().scaleExtent([0.35, 4]).on('zoom', ev => {
      root.attr('transform', ev.transform);
      mapState.k = ev.transform.k;
      mapLabelVisibility();
    });
    svg.call(zoom).on('dblclick.zoom', null);
    svg.on('click', ev => { if (ev.target === svg.node()) mapSelect(null); });
    Object.assign(mapState, { svg, root, linkG, pulseG, nodeG, labelG, zoom, W, H, k: 1, isMobile });

    const sim = d3.forceSimulation(nodes)
      .force('charge', d3.forceManyBody().strength(isMobile ? -140 : -230))
      .force('center', d3.forceCenter(W / 2, H / 2))
      .force('collide', d3.forceCollide().radius(n => mapRadius(n, mapState.size) + 4))
      .force('x', d3.forceX(W / 2).strength(0.05))
      .force('y', d3.forceY(H / 2).strength(0.09));
    mapState.sim = sim;

    const node = nodeG.selectAll('circle').data(nodes, n => n.id).join('circle')
      .attr('class', 'map__node')
      .attr('r', n => mapRadius(n, 'in'))
      .call(d3.drag()
        .on('start', (ev, n) => { if (!ev.active) sim.alphaTarget(0.25).restart(); n.fx = n.x; n.fy = n.y; })
        .on('drag', (ev, n) => { n.fx = ev.x; n.fy = ev.y; })
        .on('end', (ev, n) => { if (!ev.active) sim.alphaTarget(0); n.fx = null; n.fy = null; }))
      .on('click', (ev, n) => { ev.stopPropagation(); mapState.pathFrom ? mapFinishPath(n) : mapSelect(n); })
      .on('mouseenter', (ev, n) => { if (!mapState.selected) mapHover(n); })
      .on('mouseleave', () => { if (!mapState.selected) mapHover(null); });
    node.append('title').text(n => `${n.name}\n${n.domain || '根層頁'} · 被引用 ${n.inBody} · ${n.daysSinceNews == null ? '無新聞日期' : n.daysSinceNews + ' 天前有新聞'}`);

    labelG.selectAll('text').data(nodes, n => n.id).join('text')
      .attr('class', 'map__label').attr('dy', n => mapRadius(n, 'in') + 11).attr('text-anchor', 'middle')
      .text(n => n.name.length > 14 ? n.name.slice(0, 13) + '…' : n.name);

    mapRebuildLinks();
    sim.on('tick', () => {
      mapState.linkSel.attr('x1', e => e.source.x).attr('y1', e => e.source.y).attr('x2', e => e.target.x).attr('y2', e => e.target.y);
      nodeG.selectAll('circle').attr('cx', n => n.x).attr('cy', n => n.y);
      pulseG.selectAll('circle').attr('cx', n => n.x).attr('cy', n => n.y);
      labelG.selectAll('text').attr('x', n => n.x).attr('y', n => n.y);
    });
    mapRestyle();
    const legend = $('#map-legend'); if (legend) legend.innerHTML = mapLegendHtml();

    // 從日報／詳頁帶進來的請求（在圖建好之前就被叫到）
    if (mapState.pendingSelect) { const req = mapState.pendingSelect; mapState.pendingSelect = null; setTimeout(() => mapApplyRequest(req), 900); }

    // 主題切換時重取 token 色
    new MutationObserver(() => { mapRestyle(); const lg = $('#map-legend'); if (lg) lg.innerHTML = mapLegendHtml(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  }

  function mapUpdateSub() {
    const s = mapState, sub = $('#map-sub'); if (!sub) return;
    const o = s.overlay || { type: 'none' };
    const total = `<b>${s.nodes.length}</b> 頁 · <b>${s.edgesAll.length}</b> 條連結 · 資料 ${esc(s.generated)}`;
    if (o.type === 'today') sub.innerHTML = `亮著的是 <b>${esc(s.latestNews)}</b> 有新聞落地的頁。${total}`;
    else if (o.type === 'source') sub.innerHTML = `亮著的是被「<b>${esc(o.label.replace(/^來源：/, '').replace(/（\d+）$/, ''))}</b>」餵過的頁——看這個來源養出哪片星區。${total}`;
    else if (o.type === 'set') sub.innerHTML = `亮著的是 <b>${esc(o.label || '')}</b>。${total} <button class="map__link-btn" onclick="mapClearOverlay()">清除</button>`;
    else sub.innerHTML = `每頁一顆點，頁與頁之間的 wikilink 是線。點越大，被引用越多；顏色越淡，離上次新聞越久。${total}`;
  }
  window.mapClearOverlay = function () { if (!mapState) return; mapState.overlay = { type: 'none' }; const ov = $('#map-overlay'); if (ov) ov.value = 'none'; mapUpdateSub(); mapRestyle(); };

  function mapVisibleEdges() {
    const s = mapState;
    return s.bodyOnly ? s.edgesAll.filter(e => e.body > 0) : s.edgesAll;
  }
  function mapRebuildLinks() {
    const s = mapState, d3 = s.d3;
    const edges = mapVisibleEdges().map(e => Object.assign({}, e));
    s.linkSel = s.linkG.selectAll('line').data(edges, e => (e.source.id || e.source) + '>' + (e.target.id || e.target)).join('line')
      .attr('class', 'map__link').attr('stroke-width', e => 0.6 + Math.sqrt(s.bodyOnly ? e.body : e.n) * 0.5);
    s.sim.force('link', d3.forceLink(edges).id(n => n.id).distance(e => 60 + 26 / Math.sqrt(e.n)).strength(e => Math.min(0.9, 0.25 + e.n * 0.08)));
    s.edges = edges;
    s.neighbors = new Map();
    edges.forEach(e => {
      const a = e.source.id || e.source, b = e.target.id || e.target;
      if (!s.neighbors.has(a)) s.neighbors.set(a, new Set());
      if (!s.neighbors.has(b)) s.neighbors.set(b, new Set());
      s.neighbors.get(a).add(b); s.neighbors.get(b).add(a);
    });
    s.path = null; s.pathFrom = null;
    s.sim.alpha(0.6).restart();
    mapRestyle();
  }

  function mapNodeVisible(n) {
    const s = mapState;
    if (s.domain !== '全部' && !(n.tags || []).includes(s.domain)) return false;
    if (s.query && !(n.name.toLowerCase().includes(s.query) || n.id.includes(s.query))) return false;
    if (!mapOverlayHit(n)) return false;
    return true;
  }

  function mapRestyle(resize) {
    const s = mapState; if (!s || !s.nodeG) return;
    const focus = s.selected || s.hovered;
    const nb = focus ? (s.neighbors.get(focus.id) || new Set()) : null;
    const pathSet = s.path ? new Set(s.path) : null;
    const pathEdge = e => pathSet && pathSet.has(e.source.id) && pathSet.has(e.target.id) && Math.abs(s.path.indexOf(e.source.id) - s.path.indexOf(e.target.id)) === 1;
    const ochre = mapCss('--ochre-9');
    s.nodeG.selectAll('circle')
      .attr('fill', mapColor)
      .attr('r', n => mapRadius(n, s.size))
      .attr('fill-opacity', n => {
        if (!mapNodeVisible(n)) return 0.06;
        const base = mapAgeOpacity(n.daysSinceNews);
        if (pathSet) return pathSet.has(n.id) ? 1 : 0.08;
        if (!focus) return base;
        return (n.id === focus.id || nb.has(n.id)) ? Math.max(base, 0.9) : 0.08;
      })
      .attr('stroke', n => (focus && n.id === focus.id) || (pathSet && pathSet.has(n.id)) ? ochre : 'none')
      .attr('stroke-width', 2);
    if (resize) { s.sim.force('collide').radius(n => mapRadius(n, s.size) + 4); s.sim.alpha(0.3).restart(); s.labelG.selectAll('text').attr('dy', n => mapRadius(n, s.size) + 11); }
    s.linkSel
      .attr('stroke', e => (pathEdge(e) || (focus && (e.source.id === focus.id || e.target.id === focus.id))) ? mapCss('--ochre-7') : mapCss('--ink-4'))
      .attr('stroke-opacity', e => {
        if (pathSet) return pathEdge(e) ? 0.95 : 0.03;
        const vis = mapNodeVisible(e.source) && mapNodeVisible(e.target);
        if (!vis) return 0.03;
        if (!focus) return 0.35;
        return (e.source.id === focus.id || e.target.id === focus.id) ? 0.85 : 0.04;
      })
      .attr('stroke-width', e => pathEdge(e) ? 2.2 : 0.6 + Math.sqrt(s.bodyOnly ? e.body : e.n) * 0.5);
    // 脈動環：疊層命中的頁
    const pulsing = s.overlay && s.overlay.type !== 'none' ? s.nodes.filter(n => mapNodeVisible(n)) : [];
    const pulses = s.pulseG.selectAll('circle').data(pulsing, n => n.id);
    pulses.exit().remove();
    pulses.enter().append('circle').attr('class', 'map__pulse').attr('fill', 'none').attr('stroke', ochre).attr('stroke-width', 1.2)
      .each(function (n) {
        const r = mapRadius(n, s.size);
        s.d3.select(this).append('animate').attr('attributeName', 'r').attr('values', `${r + 2};${r + 14}`).attr('dur', '1.8s').attr('repeatCount', 'indefinite');
        s.d3.select(this).append('animate').attr('attributeName', 'stroke-opacity').attr('values', '0.8;0').attr('dur', '1.8s').attr('repeatCount', 'indefinite');
      })
      .merge(pulses).attr('cx', n => n.x).attr('cy', n => n.y).attr('stroke', ochre);
    mapLabelVisibility();
    const hint = $('#map-hint');
    if (hint) hint.textContent = s.pathFrom ? `連連看：已選「${s.pathFrom.name}」，再點另一顆星` : '拖曳平移、滾輪或雙指縮放；點一顆星看它連到哪';
  }

  function mapLabelVisibility() {
    const s = mapState; if (!s || !s.labelG) return;
    const focus = s.selected || s.hovered;
    const nb = focus ? (s.neighbors.get(focus.id) || new Set()) : null;
    const pathSet = s.path ? new Set(s.path) : null;
    const k = s.k || 1;
    const threshold = s.isMobile ? 13 : 8.5;   // 未放大時只標樞紐，避免手機字疊成一團
    const overlayOn = s.overlay && s.overlay.type !== 'none';
    s.labelG.selectAll('text')
      .attr('font-size', Math.max(9, 11 / Math.sqrt(k)))
      .attr('opacity', n => {
        if (!mapNodeVisible(n)) return 0;
        if (pathSet) return pathSet.has(n.id) ? 1 : 0;
        if (focus) return (n.id === focus.id || nb.has(n.id)) ? 1 : 0;
        if (s.query || overlayOn) return 1;
        return (mapRadius(n, s.size) >= threshold || k >= 1.6) ? 0.85 : 0;
      });
  }

  function mapHover(n) { mapState.hovered = n; mapRestyle(); }

  function mapCenterOn(n, minK) {
    const s = mapState; if (n.x == null) return;
    const k = Math.max(s.k, minK || 1.2);
    const t = s.d3.zoomIdentity.translate(s.W / 2 - n.x * k, s.H / 2 - n.y * k).scale(k);
    s.svg.transition().duration(450).call(s.zoom.transform, t);
  }

  function mapSelect(n, center) {
    const s = mapState; s.selected = n; s.hovered = null; s.path = null; s.pathFrom = null;
    const panel = $('#map-panel');
    if (!n) { panel.hidden = true; mapRestyle(); return; }
    const inbound = s.edges.filter(e => e.target.id === n.id).map(e => ({ n: e.source, c: s.bodyOnly ? e.body : e.n })).sort((a, b) => b.c - a.c);
    const outbound = s.edges.filter(e => e.source.id === n.id).map(e => ({ n: e.target, c: s.bodyOnly ? e.body : e.n })).sort((a, b) => b.c - a.c);
    const li = arr => arr.length ? arr.slice(0, 12).map(x => `<li><button class="map__panel-link" data-map-go="${esc(x.n.id)}">${esc(x.n.name)}</button><span class="map__panel-count">${x.c}</span></li>`).join('') + (arr.length > 12 ? `<li class="map__panel-more">…還有 ${arr.length - 12} 頁</li>` : '') : '<li class="map__panel-more">—</li>';
    const age = n.daysSinceNews == null ? '無新聞日期' : n.daysSinceNews === 0 ? '今天有新聞' : `${n.daysSinceNews} 天前有新聞`;
    const mixHtml = mapDomainMix(n.id, s.edges, s.byId);
    const topSrc = Object.entries(n.sources || {}).sort((a, b) => b[1] - a[1]).slice(0, 3)
      .map(([k, v]) => `${esc((s.sourcesMeta.find(m => m.slug === k) || {}).name || k)} ${v}`).join(' · ');
    panel.innerHTML = `
      <button class="map__panel-close" aria-label="關閉">×</button>
      <div class="map__panel-kicker">${esc(n.domain || '根層頁')}${n.pageType === 'entity' ? ' · 實體' : n.pageType === 'topic' ? ' · 議題' : ''}</div>
      <div class="map__panel-title">${esc(n.name)}</div>
      <div class="map__panel-meta">${age} · 被引用 ${n.inBody} 頁 · ${n.lines} 行</div>
      ${topSrc ? `<div class="map__panel-meta">餵養來源：${topSrc}</div>` : ''}
      ${mixHtml ? `<div class="map__panel-h">關聯領域</div>${mixHtml}` : ''}
      <div class="map__panel-actions">
        ${mapOpenable(n) ? `<button class="map__panel-open" data-map-open="${esc(n.id)}" data-map-type="${esc(n.pageType)}">開啟頁面 →</button>` : ''}
        <button class="map__panel-ghost" data-map-path="1">連到另一頁…</button>
        <button class="map__panel-ghost" data-map-walk="1">隨機走一步</button>
      </div>
      <div class="map__panel-h">誰引用它（${inbound.length}）</div><ul class="map__panel-list">${li(inbound)}</ul>
      <div class="map__panel-h">它引用誰（${outbound.length}）</div><ul class="map__panel-list">${li(outbound)}</ul>`;
    panel.hidden = false;
    panel.querySelector('.map__panel-close').addEventListener('click', () => mapSelect(null));
    panel.querySelectorAll('[data-map-go]').forEach(b => b.addEventListener('click', () => mapSelect(s.byId.get(b.dataset.mapGo), true)));
    const openBtn = panel.querySelector('[data-map-open]');
    if (openBtn) openBtn.addEventListener('click', () => openWikiPage(openBtn.dataset.mapOpen, openBtn.dataset.mapType));
    panel.querySelector('[data-map-path]').addEventListener('click', () => { s.pathFrom = n; mapRestyle(); });
    panel.querySelector('[data-map-walk]').addEventListener('click', () => mapRandomStep());
    if (center) mapCenterOn(n);
    mapRestyle();
  }

  // 兩點連連看：BFS 最短引用鏈（依目前可見邊，無向）
  function mapShortestPath(a, b) {
    const s = mapState; if (a === b) return [a];
    const prev = new Map([[a, null]]); const q = [a];
    while (q.length) {
      const cur = q.shift();
      for (const nx of (s.neighbors.get(cur) || [])) {
        if (prev.has(nx)) continue;
        prev.set(nx, cur);
        if (nx === b) { const out = [b]; let c = b; while ((c = prev.get(c)) != null) out.unshift(c); return out; }
        q.push(nx);
      }
    }
    return null;
  }
  function mapFinishPath(target) {
    const s = mapState; const from = s.pathFrom; s.pathFrom = null;
    const path = mapShortestPath(from.id, target.id);
    const panel = $('#map-panel');
    s.selected = null; s.path = path;
    const names = path ? path.map(id => s.byId.get(id)) : [];
    panel.innerHTML = `
      <button class="map__panel-close" aria-label="關閉">×</button>
      <div class="map__panel-kicker">連連看</div>
      <div class="map__panel-title">${esc(from.name)} → ${esc(target.name)}</div>
      ${path ? `<div class="map__panel-meta">${path.length - 1} 步引用鏈</div><ol class="map__panel-chain">${names.map(n => `<li><button class="map__panel-link" data-map-go="${esc(n.id)}">${esc(n.name)}</button></li>`).join('')}</ol>`
             : `<div class="map__panel-meta">在目前的連結範圍內找不到路徑。試著關掉「只看正文引用」。</div>`}`;
    panel.hidden = false;
    panel.querySelector('.map__panel-close').addEventListener('click', () => mapSelect(null));
    panel.querySelectorAll('[data-map-go]').forEach(b => b.addEventListener('click', () => mapSelect(s.byId.get(b.dataset.mapGo), true)));
    mapRestyle();
  }

  // 隨機漫步：從目前選中的頁沿一條邊走；沒選中就隨機挑一顆可見的星
  function mapRandomStep() {
    const s = mapState; if (!s) return;
    let next;
    if (s.selected) {
      const nb = [...(s.neighbors.get(s.selected.id) || [])].map(id => s.byId.get(id)).filter(mapNodeVisible);
      next = nb.length ? nb[Math.floor(Math.random() * nb.length)] : null;
    }
    if (!next) { const pool = s.nodes.filter(mapNodeVisible); next = pool[Math.floor(Math.random() * pool.length)]; }
    if (next) mapSelect(next, true);
  }

  // 從日報／詳頁進地圖：{select:id} 或 {ids:[...], label}
  function mapApplyRequest(req) {
    const s = mapState; if (!s || !s.nodeG) { mapState = mapState || {}; mapState.pendingSelect = req; return; }
    if (req.ids) {
      s.overlay = { type: 'set', ids: new Set(req.ids), label: req.label };
      const ov = $('#map-overlay'); if (ov) ov.value = 'none';
      s.selected = null; $('#map-panel').hidden = true;
      mapUpdateSub(); mapRestyle();
      const first = s.byId.get(req.ids[0]); if (first) mapCenterOn(first, 1);
    } else if (req.select) {
      const n = s.byId.get(req.select); if (n) mapSelect(n, true);
    }
  }
  window.openMapAt = function (id) {
    switchView('map', document.querySelector('[data-view=map]'));
    pnetSetMode('star');
    if (mapState && mapState.nodeG) setTimeout(() => mapApplyRequest({ select: id }), 50);
    else { mapState = mapState || {}; mapState.pendingSelect = { select: id }; }
  };
  window.openMapSet = function (ids, label) {
    switchView('map', document.querySelector('[data-view=map]'));
    pnetSetMode('star');
    if (mapState && mapState.nodeG) setTimeout(() => mapApplyRequest({ ids, label }), 50);
    else { mapState = mapState || {}; mapState.pendingSelect = { ids, label }; }
  };

  // ── 地圖：人物關係網（F4）─────────────────────────────────────────────────
  // 自寫力導向（不用 d3）。窗格寬 0（隱藏／尚未排版）時不建圖，等 ResizeObserver／IntersectionObserver／
  // visibilitychange／輪詢任一個回報寬度 > 0 才畫；隱藏時前兩者不會觸發，所以另有常駐輪詢兜底。
  const PNET_RELS = ['創辦團隊', '治理', '現任', '前員工', '投資人', '同業', '外部觀察者'];
  const PNET_IN = new Set(['創辦團隊', '治理', '現任']);
  const PNET_FILTERS = [['all', '全部'], ['in', '這邊'], ['out', '以外']];
  let pnet = null;

  const pnetTone = n => { const i = PNET_RELS.indexOf(n.anthropicRel); return i < 0 ? 'x' : String(i); };
  const pnetIsIn = n => PNET_IN.has(n.anthropicRel);
  const pnetFinite = v => typeof v === 'number' && isFinite(v);

  function pnetSetMode(mode) {
    const people = mode === 'people';
    const star = $('#map-star'), box = $('#map-people');
    if (!star || !box) return;
    star.hidden = people; box.hidden = !people;
    const sub = $('#map-sub'); if (sub) sub.hidden = people;   // 星圖專用說明；人物關係網有自己的導言
    $$('#map-modes [data-map-mode]').forEach(b => {
      const on = b.dataset.mapMode === mode;
      b.classList.toggle('domain-chip--active', on); b.setAttribute('aria-pressed', String(on));
    });
    if (people) pnetOpen();
  }
  document.addEventListener('click', ev => {
    const b = ev.target.closest && ev.target.closest('#map-modes [data-map-mode]');
    if (b) pnetSetMode(b.dataset.mapMode);
  });

  async function pnetOpen() {
    if (pnet && pnet.host) { pnetSync(); return; }
    if (pnet && pnet.loading) return;
    const box = $('#map-people');
    pnet = { loading: true };
    box.innerHTML = '<div class="map__loading">載入人物關係網…</div>';
    let data;
    try { data = await loadGraph(); } catch (e) {
      pnet = null; box.innerHTML = `<div class="map__loading">人物關係網暫時無法載入（${esc(e.message)}）。</div>`; return;
    }
    // 節點：人物（有 anthropicRel 欄位、非 archive 子頁）；議題：至少連到 2 位人物者
    const all = new Map(data.nodes.map(n => [n.id, n]));
    const bySlug = new Map(data.nodes.map(n => [n.slug, n.id]));
    const root = id => { const n = all.get(id); return n && n.parent && bySlug.has(n.parent) ? bySlug.get(n.parent) : id; };   // parent 是母頁 slug，不是 id
    const people = data.nodes.filter(n => 'anthropicRel' in n && !n.parent);
    const nodes = people.map(p => ({ id: p.id, kind: 'p', p, name: p.name, r: 5 + Math.sqrt(p.inBody || 0) * 1.7 }));
    const NI = Object.fromEntries(nodes.map(n => [n.id, n]));
    const pw = new Map(), pt = new Map();
    data.edges.forEach(e => {
      if (!(e.body > 0)) return;
      const s = root(e.s), d = root(e.d), sn = all.get(s), dn = all.get(d);
      if (!sn || !dn || s === d) return;
      if (NI[s] && NI[d]) { const k = s < d ? s + '|' + d : d + '|' + s; pw.set(k, (pw.get(k) || 0) + e.body); }
      else if (NI[s] && dn.pageType === 'topic') { const k = s + '|' + d; pt.set(k, (pt.get(k) || 0) + e.body); }
      else if (NI[d] && sn.pageType === 'topic') { const k = d + '|' + s; pt.set(k, (pt.get(k) || 0) + e.body); }
    });
    const tcount = new Map();
    [...pt.keys()].forEach(k => { const t = k.split('|')[1]; tcount.set(t, (tcount.get(t) || 0) + 1); });
    const topics = [...tcount.entries()].filter(([, c]) => c >= 2).map(([id]) => {
      const t = all.get(id); return { id: 't:' + id, tid: id, kind: 't', name: t.name, r: 7 };
    });
    topics.forEach(t => { NI[t.id] = t; });
    const allNodes = nodes.concat(topics);
    const edges = [];
    pw.forEach((w, k) => { const [a, b] = k.split('|'); edges.push({ a: NI[a], b: NI[b], w, kind: 'pp' }); });
    pt.forEach((w, k) => { const [a, t] = k.split('|'); if (NI['t:' + t]) edges.push({ a: NI[a], b: NI['t:' + t], w, kind: 'pt' }); });
    const adj = new Map(allNodes.map(n => [n, new Set()]));
    edges.forEach(e => { adj.get(e.a).add(e.b); adj.get(e.b).add(e.a); });
    const big = new Set([...nodes].sort((a, b) => (b.p.inBody || 0) - (a.p.inBody || 0)).slice(0, 10).map(n => n.id));
    const big6 = new Set([...big].slice(0, 6));

    Object.assign(pnet, { loading: false, nodes: allNodes, NI, edges, adj, big, big6, showTopics: false, filt: 'all', focus: null,
                          W: 0, H: 0, laid: false, svg: null });
    pnetBuildShell(box);
    pnetStartWatch();
    pnetSync();
  }

  function pnetBuildShell(box) {
    const dot = (cls, t) => `<span class="pnet__lg"><i class="pnet__dot pnet-t--${cls}"></i>${esc(t)}</span>`;
    box.innerHTML = `
      <p class="pnet__lead">點一個人，會亮出跟他互相引用的人；拖曳可以把節點拉開，點空白處取消選取。</p>
      <div class="pnet__bar">
        <div class="pnet__chips" id="pnet-filters" role="group" aria-label="篩選人物（這邊＝創辦團隊、治理、現任）">
          ${PNET_FILTERS.map(([k, t]) => `<button type="button" class="pnet-chip" data-pnet-f="${k}">${t}</button>`).join('')}
          <button type="button" class="pnet-chip" data-pnet-f="topics">顯示議題</button>
          <button type="button" class="pnet-chip pnet-chip--ghost" id="pnet-relayout">重新排列</button>
        </div>
      </div>
      <div class="pnet__legend" aria-label="圖例">
        <span class="pnet__lg-group"><b>Anthropic 這邊</b>${PNET_RELS.slice(0, 3).map((r, i) => dot(i, r)).join('')}</span>
        <span class="pnet__lg-group"><b>以外</b>${PNET_RELS.slice(3).map((r, i) => dot(i + 3, r)).join('')}${dot('x', '未分類')}</span>
        <span class="pnet__lg"><i class="pnet__dot pnet__dot--topic"></i>議題</span>
        <span class="pnet__lg">圓大小＝被正文引用頁數</span>
      </div>
      <div class="pnet__stage">
        <div class="pnet__canvas" id="pnet-canvas"></div>
        <aside class="pnet__sheet" id="pnet-sheet" hidden></aside>
      </div>
      <p class="pnet__hint" id="pnet-hint" aria-live="polite"></p>`;
    pnet.host = $('#pnet-canvas');
    const fEl = $('#pnet-filters');
    fEl.addEventListener('click', ev => {
      const c = ev.target.closest('[data-pnet-f]'); if (!c) return;
      if (c.dataset.pnetF === 'topics') pnetSetTopics(!pnet.showTopics);
      else pnet.filt = c.dataset.pnetF;
      pnetSyncChips(); pnetPaint();
    });
    $('#pnet-relayout').addEventListener('click', () => {
      pnet.nodes.forEach(n => { n.fixed = false; });
      if (pnet.W > 0 && pnet.H > 0) { pnetSeed(); pnetSettle(); pnetPaint(); }
    });
    $('#pnet-sheet').addEventListener('click', ev => {
      const go = ev.target.closest('[data-pnet-go]');
      if (go) { const n = pnet.NI[go.dataset.pnetGo]; if (n) pnetSelect(n); return; }
      const tp = ev.target.closest('[data-pnet-topic]');
      if (tp) { pnetSetTopics(true); pnetSyncChips(); const n = pnet.NI['t:' + tp.dataset.pnetTopic]; if (n) pnetSelect(n); return; }
      const op = ev.target.closest('[data-pnet-open]');
      if (op) { openWikiPage(op.dataset.pnetOpen, op.dataset.pnetType || 'entity'); return; }
      if (ev.target.closest('.pnet__sheet-close')) { pnet.focus = null; pnetCloseSheet(); pnetPaint(); }
    });
    pnetSyncChips();
  }
  function pnetSyncChips() {
    $$('#pnet-filters [data-pnet-f]').forEach(c => {
      const k = c.dataset.pnetF;
      c.setAttribute('aria-pressed', String(k === 'topics' ? pnet.showTopics : k === pnet.filt));
    });
  }
  function pnetSetTopics(on) {
    pnet.showTopics = on;
    if (!on && pnet.focus && pnet.focus.kind === 't') { pnet.focus = null; pnetCloseSheet(); }
    pnet.nodes.forEach(n => { n.fixed = false; });
    if (pnet.W > 0 && pnet.H > 0) pnetSettle(160);
  }
  function pnetCloseSheet() { const s = $('#pnet-sheet'); if (s) { s.hidden = true; s.innerHTML = ''; } }

  // 寬度監看：ResizeObserver（可見時）＋IntersectionObserver＋visibilitychange＋resize＋常駐輪詢
  function pnetStartWatch() {
    const sync = () => pnetSync();
    if (window.ResizeObserver) new ResizeObserver(sync).observe(pnet.host);
    if (window.IntersectionObserver) new IntersectionObserver(sync).observe(pnet.host);
    document.addEventListener('visibilitychange', sync);
    addEventListener('resize', () => { clearTimeout(pnet._rt); pnet._rt = setTimeout(sync, 120); });
    pnet.timer = setInterval(sync, 500);   // 常駐輪詢：只讀一次 clientWidth；RO 在隱藏／被節流時不會回報
  }
  function pnetSync() {
    const P = pnet; if (!P || !P.host || !P.nodes) return;
    const w = Math.floor(P.host.clientWidth);
    if (!(w > 0)) return;                       // 隱藏中：不畫，等下一次回報
    if (P.svg && w === P.W) return;
    const ow = P.W, oh = P.H;
    P.W = w; P.H = w < 600 ? Math.round(w * 1.3) : 560;
    if (!P.laid || !(ow > 0) || !(oh > 0)) { pnetSeed(); pnetSettle(); P.laid = true; }
    else P.nodes.forEach(n => { n.x *= P.W / ow; n.y *= P.H / oh; });
    pnetSanitize();
    P.host.innerHTML = `<svg viewBox="0 0 ${P.W} ${P.H}" width="${P.W}" height="${P.H}" role="img" aria-label="人物關係網"><g id="pnet-eg"></g><g id="pnet-ng"></g></svg>`;
    P.svg = P.host.querySelector('svg');
    pnetBind();
    pnetPaint();
  }
  // 任何非有限數值（NaN／Infinity）一律重排，不讓壞座標進 DOM
  function pnetSanitize() {
    const P = pnet;
    if (P.nodes.every(n => pnetFinite(n.x) && pnetFinite(n.y))) return;
    pnetSeed(); pnetSettle();
    P.nodes.forEach(n => { if (!pnetFinite(n.x) || !pnetFinite(n.y)) { n.x = P.W / 2; n.y = P.H / 2; } });
  }

  function pnetSeed() {
    const { W, H } = pnet;
    pnet.nodes.forEach((n, i) => {
      const a = i * 2.39996, rr = 40 + (i % 9) * 14, inside = n.kind === 'p' && pnetIsIn(n.p);
      const cx = n.kind === 't' ? W / 2 : inside ? W * .35 : W * .65;
      const cy = n.kind === 't' ? H / 2 : inside ? H * .4 : H * .6;
      n.x = cx + Math.cos(a) * rr; n.y = cy + Math.sin(a) * rr; n.vx = n.vy = 0; n.fixed = false;
    });
  }
  const pnetActive = n => n.kind === 'p' || pnet.showTopics;
  function pnetTick(alpha) {
    const { W, H, edges } = pnet, A = pnet.nodes.filter(pnetActive);
    for (let i = 0; i < A.length; i++) for (let j = i + 1; j < A.length; j++) {
      const a = A[i], b = A[j]; let dx = b.x - a.x, dy = b.y - a.y; const d2 = dx * dx + dy * dy + .01;
      const f = 2400 * alpha / d2, d = Math.sqrt(d2); dx /= d; dy /= d;
      a.vx -= dx * f; a.vy -= dy * f; b.vx += dx * f; b.vy += dy * f;
    }
    edges.forEach(e => {
      if (!pnetActive(e.a) || !pnetActive(e.b)) return;
      const L = e.kind === 'pp' ? 62 : 86, k = (e.kind === 'pp' ? .05 : .025) * Math.min(e.w, 3);
      let dx = e.b.x - e.a.x, dy = e.b.y - e.a.y; const d = Math.sqrt(dx * dx + dy * dy) || 1, f = (d - L) * k * alpha;
      dx /= d; dy /= d; e.a.vx += dx * f; e.a.vy += dy * f; e.b.vx -= dx * f; e.b.vy -= dy * f;
    });
    A.forEach(n => {
      n.vx += (W / 2 - n.x) * .006 * alpha; n.vy += (H / 2 - n.y) * .006 * alpha;
      if (n.fixed) { n.vx = n.vy = 0; return; }
      n.x += n.vx; n.y += n.vy; n.vx *= .55; n.vy *= .55;
      n.x = Math.max(n.r + 4, Math.min(W - n.r - 4, n.x)); n.y = Math.max(n.r + 4, Math.min(H - n.r - 4, n.y));
    });
  }
  function pnetSettle(k = 360) {
    if (!(pnet.W > 0 && pnet.H > 0)) return;
    for (let i = 0; i < k; i++) pnetTick(1 - i / k * .9);
    pnetFit();
  }
  // 收斂後等比放大到填滿畫布（留 26px 給標籤）
  function pnetFit() {
    const { W, H } = pnet, A = pnet.nodes.filter(pnetActive); if (!A.length) return;
    const pad = 26;
    const x0 = Math.min(...A.map(n => n.x - n.r)), x1 = Math.max(...A.map(n => n.x + n.r));
    const y0 = Math.min(...A.map(n => n.y - n.r)), y1 = Math.max(...A.map(n => n.y + n.r));
    const k = Math.min((W - 2 * pad) / ((x1 - x0) || 1), (H - 2 * pad) / ((y1 - y0) || 1));
    if (!pnetFinite(k) || k <= 0) return;
    const ox = (W - (x1 - x0) * k) / 2, oy = (H - (y1 - y0) * k) / 2;
    A.forEach(n => { n.x = ox + (n.x - x0) * k; n.y = oy + (n.y - y0) * k; });
  }

  function pnetOk(n) {
    if (n.kind === 't' || pnet.filt === 'all') return true;
    return (pnet.filt === 'in') === pnetIsIn(n.p);
  }
  function pnetPaint() {
    const P = pnet; if (!P || !P.svg) return;
    const { focus, adj, W } = P, nb = focus ? adj.get(focus) : null;
    const f1 = v => (pnetFinite(v) ? v : 0).toFixed(1);
    P.svg.querySelector('#pnet-eg').innerHTML = P.edges.filter(e => pnetActive(e.a) && pnetActive(e.b)).map(e => {
      const hi = focus && (e.a === focus || e.b === focus);
      const dim = (focus && !hi) || !pnetOk(e.a) || !pnetOk(e.b);
      return `<line class="pnet-e${e.kind === 'pt' ? ' pnet-e--pt' : ''}${hi ? ' pnet-e--hi' : ''}" style="${dim ? 'opacity:.15' : ''}${e.kind === 'pp' && !hi ? `;stroke-width:${(Math.min(e.w, 3) * .8).toFixed(1)}` : ''}" x1="${f1(e.a.x)}" y1="${f1(e.a.y)}" x2="${f1(e.b.x)}" y2="${f1(e.b.y)}"/>`;
    }).join('');
    P.svg.querySelector('#pnet-ng').innerHTML = P.nodes.filter(pnetActive).map(n => {
      const isF = n === focus, isN = nb && nb.has(n);
      const cls = ['pnet-n', n.kind === 't' ? 'pnet-n--topic' : `pnet-t--${pnetTone(n.p)}`, isF ? 'pnet-n--focus' : '',
        focus && !isF && !isN ? 'pnet-n--dim' : '', !pnetOk(n) ? 'pnet-n--off' : ''].filter(Boolean).join(' ');
      const shape = n.kind === 't'
        ? `<rect x="${f1(n.x - n.r)}" y="${f1(n.y - n.r)}" width="${n.r * 2}" height="${n.r * 2}"/>`
        : `<circle cx="${f1(n.x)}" cy="${f1(n.y)}" r="${n.r.toFixed(1)}"/>`;
      const showL = isF || isN || (!focus && (n.kind === 'p' && ((W < 600 ? P.big6 : P.big).has(n.id) || W >= 720)));
      const nm = n.name.length > 12 ? n.name.slice(0, 11) + '…' : n.name;
      const lw = [...nm].reduce((t, c) => t + (c.charCodeAt(0) > 255 ? 13 : 7.2), 0);   // 估標籤寬，放不下右側就改放左側
      const right = n.x + n.r + 4 + lw <= W - 4 || n.x - n.r - 4 - lw < 4;
      return `<g class="${cls}" data-id="${esc(n.id)}">${shape}${showL ? `<text x="${f1(n.x + (right ? n.r + 4 : -n.r - 4))}" y="${f1(n.y + 4)}" text-anchor="${right ? 'start' : 'end'}">${esc(nm)}</text>` : ''}</g>`;
    }).join('');
    const hint = $('#pnet-hint');
    if (hint) hint.textContent = focus
      ? `${focus.name}：連到 ${[...adj.get(focus)].filter(pnetActive).length} 個${P.showTopics ? '節點' : '人'}`
      : '點一個節點看他的連結；較大的節點才顯示名字，其他點選後顯示。';
  }

  function pnetBind() {
    const P = pnet, svg = P.svg;
    let drag = null, moved = false, sx = 0, sy = 0;
    const pt = e => {
      const r = svg.getBoundingClientRect(); if (!(r.width > 0 && r.height > 0)) return [sx, sy];
      return [(e.clientX - r.left) * P.W / r.width, (e.clientY - r.top) * P.H / r.height];
    };
    svg.addEventListener('pointerdown', e => {
      const g = e.target.closest('.pnet-n'); [sx, sy] = pt(e); moved = false;
      if (g && P.NI[g.dataset.id]) { drag = P.NI[g.dataset.id]; try { svg.setPointerCapture(e.pointerId); } catch (_) {} e.preventDefault(); }
    });
    svg.addEventListener('pointermove', e => {
      if (!drag) return; const [x, y] = pt(e);
      if (!moved && Math.hypot(x - sx, y - sy) < 5) return;
      moved = true; drag.fixed = true; drag.x = x; drag.y = y;
      for (let i = 0; i < 3; i++) pnetTick(.25);
      pnetPaint();
    });
    svg.addEventListener('pointerup', e => {
      if (drag && !moved) pnetSelect(drag);
      else if (!drag) { const [x, y] = pt(e); if (Math.hypot(x - sx, y - sy) < 5) { P.focus = null; pnetCloseSheet(); pnetPaint(); } }
      drag = null;
    });
    svg.addEventListener('pointercancel', () => { drag = null; });
  }

  function pnetSelect(n) {
    const P = pnet; P.focus = n; pnetPaint();
    const sheet = $('#pnet-sheet'); if (!sheet) return;
    const nbs = [...P.adj.get(n)];
    const wOf = m => (P.edges.find(e => (e.a === n && e.b === m) || (e.b === n && e.a === m)) || {}).w || 1;
    const close = '<button type="button" class="pnet__sheet-close" aria-label="關閉">×</button>';
    let html;
    if (n.kind === 'p') {
      const ppl = nbs.filter(m => m.kind === 'p').map(m => ({ m, w: wOf(m) })).sort((a, b) => b.w - a.w);
      const tps = nbs.filter(m => m.kind === 't');
      const meta = [n.p.anthropicRel || '未分類', n.p.func].filter(Boolean).join(' · ');
      html = `${close}<div class="pnet__sheet-kicker">${esc(meta)}</div>
        <h3 class="pnet__sheet-title">${esc(n.name)}</h3>
        ${n.p.identity ? `<p class="pnet__sheet-id">${esc(n.p.identity)}</p>` : ''}
        <div class="pnet__sheet-h">互相引用的人（${ppl.length}）</div>
        <ul class="pnet__sheet-list">${ppl.map(({ m, w }) => `<li><button type="button" class="pnet__link" data-pnet-go="${esc(m.id)}">${esc(m.name)}</button><span class="pnet__sheet-note">${esc(m.p.anthropicRel || '未分類')} · ${w} 次</span></li>`).join('') || '<li class="pnet__sheet-note">沒有直接連到其他人物</li>'}</ul>
        ${tps.length ? `<div class="pnet__sheet-h">所屬議題</div><ul class="pnet__sheet-list">${tps.map(m => `<li><button type="button" class="pnet__link" data-pnet-topic="${esc(m.tid)}">${esc(m.name)}</button></li>`).join('')}</ul>` : ''}
        <button type="button" class="pnet__open" data-pnet-open="${esc(n.id)}" data-pnet-type="entity">進人物頁 →</button>`;
    } else {
      html = `${close}<div class="pnet__sheet-kicker">議題 · ${nbs.length} 位人物</div>
        <h3 class="pnet__sheet-title">${esc(n.name)}</h3>
        <ul class="pnet__sheet-list">${nbs.map(m => `<li><button type="button" class="pnet__link" data-pnet-go="${esc(m.id)}">${esc(m.name)}</button><span class="pnet__sheet-note">${esc(m.p.anthropicRel || '未分類')}</span></li>`).join('')}</ul>
        <button type="button" class="pnet__open" data-pnet-open="${esc(n.tid)}" data-pnet-type="topic">進議題頁 →</button>`;
    }
    sheet.innerHTML = html; sheet.hidden = false; sheet.scrollTop = 0;
    sheet.classList.toggle('pnet__sheet--l', n.x >= P.W / 2);   // 桌機抽屜讓開被選節點所在的半邊
    if (!window.matchMedia('(min-width: 720px)').matches) sheet.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }

  // ── 人物詳頁（F3）：標頭三欄＋以本人為中心的關聯圖 ───────────────────────────────
  // 人物頁判定：build 端只給人物頁 anthropicRel 這個 key（值可為 null）；有 parent 的是併回殼／封存子頁，不算。
  const PP_REL_ORDER = ['創辦團隊', '治理', '現任', '前員工', '投資人', '同業', '外部觀察者'];
  const PP_REL_LONG = { '創辦團隊': 'Anthropic 創辦團隊', '治理': 'Anthropic 治理層', '現任': 'Anthropic 現任', '前員工': 'Anthropic 前員工', '投資人': 'Anthropic 投資人', '同業': '同業（其他 AI 公司）', '外部觀察者': '外部觀察者' };
  const PP_REL_SHORT = { '創辦團隊': '創辦', '治理': '治理', '現任': '現任', '前員工': '前員工', '投資人': '投資人', '同業': '同業', '外部觀察者': '外部' };
  const ppRelRank = r => { const i = PP_REL_ORDER.indexOf(r); return i < 0 ? 99 : i; };
  const ppRelLong = r => (r ? (PP_REL_LONG[r] || r) : '');
  const ppRelShort = r => (r ? (PP_REL_SHORT[r] || r) : '未分類');
  function isPersonPage(item) {
    return !!item && Object.prototype.hasOwnProperty.call(item, 'anthropicRel') && !item.parent;
  }
  const ppIsPerson = n => !!n && Object.prototype.hasOwnProperty.call(n, 'anthropicRel') && !n.parent;

  // 標頭：名字下方三欄（身分／與 Anthropic／職能）＋一句為何追蹤；任一欄 null 就不顯示該欄
  // 頁頂動態之後的「他牽動哪些事」：資料＝本頁「相關議題」段（build_web.py parse_person_affects）
  function personAffectsHtml(list) {
    const row = a => `<li><span class="paff__n">${a.links.map(l =>
      `<a href="${esc(routeHash(l.anchor ? { view: 'page', id: l.id, anchor: l.anchor } : { view: 'page', id: l.id }))}">${esc(l.name)}</a>`).join('、')}</span>${a.why ? `<span class="paff__w">${esc(a.why)}</span>` : ''}</li>`;
    return `<section class="paff" aria-label="牽動哪些事"><div class="wkids__h">牽動哪些事<small>${list.length} 件，點進去看那件事</small></div><ul>${list.map(row).join('')}</ul></section>`;
  }
  // 頁頂動態＝第一個 h2 之前、首行是「粗體標題＋（日期）」的引用區塊。
  // 「🔎 查無官方（標 …）」與正文裡的引用都不是；找不到就回 null。
  function personCallout(body) {
    for (const el of body.children) {
      if (el.tagName === 'H2') break;
      if (el.tagName !== 'BLOCKQUOTE') continue;
      const b = el.querySelector('p') && el.querySelector('p').firstChild;
      if (b && b.nodeName === 'STRONG' && /^\s*（(?!標)[^）]{0,12}\d{4}-\d{2}/.test(b.nextSibling ? b.nextSibling.textContent : '')) return el;
    }
    return null;
  }
  function enhancePersonAffects(body, list) {
    if (!body || !(list || []).length) return;
    const callout = personCallout(body);
    if (callout) callout.insertAdjacentHTML('afterend', personAffectsHtml(list));
    else body.insertAdjacentHTML('afterbegin', personAffectsHtml(list));
  }

  function personHeadHtml(item) {
    const rows = [];
    if (item.identity) {
      const auto = item.identitySource === 'index' ? '<span class="pp-fields__auto">自動擷取</span>' : '';
      rows.push(['身分', `<span class="pp-fields__v pp-fields__v--id">${esc(item.identity)}${auto}</span>`, 'id']);
    }
    if (item.anthropicRel) rows.push(['與 Anthropic', `<span class="pp-fields__v">${esc(ppRelLong(item.anthropicRel))}</span>`, 'rel']);
    if (item.func) rows.push(['職能', `<span class="pp-fields__v">${esc(item.func)}</span>`, 'func']);
    if (item.why) rows.push(['為何追蹤', `<span class="pp-fields__v pp-fields__v--why">${esc(item.why)}</span>`, 'why']);
    // 列上的 --id／--rel／--func／--why 給手機版壓行用（design.css「手機 wiki 頁標頭」）
    const fields = rows.length
      ? `<div class="pp-fields">${rows.map(r => `<div class="pp-fields__row pp-fields__row--${r[2]}"><span class="pp-fields__k">${r[0]}</span>${r[1]}</div>`).join('')}</div>`
      : '';
    const meta = [];
    if (item.firstSeen)   meta.push(`<span>首次出現<b>${esc(item.firstSeen)}</b></span>`);
    // 整理日會因為改錯字而前進，單獨印會讓舊聞看起來像近況：先印這個人最近一件事的日期（eventDate，不是頁頂那句的日期）
    const act = item.personLatest ? ['最後動態', item.personLatest.eventDate || item.personLatest.date] : item.lastNewsUpdate ? ['最後新聞', item.lastNewsUpdate.slice(0, 10)] : null;
    if (act) meta.push(`<span>${act[0]}<b>${esc(act[1])}</b></span>`);
    if (item.lastUpdated) meta.push(`<span>整理於<b>${esc(item.lastUpdated.slice(0, 10))}</b></span>`);
    return fields + (meta.length ? `<div class="pp-meta">${meta.join('')}</div>` : '');
  }

  // graph.json 鄰接索引（只建一次）：body 邊數按無向配對加總
  function ppIndex(data) {
    if (data._pp) return data._pp;
    const N = new Map(data.nodes.map(n => [n.id, n])), nb = new Map(), body = new Map();
    const add = (a, b) => { if (!nb.has(a)) nb.set(a, new Set()); nb.get(a).add(b); };
    data.edges.forEach(e => {
      if (!N.has(e.s) || !N.has(e.d)) return;
      add(e.s, e.d); add(e.d, e.s);
      const k = e.s < e.d ? e.s + '|' + e.d : e.d + '|' + e.s;
      body.set(k, (body.get(k) || 0) + (e.body || 0));
    });
    const visible = id => { const n = N.get(id); return !!n && !n.parent && !id.startsWith('news'); };
    data._pp = { N, nb, body, visible };
    return data._pp;
  }
  // 一跳鄰居：人物（互相引用 N 處／都談到 X）＋非人物議題（只做圖下標籤）
  function ppNeighbors(ix, p) {
    const people = [], chips = [];
    const mine = ix.nb.get(p) || new Set();
    [...mine].sort().forEach(q => {
      if (q === p || !ix.visible(q)) return;
      const nq = ix.N.get(q);
      if (ppIsPerson(nq)) {
        const common = [...mine].filter(x => (ix.nb.get(q) || new Set()).has(x) && ix.visible(x));
        const spec = (a, b) => (ix.N.get(a).inBody || 0) - (ix.N.get(b).inBody || 0);   // 最具體的（被引用少的）先列，不列樞紐
        const shared = common.filter(x => !ppIsPerson(ix.N.get(x)) && !['overview', 'log', 'index'].includes(x)).sort(spec).slice(0, 3).map(x => ix.N.get(x).name);
        const sharedP = common.filter(x => ppIsPerson(ix.N.get(x))).slice(0, 3).map(x => ix.N.get(x).name);
        people.push({ id: q, direct: ix.body.get(p < q ? p + '|' + q : q + '|' + p) || 0, shared, sharedP });
      } else if (!['overview', 'log', 'index'].includes(q)) {
        chips.push({ id: q, name: nq.name, pageType: nq.pageType });
      }
    });
    people.sort((a, b) => ppRelRank(ix.N.get(a.id).anthropicRel) - ppRelRank(ix.N.get(b.id).anthropicRel) || b.direct - a.direct || ix.N.get(a.id).name.localeCompare(ix.N.get(b.id).name));
    return { people, chips };
  }
  function ppReason(nb) {
    const bits = [];
    if (nb.direct) bits.push(`互相引用 ${nb.direct} 處`);
    if (nb.shared.length) bits.push(`都談到 ${nb.shared.join('、')}`);
    else if (nb.sharedP.length) bits.push(`都連到 ${nb.sharedP.join('、')}`);
    if (!bits.length) bits.push('只在「相關議題」互列');
    return bits.join(' · ');
  }
  // 字寬估算（中文 14、拉丁 7.8），名字太長時只在空白處換行，不截斷
  const ppTw = s => [...s].reduce((w, ch) => w + (/[⺀-鿿＀-￯]/.test(ch) ? 14 : 7.8), 0);
  function ppWrapName(name, avail) {
    if (ppTw(name) <= avail || !name.includes(' ')) return [name];
    const lines = []; let cur = '';
    name.split(' ').forEach(w => { const t = cur ? cur + ' ' + w : w; if (ppTw(t) <= avail || !cur) cur = t; else { lines.push(cur); cur = w; } });
    if (cur) lines.push(cur);
    return lines;
  }
  // 固定規則排位（不模擬力學、不用 d3）：依「與 Anthropic」分扇區，從正上方順時針，組間留 0.6 格空隙
  function ppSvg(ix, center, people, W) {
    const n = people.length, mobile = W < 520, N = ix.N, me = N.get(center);
    const rx = mobile ? Math.min(78, W * 0.22) : Math.min(210, W * 0.27);
    const ry = n <= 2 ? 70 : Math.min(mobile ? 175 : 150, 40 + n * (mobile ? 12 : 9));
    const H = Math.round(2 * ry + 84), cx = W / 2, cy = H / 2 + 4;
    const groups = [];
    people.forEach(nb => { const r = N.get(nb.id).anthropicRel || null; const g = groups[groups.length - 1]; if (g && g.rel === r) g.items.push(nb); else groups.push({ rel: r, items: [nb] }); });
    const GAP = groups.length > 1 ? 0.6 : 0, slots = n + GAP * groups.length, unit = 2 * Math.PI / Math.max(slots, 1);
    let a = -Math.PI / 2 - (groups.length > 1 ? GAP * unit / 2 : unit / 2) + (n === 1 ? Math.PI / 2 : 0);
    let s = `<svg class="pp-rel__svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${esc(me.name)} 的一跳人物關聯">`;
    const placed = []; let sec = '';
    const meW = ppTw(me.name) * 15 / 14 + 8;
    const boxes = [[cx - meW / 2, cy + 12, cx + meW / 2, cy + 36], [cx - 14, cy - 14, cx + 14, cy + 14]];
    groups.forEach(g => {
      const a0 = a; a += GAP * unit / 2;
      g.items.forEach(nb => { placed.push({ nb, t: a + unit / 2 }); a += unit; });
      a += GAP * unit / 2;
      if (groups.length > 1) {
        s += `<line class="pp-rel__spoke" x1="${(cx + rx * .32 * Math.cos(a0)).toFixed(1)}" y1="${(cy + ry * .32 * Math.sin(a0)).toFixed(1)}" x2="${(cx + rx * 1.12 * Math.cos(a0)).toFixed(1)}" y2="${(cy + ry * 1.12 * Math.sin(a0)).toFixed(1)}"/>`;
      }
      const mid = (a0 + a) / 2, lab = ppRelShort(g.rel);
      const sx = cx + rx * .62 * Math.cos(mid), sy = cy + ry * .62 * Math.sin(mid) + 4, bw = ppTw(lab) * 13 / 14 + 6;
      const box = [sx - bw / 2, sy - 13, sx + bw / 2, sy + 4];
      // 扇區字互撞或撞到中心名字就不畫（關係仍寫在圖下清單）
      if (n > 2 && !boxes.some(b => box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1])) {
        boxes.push(box); sec += `<text class="pp-rel__sector" x="${sx.toFixed(1)}" y="${sy.toFixed(1)}" text-anchor="middle">${esc(lab)}</text>`;
      }
    });
    placed.forEach(({ nb, t }) => {
      const x = cx + rx * Math.cos(t), y = cy + ry * Math.sin(t), w = 1 + Math.min(nb.direct, 8) * 0.45;
      s += `<line class="pp-rel__edge ${nb.direct ? '' : 'pp-rel__edge--weak'}" data-e="${esc(nb.id)}" x1="${cx}" y1="${cy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}" stroke-width="${w.toFixed(2)}"><title>${esc(ppReason(nb))}</title></line>`;
    });
    s += sec;
    placed.forEach(({ nb, t }) => {
      const p = N.get(nb.id), x = cx + rx * Math.cos(t), y = cy + ry * Math.sin(t), r = 5 + Math.min(Math.sqrt(p.inBody || 0) * 1.3, 7);
      const cs = Math.cos(t), sn = Math.sin(t);
      let anchor, lx, ly, avail;
      if (cs > 0.28) { anchor = 'start'; lx = x + r + 6; avail = W - lx - 6; }
      else if (cs < -0.28) { anchor = 'end'; lx = x - r - 6; avail = lx - 6; }
      else { anchor = 'middle'; lx = x; avail = Math.min(W - 12, 2 * Math.min(x, W - x) - 12); }
      const lines = ppWrapName(p.name, avail), lh = 17;
      if (anchor === 'middle') ly = sn < 0 ? y - r - 6 - (lines.length - 1) * lh : y + r + 15;
      else ly = y + 5 - (lines.length - 1) * lh / 2;
      s += `<g class="pp-rel__node" data-id="${esc(nb.id)}" tabindex="0" role="button" aria-label="${esc(p.name)}：${esc(ppReason(nb))}">
<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}"/>
<circle class="hit" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="20"/>
<text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="${anchor}">${lines.map((l, i) => `<tspan x="${lx.toFixed(1)}" dy="${i ? lh : 0}">${esc(l)}</tspan>`).join('')}</text>
<title>${esc(p.name)}｜${esc(ppReason(nb))}</title></g>`;
    });
    s += `<g class="pp-rel__me"><circle cx="${cx}" cy="${cy}" r="11"/><text x="${cx}" y="${cy + 30}" text-anchor="middle">${esc(me.name)}</text></g>`;
    return s + '</svg>';
  }

  // 頁底關聯（人物頁專用，排在 renderOnward「往哪去」之後）。
  // 窗格寬 0 時載入（預覽窗格隱藏）：不畫圖、不除以 0；寬度回來靠四道保險補畫——
  //   ResizeObserver(host)＋IntersectionObserver(host)＋visibilitychange，再加 300ms 輪詢兜底
  //   （隱藏時瀏覽器暫停渲染，前三者可能遲遲不觸發）。輪詢只在「首次就是 0」時跑，host 離開 DOM 即停。
  async function renderPersonRel(id, host) {
    if (!host) return;
    let data;
    try { data = await loadGraph(); } catch (e) { host.remove(); return; }
    const ix = ppIndex(data), N = ix.N, me = N.get(id);
    if (!me) { host.remove(); return; }
    host.classList.add('pp-rel');
    const st = { stack: [id], lastW: -1, timer: 0 };
    const nbOf = c => ppNeighbors(ix, c);
    const recs = (me.alsoSee || []).map(r => ({ r, n: N.get(r.id) })).filter(x => x.n && x.n.name);
    const first = nbOf(id);
    if (!first.people.length && !first.chips.length && !recs.length) { host.remove(); return; }

    function draw() {
      const center = st.stack[st.stack.length - 1], c = N.get(center), R = nbOf(center);
      const W = Math.round(host.clientWidth || 0);
      st.lastW = W;
      const crumbs = st.stack.map((x, i) => i === st.stack.length - 1
        ? `<span class="cur">${esc(N.get(x).name)}</span>`
        : `<button type="button" data-pop="${i}">${esc(N.get(x).name)}</button>`).join('<span aria-hidden="true">›</span>');
      const prevNb = st.stack.length > 1 ? nbOf(st.stack[st.stack.length - 2]).people.find(x => x.id === center) : null;
      let h = `<div class="wiki__section-h">關聯<button class="map__link-btn" type="button" onclick="openMapAt('${esc(id)}')">在星圖上看 →</button></div>
<div class="pp-rel__crumbs">${st.stack.length > 1 ? `中心：${crumbs}<button class="pp-rel__back" type="button" data-back="1">← 退回</button>` : '<span>點外圈的人可以把他換到中間</span>'}</div>`;
      if (center !== id) {
        const line2 = [ppRelLong(c.anthropicRel), c.func].filter(Boolean).join(' · ');
        h += `<div class="pp-rel__card"><b>${esc(c.name)}</b>${c.identity ? `　${esc(c.identity)}` : ''}${line2 ? `<br>${esc(line2)}` : ''}
${prevNb ? `<br><span style="color:var(--ink-3)">和 ${esc(N.get(st.stack[st.stack.length - 2]).name)}：${esc(ppReason(prevNb))}</span>` : ''}
<br><button class="pp-rel__go" type="button" data-go="${esc(center)}">進他的人物頁 →</button></div>`;
      }
      if (R.people.length) {
        h += `<div class="pp-rel__svgwrap">${W ? ppSvg(ix, center, R.people, W - 2) : '<div class="pp-rel__miss"></div>'}</div>
<div class="pp-rel__legend"><span><i style="background:var(--ochre-9)"></i>中心</span><span><i style="background:var(--ink-3)"></i>相連人物</span><span>線越粗＝互相引用越多；虛線＝只在相關議題互列</span></div>`;
      }
      h += `<ul class="pp-rel__list">${R.people.map(nb => {
        const p = N.get(nb.id), g = [ppRelLong(p.anthropicRel), p.identity].filter(Boolean).join(' · ');
        return `<li data-id="${esc(nb.id)}" tabindex="0"><span class="n">${esc(p.name)}</span><span class="r">${esc(ppReason(nb))}</span>${g ? `<span class="g">${esc(g)}</span>` : ''}</li>`;
      }).join('') || '<li style="cursor:default"><span class="r">沒有直接相連的人物</span></li>'}</ul>
${R.chips.length ? `<div class="pp-rel__chips"><span class="lbl">相關議題與產品</span>${R.chips.map(x => `<span class="pp-rel__chip">${esc(x.name)}</span>`).join('')}</div>` : ''}`;
      // 你可能也想看：跟著頁面本人，不跟著關聯中心。人物卡主文寫身分句，非人物卡維持「那頁最新一句＋日期」
      if (recs.length) {
        const kb = Object.fromEntries(buildKbList().map(i => [i.id, i]));
        const plain = s => String(s || '').replace(/\[\[(?:[^\]|]*\|)?([^\]]*)\]\]/g, '$1').replace(/[*`]/g, '');
        h += `<div class="wiki__section-h" style="margin-top:22px">你可能也想看</div><div class="alsosee">${recs.map(({ r, n }) => {
          const person = ppIsPerson(n), k = kb[r.id] || {};
          const gist = person ? (n.identity || '') : plain(k.latestHeadline || k.summary);
          const date = person ? '' : (k.headlineDate || k.lastNewsUpdate || n.lastNewsUpdate || '');
          const shared = (r.shared || []).map(x => (N.get(x) || {}).name || x).join('、');
          return `<button type="button" class="alsosee__card" data-go="${esc(r.id)}" data-type="${esc(n.pageType)}">
  <span class="alsosee__name">${esc(n.name)}</span>
  ${gist ? `<span class="alsosee__gist">${esc(gist)}</span>` : ''}
  <span class="alsosee__why">${date ? `<span class="alsosee__date">${esc(date)}</span>` : ''}${r.direct ? `與本頁互相引用 ${r.direct} 處` : shared ? `都談到 ${esc(shared)}` : ''}</span>
</button>`;
        }).join('')}</div>`;
      }
      host.innerHTML = h;
    }

    // 寬度回來（含 0 → 有寬度）才補畫；已畫過的圖在窗格再度隱藏（寬 0）時保留原樣
    let ro = null, io = null;
    function cleanup() { clearTimeout(st.timer); if (ro) ro.disconnect(); if (io) io.disconnect(); document.removeEventListener('visibilitychange', check); }
    function check() {
      if (!host.isConnected) { cleanup(); return; }
      const W = Math.round(host.clientWidth || 0);
      if (W && W !== st.lastW) draw();
    }
    if (window.ResizeObserver) { ro = new ResizeObserver(check); ro.observe(host); }
    if (window.IntersectionObserver) { io = new IntersectionObserver(check); io.observe(host); }
    document.addEventListener('visibilitychange', check);
    draw();
    if (!st.lastW) {
      const tick = () => { if (!host.isConnected) { cleanup(); return; } check(); if (!st.lastW) st.timer = setTimeout(tick, 300); };
      st.timer = setTimeout(tick, 300);
    }

    const hi = (pid, on) => host.querySelectorAll(`.pp-rel__node[data-id="${pid}"], .pp-rel__edge[data-e="${pid}"], .pp-rel__list li[data-id="${pid}"]`).forEach(el => el.classList.toggle('is-hi', on));
    const recenter = pid => { if (!N.has(pid) || pid === st.stack[st.stack.length - 1]) return; st.stack.push(pid); draw(); };
    host.addEventListener('click', e => {
      const go = e.target.closest('[data-go]');
      if (go) { e.preventDefault(); openWikiPage(go.dataset.go, go.dataset.type || 'entity'); return; }
      const pop = e.target.closest('[data-pop]');
      if (pop) { st.stack = st.stack.slice(0, +pop.dataset.pop + 1); draw(); return; }
      if (e.target.closest('[data-back]')) { st.stack.pop(); draw(); return; }
      const node = e.target.closest('.pp-rel__node, .pp-rel__list li[data-id]');
      if (node) recenter(node.dataset.id);
    });
    host.addEventListener('keydown', e => {
      if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches('.pp-rel__node, .pp-rel__list li[data-id]')) { e.preventDefault(); recenter(e.target.dataset.id); }
    });
    ['mouseover', 'mouseout', 'focusin', 'focusout'].forEach(t => host.addEventListener(t, e => {
      const el = e.target.closest && e.target.closest('.pp-rel__node, .pp-rel__list li[data-id]');
      if (el) hi(el.dataset.id, t === 'mouseover' || t === 'focusin');
    }));
  }

})();
