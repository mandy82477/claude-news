---
page: "topics/claude-code-experimental"
kind: "topic"
status: "ongoing"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-22"
last_news_update: "2026-12-22"
update_freq: "每日（有新版本才有新料；Claude Code 近期約一天一版）"
status_main: "ongoing"
matrix_role: "追蹤頁"
days_since_news: 11
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 11
inbound_links: 37
attribution_count: 62
attribution_last: "2026-12-22"
top_source: "build-flags"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Code 實驗功能追蹤

**狀態：** ongoing
**開始日期：** 2026-09-15
**領域：** 🛠️ 工具/功能
**對照角色：** 追蹤頁
**更新頻率：** 每日（有新版本才有新料；Claude Code 近期約一天一版）
**最後更新：** 2026-12-22
**最後新聞更新：** 2026-12-22
**蒐集邊界：** 每個新版本出貨後，比對程式本體裡新增與消失的 `CLAUDE_CODE_*` 旗標名稱（每版一次）。只看得到名字，看不到行為；逾時、識別碼一類的設定旗標不列。官方態度靠 issue、文件、changelog 的既有監看；社群反應靠本站已抓進來的 HN、Reddit、issue 摘要對名字。名字本身不是承諾。

> **本頁是什麼**（快照 2026-09-16）
> 出貨的 Claude Code 程式本體裡先出現、還沒有任何公告的功能旗標。旗標在這裡分四階：出現在 build、有人談論、官方承認、已出貨或已移除。**每往上一階都要證據連結**，沒證據就停在第一階，讀者一看就知道那只是名字。起因：`CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` 在 09-04 的 build 就有了，官方 09-09 才在 issue 承諾出貨並更名 Claude Mods，changelog 到 09-14 仍未提——build 是實驗功能最早露臉的地方，changelog 是最晚的。

> **最新動態**（2026-12-22）
> 2.1.355 多了 1 個第一階旗標 `CLAUDE_CODE_COORDINATOR_EXTRA_TOOLS`（只有名字，行為未知）。

%% 維運備忘（不上讀者正文）：2.1.355 旗標清單連續第八版無法完整判讀（自 2.1.341 起）：8 候選中僅 `CLAUDE_CODE_COORDINATOR_EXTRA_TOOLS` 1 名清晰可辨入表，其餘與泛用建置環境變數（`CARGO_*`、`NPM_CONFIG_*`、`RUBYOPT` 等）黏在一起，且混入已知舊名 `MCP_SERVE_ENABLED_PLUGINS`。 %%

---

## 摘要

- **2.1.341～2.1.355（12-10～12-22）這八版的新旗標名單不完整**：這段期間只列入名字確定的旗標（2.1.355 是 `CLAUDE_CODE_COORDINATOR_EXTRA_TOOLS`），表上沒有的不代表這幾版沒有新增。
- **三旗標升 3 階（12-20）**：`AUTO_MODE_SERVER`、`ENABLE_DEPRECATED_ADVISOR` 與新列入的 `EXPERIMENTAL_MCP_EVENTS` 皆有官方文件或公告載明用途，詳見追蹤表與時序。
- **`CLAUDE_CODE_DISABLE_MCP_TASKS` 升三階（12-18）**：官方 12-14 公告 MCP Tasks 進入 Managed Agents beta，可跑背景任務最長 24 小時；旗標名吻合，首見 2.1.317，暫不升第 4 階。
- **2.1.337（12-06）新增 11 個第一階候選旗標**（名單見追蹤表），無代號旗標；消失 3 個 artifact 旗標：`ARTIFACT_PREVIEW_EMULATOR` 列 4 階，另 2 個首見早於追蹤範圍、未單獨列表；僅命中來源自身，暫不升二階。
- **追蹤表現況**：334 個旗標在第一階（只有名字）、9 個在第三階（官方承認，如 `DISABLE_SHIP` 對上 Claude Ship）、18 個在第四階。
- **第四階已出貨**：`ENABLE_FUNCTION_HOOKS`（v2.1.287，產品名 [[entities/claude-mods|Claude Mods]]）、`DISABLE_WEB_FETCH`（v2.1.285）、`DISABLE_STRUCTURED_OUTPUTS`（v2.1.288）；其餘為旗標從 build 消失。每版逐筆異動見「時序」。
- 第一階的「官方態度」「社群反應」兩欄空白代表本站來源裡還沒有證據，不代表沒有。

## 怎麼讀這一頁

| 階 | 意思 | 升到這一階要什麼證據 |
|---|---|---|
| 1 出現在 build | 程式本體裡有這個名字 | 每版比對自動寫入，不需證據 |
| 2 有人談論 | 社群或 issue 留言提到它 | 至少一個連結（HN、Reddit、issue 留言），由對帳腳本找到 |
| 3 官方承認 | Anthropic 員工或官方文件說了它是什麼 | issue 本文、官方文件頁或 changelog 的連結 |
| 4 已出貨／已移除 | 功能正式上線，或旗標從 build 消失 | changelog 條目，或比對顯示消失的版本 |

## 旗標追蹤表

| 旗標 | 首見 | 階 | 官方態度（證據） | 社群反應（證據） | 最後動靜 |
|---|---|---|---|---|---|
| `CLAUDE_CODE_COORDINATOR_EXTRA_TOOLS` | 2.1.355（12-22） | 1 | — | — | 2.1.355 仍在（比對日 12-22） |
| `CLAUDE_CODE_AGENT_VIEW_RELAUNCH` | 2.1.353（12-18） | 1 | — | — | 2.1.353 仍在（比對日 12-18） |
| `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR` | 2.1.353（12-18） | 3 | [advisor 文件](https://code.claude.com/docs/en/advisor.md)：advisor 2027-01 起關閉，設 `1` 可續用（需 v2.1.353+）；[指令總表](https://code.claude.com/docs/en/commands.md)載 `/advisor` 已棄用 | — | 12-20 官方文件確認用途 |
| `CLAUDE_CODE_ASK_BEFORE_CLOUD_UPLOAD` | 2.1.352（12-17） | 1 | — | — | 2.1.352 仍在（比對日 12-17） |
| `CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS` | 官方公告（12-15），build 清單未見 | 3 | [官方公告](https://claude.com/changelog/mcp-event-subscriptions-in-claude-code)：設 `1` 開啟 MCP 事件 beta（Pro／Max／Ultra，需 v2.1.345+、本機終端）；仍 beta，不升第 4 階 | — | 12-20 依官方公告補列 |
| `CLAUDE_CODE_COWORK_GUEST_WRITES_CONFIG` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_COWORK_MARKS_DISPATCH_SENDS` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_DISABLE_BOOT_IDLE_REPORT` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_DISABLE_STREAM_DAMAGE_CHECK` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_ENDPOINT_SERVES_WEB_SEARCH` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_HOST_HONORS_DEFAULT_TO_NO_IN_DIFF` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_RESUME_FILES_KEPT` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_STARTER_READS_FOLDER_SETTINGS` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_STARTER_SAVES_NOTHING` | 2.1.337（12-06） | 1 | — | — | 2.1.337 仍在（比對日 12-06） |
| `CLAUDE_CODE_COWORK_SAVE_CARDS` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_EVAL_AWAIT_SETTINGS` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_FLAG_SURFACE` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_HOST_STARTED_TO_SIGN_IN` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_KEEP_AGENT_MEMORY` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_LOOKING_GLASS` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_RELAUNCH_FOLDERS_LEFT_OUT` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_RELOAD_LOCAL_NETWORK_RULES` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_SUBAGENT_NO_SMALL_MODELS` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_SPEND_TAGS` | 2.1.336（12-03） | 1 | — | — | 2.1.336 仍在（比對日 12-03） |
| `CLAUDE_CODE_EVAL_MOCKED_TOOLS` | 2.1.335（12-03） | 1 | — | — | 2.1.335 仍在（比對日 12-03） |
| `CLAUDE_CODE_LAUNCH_FOLDER_PLUGINS_TRUSTED` | 2.1.335（12-03） | 1 | — | — | 2.1.335 仍在（比對日 12-03） |
| `CLAUDE_CODE_REMOTE_TOOLS_MCP_ONLY` | 2.1.335（12-03） | 1 | — | — | 2.1.335 仍在（比對日 12-03） |
| `CLAUDE_CODE_ASKED_BY_CODE_TAB` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_AUTO_MODE_CLASSIFIER_TOOL_CALLS` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_DISABLE_REPLAYED_THINKING_PROBE` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_EMIT_STOP_HOOK_EVENTS` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_HOST_NARROWS_SERVED_SETTINGS` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_KEEP_LAUNCH_SIGN_IN` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_PLUGIN_RULES` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_RETRY_WATCHDOG_END_AT_ADMIN_LIMIT` | 2.1.334（12-01） | 1 | — | — | 2.1.334 仍在（比對日 12-01） |
| `CLAUDE_CODE_AUTO_MODE_GIT_STATUS_TOOL_CALL` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_AWAIT_FIRST_MESSAGE` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_DISABLE_IN_PLACE_DELTAS` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_DISABLE_IN_PROCESS_SHELL_READS` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_DISABLE_POWERSHELL_PARSER_OVERLAP` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_DISABLE_SUBAGENT_NAMES` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_GC_TIMER_FOR_THIS_PROCESS` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_HOST_KEEPS_ROUTE` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_MCP_SERVE_CHILD` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_MCP_TOOL_DISCOVERY` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_SIDE_CHAT` | 2.1.333（11-30） | 1 | — | — | 2.1.333 仍在（比對日 11-30） |
| `CLAUDE_CODE_DISABLE_POWERSHELL_LIBRARY_LOAD_GUARD` | 2.1.332（11-25） | 1 | — | — | 2.1.332 仍在（比對日 11-25） |
| `CLAUDE_CODE_HOST_SHORT_SCRATCHPAD` | 2.1.332（11-25） | 1 | — | — | 2.1.332 仍在（比對日 11-25） |
| `CLAUDE_CODE_INDEXED_SALAMANDER` | 2.1.332（11-25） | 1 | — | — | 2.1.332 仍在（比對日 11-25） |
| `CLAUDE_CODE_RELAUNCH_SEAT_LAUNCH` | 2.1.332（11-25） | 1 | — | — | 2.1.332 仍在（比對日 11-25） |
| `CLAUDE_CODE_SPEND_PROJECT` | 2.1.332（11-25） | 1 | — | — | 2.1.332 仍在（比對日 11-25） |
| `CLAUDE_CODE_USER_DELEGATED_SESSION_ROUTINE_SERVER_CHECK_PROVIDERS` | 2.1.332（11-25） | 1 | — | — | 2.1.332 仍在（比對日 11-25） |
| `CLAUDE_CODE_DISABLE_SHIP` | 2.1.331（11-23） | 3 | 官方同日發布「Claude Ship」功能（自動審查／修復／核准 PR），[官方文件](https://code.claude.com/docs/en/claude-ship.md)；名稱吻合疑為對應旗標，官方文件未逐字列出旗標名，暫不升第 4 階 | — | 2.1.331（11-23）官方發布 Claude Ship 功能，疑為對應旗標 |
| `CLAUDE_CODE_DISABLE_DESKTOP_SHIP` | 2.1.331（11-23） | 3 | 同上，疑為 Claude Ship 桌面版對應的關閉旗標 | — | 2.1.331（11-23）官方發布 Claude Ship 功能，疑為對應旗標 |
| `CLAUDE_CODE_BRIDGE_CHILD_HELD_TO_AUTO` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_CHROME_SIDE_PANEL` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_DISABLE_REDIRECT_CHECK` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_DISABLE_RESPONSE_COMPRESSION` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_FETCH_PERSONAL_CLOUD_CONFIGURATION` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_HOST_STARTED_AHEAD` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_LAZY_WORKTREE` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_SENDS_VIA_SESSION_SERVICE` | 2.1.331（11-23） | 1 | — | — | 2.1.331 仍在（比對日 11-23） |
| `CLAUDE_CODE_COWORK_SHELL_CHECK` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_DISABLE_REDIRECT_DENY_RECHECK` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_FULL_SIGN_IN_LINK` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_HOST_ALLOW_RESETS_DENIAL_STREAK` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_HOST_READS_NO_BASH_EDIT_DIFF` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_MODEL_NOBODY_CHOSE` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_PROJECTS_FEATURE_FLAGS` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_RELAUNCH_BYPASS_SWITCH` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_RUNNER_START_NOTES` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_STOP_ON_UNUSABLE_PROFILE` | 2.1.330（11-21） | 1 | — | — | 2.1.330 仍在（比對日 11-21） |
| `CLAUDE_CODE_CFC_REFUSED` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_HOST_SHOWS_CONNECTION_NOTICE` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_LINKED_SPINDLE` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_QUEUED_NOTIFICATIONS_BY_POLL` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_REPORT_REPO_PROVENANCE` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_SERVED_PATHS` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_WEBFETCH_MCP_TOOL` | 2.1.329（11-20） | 1 | — | — | 2.1.329 仍在（比對日 11-20） |
| `CLAUDE_CODE_CCR_AFFINITY_KEY` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_DISABLE_DEFERRED_TOOL_RESUME` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_HOST_CHECKED_FOLDER` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_RELAUNCH_SANDBOX_HOLD` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_SHELL_MCP_SERVERS` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_THINKING_RESUMPTION` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_WATCHED_SLEEP` | 2.1.328（11-19） | 1 | — | — | 2.1.328 仍在（比對日 11-19） |
| `CLAUDE_CODE_DESKTOP_RESULT_FIRST` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_DISABLE_LAYOUT_CHECK` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_DISABLE_PROXY_SCHEME_REPAIR` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_DISABLE_SHELL_HEAD_START` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_HOST_AUTH_ASK_AT_START` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_LAUNCHER_RUNS_API_KEY_HELPER` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_MCP_SERVE_MACHINE_PLUGINS` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_REMOTE_TOOLS_DESKTOP_APP_HOST` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_SHELL_HANDOVER_KEY` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_SPARE_DEFER_ALL_MCP` | 2.1.327（11-18） | 1 | — | — | 2.1.327 仍在（比對日 11-18） |
| `CLAUDE_CODE_ARTIFACT_LIVE_WATCH` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_DISABLE_EARLY_KEY_GUARD` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_DISABLE_MCP_INDEX_ROOM_COUNT` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_DISABLE_POWERSHELL_ALIAS_SHADOW_CHECK` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_FIRST_CALL_THINKING_TITLES` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_NEW_RENDERER` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_OFF_PERSONS_MACHINE` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_REQUIRED_PLUGINS_HOLD` | 2.1.326（11-17） | 1 | — | — | 2.1.326 仍在（比對日 11-17） |
| `CLAUDE_CODE_DISABLE_EXPORTED_VARIABLE_PROMPT` | 2.1.325（11-14） | 1 | — | — | 2.1.325 仍在（比對日 11-14） |
| `CLAUDE_CODE_MCP_APPS_NO_TOOL_ROUTE` | 2.1.325（11-14） | 1 | — | — | 2.1.325 仍在（比對日 11-14） |
| `CLAUDE_CODE_AUTOMOUNT_ROOTS` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_CCR_SKIP_NEEDLESS_STARTUP_READS` | 2.1.323（11-13） | 4 | — | — | 2.1.328（11-19）消失（來源條目消失清單） |
| `CLAUDE_CODE_DESKTOP_MESSAGE_CARD` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_DESKTOP_MODE_FROM_RECORD` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_DESKTOP_PLUGIN_INSTALL_FRAMES` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_FEATURE_FLAGS_KICK_FROM_INIT` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_FEATURE_FLAGS_KICK_ON_WARM_CACHE` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_HOST_ARTIFACT_TYPE_COMMANDS` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_PLUGIN_REMOTE_MCP_REACHABLE_HOSTS_HINT` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_RESUME_HINT_COMMAND` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_SYSTEM_PROMPT_FEATURE_FLAG` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_USER_DELEGATED_SESSION` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_USER_DELEGATED_SESSION_ANY_CHECK_MODEL` | 2.1.323（11-13） | 1 | — | — | 2.1.323 仍在（比對日 11-13） |
| `CLAUDE_CODE_BRIDGE_SETTINGS_BINDING` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_CCR_REQUESTS_BY_FETCH` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_GIT_CHECK_ONLY_IN_REPOSITORY` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_MCP_SERVE_GARBAGE_COLLECTIONS` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_NOTIFICATIONS_HOST` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_TOOL_PICTURE_SERVERS` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_ULTRAREVIEW_PR_AS_MERGED` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_USER_DELEGATED_SESSION_ALLOWED_CHECK_MODELS` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_USER_DELEGATED_SESSION_ALLOWED_PROVIDERS` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_USER_DELEGATED_SESSION_DIRECT_API` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_YOU_SHOULD_KNOW_AUTO_SEND` | 2.1.321（11-09） | 1 | — | — | 2.1.321 仍在（比對日 11-09） |
| `CLAUDE_CODE_CCR_SKIP_HYDRATE_ON_CURRENT_TIP` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_COWORK_PLUGIN_SKILL` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_DESKTOP_WORKFLOW_LIMIT_WAIT` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_DISABLE_RESUME_LOAD_GOODBYE_SKIP` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_DROP_UNAVAILABLE_DEFERRED_TOOL` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_I_ACCEPT_CROSS_ORG_DATA_RISK` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_NATIVE_APP_BUNDLE` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_NORMALIZE_PREFIX_CACHE` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_NORMALIZE_PREFIX_CACHE_VERIFY` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_THREAD_CPU_ONE_IN` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_TRANSCRIPT_TAIL_LOAD` | 2.1.319（11-06） | 1 | — | — | 2.1.319 仍在（比對日 11-06） |
| `CLAUDE_CODE_DISABLE_AGENT_PROGRESS_SUMMARIES` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_DISABLE_STOP_OF_HELD_MESSAGES` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_DISABLE_TRANSCRIPT_READ_AHEAD` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` | 2.1.318（11-04） | 3 | 官方 v2.1.323 宣布 Code Mode（Claude 改寫 JS 呼叫工具，預設關閉）；[官方文件](https://code.claude.com/docs/en/code-mode.md)載明旗標名，設為 `1` 開啟，2026-12-12 查證；仍實驗性，不升第 4 階 | — | 2.1.323（11-12）官方宣布 Code Mode；12-12 文件確認為對應旗標 |
| `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE_RESTART` | 2.1.318（11-04） | 3 | 疑與上列 `CODE_MODE` 同批隨 v2.1.323 出貨，證據同上 | — | 2.1.323（11-12）疑同批出貨 |
| `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE_RESTARTED_FROM` | 2.1.318（11-04） | 3 | 疑與上列 `CODE_MODE` 同批隨 v2.1.323 出貨，證據同上 | — | 2.1.323（11-12）疑同批出貨 |
| `CLAUDE_CODE_MCP_SERVE_TUNNEL_BINARY_FRAMES` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_PROGRAM_USE_CASE_STAMPED` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_REPLY_GATE_POLICY` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_RESUME_CACHE_WARM` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_TELEPORT_MOVE` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_ULTRAREVIEW_LAUNCH_RECORD` | 2.1.318（11-04） | 1 | — | — | 2.1.318 仍在（比對日 11-04） |
| `CLAUDE_CODE_AUTO_MODE_THREAD_ASK_OWN_WORK` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_CCR_SLOW_SKILLS_WATCH` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_DID_NOT_RUN_BASH_TOO_OLD` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_DISABLE_MCP_TASKS` | 2.1.317（11-03） | 3 | 官方 [Claude Changelog](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents) 12-14 公告 MCP Tasks 進入 Claude Managed Agents beta；旗標名吻合，changelog 未逐字列出旗標名，暫不升第 4 階 | — | 2.1.352（12-17）仍在；12-14 官方公告 MCP Tasks beta |
| `CLAUDE_CODE_DISABLE_SUBAGENT_HANDBACK` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_ENABLE_CONFIG_MISSING_READ_GUARD` | 2.1.317（11-03） | 4 | — | — | 2.1.318（11-04）消失（來源條目消失清單） |
| `CLAUDE_CODE_ENABLE_WRAP_UP` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_HOST_SHORT_TEMP_DIRS` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_PERSONAL_HOOKS_OFF` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_PLAIN_DELTA_DIRECT_WRITE` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_PLAIN_DELTA_TAKE_AT_SOURCE` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_RELAUNCH_RESUME_HINT_FLAGS` | 2.1.317（11-03） | 1 | — | — | 2.1.317 仍在（比對日 11-03） |
| `CLAUDE_CODE_BRIDGE_CHILD_CLI_ENTRYPOINT` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_CCR_LONG_POLL` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_DISABLE_POOLED_CONNECTION_IDLE_LIMIT` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_DISABLE_RESPONSE_COMPARISON` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_MEMORY_CONTEXT_NO_WAIT` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_STREAM_EVENT_MAX_LINE_BYTES` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_UPFRONT_TOOLS` | 2.1.314（10-30） | 1 | — | — | 2.1.314 仍在（比對日 10-30） |
| `CLAUDE_CODE_HOST_GUARDS_ARTIFACTS_MCP` | 2.1.312（10-28） | 1 | — | — | 2.1.312 仍在（比對日 10-28） |
| `CLAUDE_CODE_AGENTS_MD_ROWS_EVERY_PROCESS` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_CHROME_LATE_MCP_SERVER` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_COUNT_GARBAGE_COLLECTIONS` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_DISABLE_EMPTY_CLASSIC_DISPATCH_SKIP` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_DISABLE_LONE_SEC_DEFAULT_SHORTCUT` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_DISABLE_OTEL_EVENT_SKIP` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_DISABLE_QUIET_BACKGROUND_WAIT` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_DISABLE_WORKING_SYNC_WATCH` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_EMIT_USER_PROMPT_SUBMIT_HOOK_EVENTS` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_INCREMENTAL_REQUEST_BODY` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_MCP_HANDED_LISTINGS` | 2.1.311（10-27） | 4 | — | — | 2.1.312（10-28）消失（來源條目消失清單） |
| `CLAUDE_CODE_MCP_REGISTRY_FETCH_AT_STARTUP` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_SDK_HAS_SESSIONS_OAUTH_REFRESH` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_SKIP_MCP_DEBUG_LOG_FILES` | 2.1.311（10-27） | 1 | — | — | 2.1.311 仍在（比對日 10-27） |
| `CLAUDE_CODE_ARTIFACT_ASK_FIRST` | 2.1.310（10-23） | 1 | — | — | 2.1.310 仍在（比對日 10-23） |
| `CLAUDE_CODE_DESKTOP_CONNECTOR_NAMES` | 2.1.310（10-23） | 1 | — | — | 2.1.310 仍在（比對日 10-23） |
| `CLAUDE_CODE_RETRY_WATCHDOG_SCOPE` | 2.1.310（10-23） | 1 | — | — | 2.1.310 仍在（比對日 10-23） |
| `CLAUDE_CODE_TOOL_CONTAINER_PLUGINS_NAMED` | 2.1.310（10-23） | 4 | — | — | 2.1.311（10-27）消失（來源條目消失清單） |
| `CLAUDE_CODE_CCR_OWN_CONNECTION_POOL` | 2.1.309（10-22） | 1 | — | — | 2.1.309 仍在（比對日 10-22） |
| `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK` | 2.1.309（10-22） | 1 | — | — | 2.1.309 仍在（比對日 10-22） |
| `CLAUDE_CODE_RESUME_SHOWS_CUT_OFF_CALLS` | 2.1.309（10-22） | 1 | — | — | 2.1.309 仍在（比對日 10-22） |
| `CLAUDE_CODE_SYNC_PLUGINS_DOWNLOAD_CONCURRENCY` | 2.1.309（10-22） | 1 | — | — | 2.1.309 仍在（比對日 10-22） |
| `CLAUDE_CODE_AUTO_MODE_THREAD_ASK_HELD` | 2.1.308（10-22） | 1 | — | — | 2.1.308 仍在（比對日 10-22） |
| `CLAUDE_CODE_DIFF_COPY_ROOT` | 2.1.308（10-22） | 1 | — | — | 2.1.308 仍在（比對日 10-22） |
| `CLAUDE_CODE_DISABLE_LAUNCHER_SIGN_IN` | 2.1.308（10-22） | 1 | — | — | 2.1.308 仍在（比對日 10-22） |
| `CLAUDE_CODE_FOUND_REPOSITORY_GIT` | 2.1.308（10-22） | 1 | — | — | 2.1.308 仍在（比對日 10-22） |
| `CLAUDE_CODE_IGNORE_PERSISTED_TRUST` | 2.1.308（10-22） | 1 | — | — | 2.1.308 仍在（比對日 10-22） |
| `CLAUDE_CODE_SUBAGENT_HISTORY` | 2.1.308（10-22） | 1 | — | — | 2.1.308 仍在（比對日 10-22） |
| `CLAUDE_CODE_AUTO_MODE_EMAIL_SENDER_REPLY_TURN` | 2.1.306（10-21） | 1 | — | — | 2.1.306 仍在（比對日 10-21） |
| `CLAUDE_CODE_AUTO_MODE_EMAIL_SENDER_TURN` | 2.1.306（10-21） | 1 | — | — | 2.1.306 仍在（比對日 10-21） |
| `CLAUDE_CODE_CCR_EARLY_SYNC_AFTER_SETTINGS_REFUSAL` | 2.1.306（10-21） | 1 | — | — | 2.1.306 仍在（比對日 10-21） |
| `CLAUDE_CODE_CCR_EVENT_FLUSH_POLICY` | 2.1.306（10-21） | 1 | — | — | 2.1.306 仍在（比對日 10-21） |
| `CLAUDE_CODE_CONSENT_POINTERLESS` | 2.1.306（10-21） | 4 | — | — | 2.1.327（11-18）消失（來源條目消失清單） |
| `CLAUDE_CODE_ENTRYPOINT_ON_REQUESTS` | 2.1.306（10-21） | 1 | — | — | 2.1.306 仍在（比對日 10-21） |
| `CLAUDE_CODE_ATTRIBUTION_PROJECT` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_AUTO_MODE_REMOTE_BROWSER` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_BRIDGE_CHILD_PROJECTS_ENTRYPOINT` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_MCP_SERVE_ENABLED_PLUGINS` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_PERSONAL_CONFIG_FIX` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_SDK_READS_STARTUP_MARKS` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_SKIP_PLUGIN_LOCAL_MCP_SERVERS` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_SKIP_PLUGIN_MCP_BUNDLES` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_WARN_DISK_FREE_GIB` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_WARN_MEMORY_FREE_GIB` | 2.1.304（10-19） | 1 | — | — | 2.1.304 仍在（比對日 10-19） |
| `CLAUDE_CODE_ALLOW_OTHER_MODELS` | 2.1.302（10-17） | 1 | — | — | 2.1.302 仍在（比對日 10-17） |
| `CLAUDE_CODE_MCP_SERVE_WORKSPACE_ROOT` | 2.1.302（10-17） | 1 | — | — | 2.1.302 仍在（比對日 10-17） |
| `CLAUDE_CODE_ATTACHMENTS_IN_USER_DATA` | 2.1.301（10-16） | 1 | — | — | 2.1.301 仍在（比對日 10-16） |
| `CLAUDE_CODE_FILE_READ_MAX_PDF_PAGES_PER_MESSAGE` | 2.1.300（10-15） | 1 | — | — | 2.1.300 仍在（比對日 10-15） |
| `CLAUDE_CODE_FILE_READ_MAX_PDF_PAGES_PER_TURN` | 2.1.300（10-15） | 1 | — | — | 2.1.300 仍在（比對日 10-15） |
| `CLAUDE_CODE_HIDE_REPLY_SERVER_NAME` | 2.1.300（10-15） | 1 | — | — | 2.1.300 仍在（比對日 10-15） |
| `CLAUDE_CODE_MESSAGES_PROMPT_CACHE_TTL` | 2.1.300（10-15） | 1 | — | — | 2.1.300 仍在（比對日 10-15） |
| `CLAUDE_CODE_DISABLE_FILE_MENTIONS` | 2.1.299（10-14） | 4 | 已出貨：[官方 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.299) 明列新增此環境變數，Claude 取得 `@` 檔案提及的路徑交既有檔案工具讀取，不直接讀入檔案內容 | — | 2.1.299（10-14）官方 Release 確認已出貨 |
| `CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_AUTO_MODE_COMPACT_THREAD_RULE` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_ENABLE_SHARE_BUNDLE` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_JIT_POLICY_AFTER_STARTUP` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_LAZY_ENV_GETTERS` | 2.1.299（10-14） | 4 | — | — | 2.1.317（11-03）消失（來源條目消失清單） |
| `CLAUDE_CODE_MCP_ALWAYS_LOAD_JOIN_BEFORE_INPUT` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_REMOTE_MCP_CONFIG` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_SANDBOX_LEAVE_DENIES_TO_SRT_WIN` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_SANDBOX_LEAVE_PARENT_FOLDERS_ALONE` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_SETTLE_TOUCHED_FILES` | 2.1.299（10-14） | 4 | — | — | 2.1.306（10-21）消失（來源條目消失清單） |
| `CLAUDE_CODE_STRICT_INLINE_SHELL_RM_PROMPT` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_TRANSCRIPT_SLIM_TOOL_RESULTS` | 2.1.299（10-14） | 1 | — | — | 2.1.299 仍在（比對日 10-14） |
| `CLAUDE_CODE_AGENT_PROGRESS_SUMMARIES` | 2.1.296（10-10） | 1 | — | — | 2.1.296 仍在（比對日 10-10） |
| `CLAUDE_CODE_WEBSEARCH_CITATIONS_DECLARED` | 2.1.296（10-10） | 4 | — | — | 2.1.299（10-14）消失（來源條目消失清單） |
| `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` | 2.1.296（10-10） | 1 | — | — | 2.1.296 仍在（比對日 10-10） |
| `CLAUDE_CODE_AUTOUPDATER_DISABLED_BY_HOST` | 2.1.295（10-09） | 1 | — | — | 2.1.295 仍在（比對日 10-09） |
| `CLAUDE_CODE_RESTRICT_PERSONAL_CONFIG` | 2.1.295（10-09） | 1 | — | — | 2.1.295 仍在（比對日 10-09） |
| `CLAUDE_CODE_SLEEP_COMPACT` | 2.1.295（10-09） | 1 | — | — | 2.1.295 仍在（比對日 10-09） |
| `CLAUDE_CODE_SUBAGENT_CONFIG_WARNING` | 2.1.295（10-09） | 1 | — | — | 2.1.295 仍在（比對日 10-09） |
| `CLAUDE_CODE_WEBSEARCH_CITATIONS` | 2.1.295（10-09） | 1 | — | — | 2.1.295 仍在（比對日 10-09） |
| `CLAUDE_CODE_DESKTOP_SKILL_SWITCHES` | 2.1.294（10-08） | 1 | — | — | 2.1.294 仍在（比對日 10-08） |
| `CLAUDE_CODE_ARTIFACT_PREVIEW_EMULATOR` | 2.1.292（10-07） | 4 | — | — | 2.1.337（12-06）消失（來源條目消失清單） |
| `CLAUDE_CODE_ARTIFACT_VERSIONS` | 2.1.292（10-07） | 1 | — | — | 2.1.292 仍在（比對日 10-07） |
| `CLAUDE_CODE_HOST_SKILL_CATALOG` | 2.1.292（10-07） | 1 | — | — | 2.1.292 仍在（比對日 10-07） |
| `CLAUDE_CODE_MANAGED_CONFIG_PREFETCH` | 2.1.292（10-07） | 1 | — | — | 2.1.292 仍在（比對日 10-07） |
| `CLAUDE_CODE_DISABLE_PROACTIVITY` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_HOSTED_DESKTOP` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_RELAUNCH_PROACTIVITY_BASELINE` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_RELAUNCH_PROACTIVITY_DECIDED` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_RELAUNCH_PROACTIVITY_EVER_ON` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_RELAUNCH_PROACTIVITY_LEVEL` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_REMOTE_TOOLS_HOST_ALLOWS_UNATTENDED` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_REMOVE_PROMPT_STRINGS` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_RESUME_TOLERATES_CONTEXT_SEEDS` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_STREAMED_BUMBLEBEE_TEXT` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06，與代號旗標 `STREAMED_BUMBLEBEE` 同批） |
| `CLAUDE_CODE_SUBAGENT_PROMPT_SNAPSHOT` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_WEB_SEARCH_REFILLS_PER_HOUR` | 2.1.289–2.1.291（跨版回填） | 1 | — | — | 2.1.291 仍在（比對日 10-06） |
| `CLAUDE_CODE_CONFIG_WATCH_EVENTS` | 2.1.288（10-03） | 1 | — | — | 2.1.288 仍在（比對日 10-03） |
| `CLAUDE_CODE_DISABLE_INLINE_SHELL_RM_PROMPT` | 2.1.288（10-03） | 1 | — | — | 2.1.288 仍在（比對日 10-03） |
| `CLAUDE_CODE_GROWTHBOOK_KICK_ON_WARM_CACHE` | 2.1.288（10-03） | 1 | — | — | 2.1.288 仍在（比對日 10-03） |
| `CLAUDE_CODE_GZIP_DATADOG_LOGS` | 2.1.288（10-03） | 1 | — | — | 2.1.288 仍在（比對日 10-03） |
| `CLAUDE_CODE_HOST_WORKTREE` | 2.1.288（10-03） | 1 | — | — | 2.1.288 仍在（比對日 10-03） |
| `CLAUDE_CODE_HOST_WORKTREE_FENCE` | 2.1.288（10-03） | 1 | — | — | 2.1.288 仍在（比對日 10-03） |
| `CLAUDE_CODE_DISABLE_STRUCTURED_OUTPUTS` | 2.1.288（10-03） | 4 | 已出貨：[官方 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.288) 明列新增此環境變數關閉 structured outputs | — | 2.1.288（10-02）官方 Release 確認已出貨 |
| `CLAUDE_CODE_CCR_EARLY_SKILLS_SYNC` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_CCR_FOLD_FIRST_TURN_RESCAN` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_CCR_SKIP_FRESH_MIGRATIONS` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_GROWTHBOOK_KICK_FROM_INIT` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_GZIP_REQUEST_BODY_BLOCKS` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_MCP_SERVE_TOOL_OUTPUT` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_POLL_EVENT_DECLARATIONS` | 2.1.287（10-02） | 1 | — | — | 2.1.287 仍在（比對日 10-02） |
| `CLAUDE_CODE_ARTIFACT_SHARE` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_AUTO_MODE_HEARTH_MEMBER_RELAY_ROWS` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_AUTO_MODE_TIER` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_CCR_EARLY_PLUGINS_SYNC` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_CONFIG_PROBE` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_DISABLE_AUTH_REFRESH_LOCK` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_MCP_PREWAIT_SERVERS` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_YOU_SHOULD_KNOW_DEBUG` | 2.1.286（10-01） | 1 | — | — | 2.1.286 仍在（比對日 10-01） |
| `CLAUDE_CODE_DISABLE_WEB_FETCH` | 2.1.285（09-29） | 4 | 已出貨：[官方 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.285) 明列新增此環境變數關閉 WebFetch 工具 | — | 2.1.285（09-29）官方 Release 確認已出貨 |
| `CLAUDE_CODE_3P_PROBE_WROTE_HAIKU_DEFAULT` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_3P_SEEDED_OPUS_DEFAULT` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_3P_SEEDED_SONNET_DEFAULT` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_DISABLE_MODEL_ACCESS_FALLBACK` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_HOST_PROMPT_SUPERSEDES_RECORD` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_MCP_SERVE_SETTINGS` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_RESULT_NONCE` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_SKIP_MODEL_ACCESS_MEMORY` | 2.1.285（09-30） | 1 | — | — | 2.1.285 仍在（比對日 09-30） |
| `CLAUDE_CODE_APPEND_PROMPT_HEAD` | 2.1.284（09-28） | 1 | — | — | 2.1.284 仍在（比對日 09-28） |
| `CLAUDE_CODE_AUTO_MODE_CANDIDATE_WORDING` | 2.1.284（09-28） | 4 | — | — | 2.1.286（10-01）消失（來源條目消失清單） |
| `CLAUDE_CODE_RELAUNCH_HOME_TRUST` | 2.1.284（09-28） | 1 | — | — | 2.1.284 仍在（比對日 09-28） |
| `CLAUDE_CODE_SDK_READS_SESSION_STATE` | 2.1.284（09-28） | 1 | — | — | 2.1.284 仍在（比對日 09-28） |
| `CLAUDE_CODE_ARTIFACT_INHERITED_TYPE_GRANT` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_ARTIFACT_TEXT_VARIANT` | 2.1.281（09-24） | 4 | — | — | 2.1.296（10-10）消失（來源條目消失清單） |
| `CLAUDE_CODE_CCR_EARLY_REMOTE_CONNECT` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_COMMIT_BETWEEN_KEYS` | 2.1.281（09-24） | 4 | — | — | 2.1.284（09-28）消失（來源條目消失清單） |
| `CLAUDE_CODE_COORDINATOR_SKILL_GUIDANCE` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_DISABLE_STARTUP_WORK_GATE` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_DISABLE_SUBSTITUTION_RM_PROMPT` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_HOST_GATEWAY_LINEAGE` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_MCP_APPS_HOST` | 2.1.281（09-24） | 1 | — | — | 2.1.281 仍在（比對日 09-24） |
| `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` | ≤2.1.261（09-04） | 4 | 已出貨：[v2.1.287 Release](https://github.com/anthropics/claude-code/releases/tag/v2.1.287) 正式更名「Claude Mods」上線，內建示範 mod「You should know」 | [issue #91870](https://github.com/anthropics/claude-code/issues/91870) 追蹤串：出貨當日累積 233 則留言、218 個讚 | 2.1.287（10-01）官方 Release 確認已出貨 |
| `CLAUDE_CODE_PER_TURN_TIMING` | 2.1.278（09-19） | 1 | — | — | 2.1.278 仍在（比對日 09-19） |
| `CLAUDE_CODE_SESSION_START_ANNOUNCEMENTS_BEFORE_PROMPT` | 2.1.278（09-19） | 1 | — | — | 2.1.278 仍在（比對日 09-19） |
| `CLAUDE_CODE_DISABLE_ATTRIBUTION_CROSS_REPO` | 2.1.276（09-18） | 1 | — | — | 2.1.276 仍在（比對日 09-18） |
| `CLAUDE_CODE_FORCE_TERMINAL_IMAGES` | 2.1.276（09-18） | 1 | — | — | 2.1.276 仍在（比對日 09-18） |
| `CLAUDE_CODE_ARTIFACT_DB_STR_REPLACE` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_ARTIFACT_FRESH_READ` | 2.1.274（09-17） | 1 | — | — | 2.1.274 仍在（比對日 09-17） |
| `CLAUDE_CODE_ARTIFACT_OPENING_PREFETCH` | 2.1.274（09-17） | 1 | — | — | 2.1.274 仍在（比對日 09-17） |
| `CLAUDE_CODE_ARTIFACT_START_KIT` | 2.1.274（09-17） | 1 | — | — | 2.1.274 仍在（比對日 09-17） |
| `CLAUDE_CODE_ARTIFACT_FIVE_CLASS_ASKS` | 2.1.262–2.1.272（跨版回填） | 4 | — | — | 2.1.295（10-09）消失（來源條目消失清單） |
| `CLAUDE_CODE_ARTIFACT_HOT` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_ARTIFACT_PATH_PIN` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_ARTIFACT_QUICKSTART` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_ARTIFACT_REPL` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_ATTRIBUTION_ANNOUNCEMENT` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_AUTO_MODE_SERVER` | 2.1.262–2.1.272（跨版回填） | 3 | [官方文件](https://code.claude.com/docs/en/env-vars.md)：設 `0` 停止向伺服器送審 auto mode 動作；[官方公告](https://claude.com/changelog/auto-mode-changes-february-16)：2027-02-16 起 v2.1.345+ 設 `0` 不再生效（雲端 session 外） | — | 12-18 官方公告時程（12-20 查證） |
| `CLAUDE_CODE_BASH_EDIT_DIFF` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_BRIDGE_CHILD_ARTIFACT` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_BRIDGE_CHILD_AUTO_DEFAULT` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_BRIDGE_CHILD_MACHINE_SETTINGS` | 2.1.273（09-16） | 1 | — | — | 2.1.273 仍在（比對日 09-16） |
| `CLAUDE_CODE_DISABLE_AWAITING_USER_IDLE` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_DISABLE_TURN_HANDOFF` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_DISABLE_WINDOWS_SHELL_LAUNCHER` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_EMIT_STARTUP_TIMING` | 2.1.274（09-17） | 1 | — | — | 2.1.274 仍在（比對日 09-17） |
| `CLAUDE_CODE_ENABLE_OPUS_4_7_FAST_MODE` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_FOOTER_INDICATOR` | 2.1.274（09-17） | 1 | — | — | 2.1.274 仍在（比對日 09-17） |
| `CLAUDE_CODE_GATEWAY_HINT_HEADERS` | 2.1.273（09-16） | 1 | — | — | 2.1.273 仍在（比對日 09-16） |
| `CLAUDE_CODE_MODEL_CAPABILITIES` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_OCHRE_KITE` | 2.1.273（09-16） | 4 | — | — | 2.1.282（09-25）消失（來源條目消失清單） |
| `CLAUDE_CODE_OPUS_4_6_FAST_MODE_OVERRIDE` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_POST_TURN_MEMORY` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_POST_TURN_MEMORY_CONFIG` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_POST_TURN_MEMORY_SYNC` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_QUESTION_OPTIONAL_DESCRIPTIONS` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_REMOTE_TOOLS_ADOPT_MCP` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_RESUME_REASON` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_SENDMESSAGE_HANDBACK` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_SESSION_ATTENDED` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_STARTUP_FAILURE_RESULTS` | 2.1.274（09-17） | 1 | — | — | 2.1.274 仍在（比對日 09-17） |
| `CLAUDE_CODE_TETHER_LIVE` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` | 2.1.262–2.1.272（跨版回填） | 1 | — | — | 2.1.272 仍在（比對日 09-14） |
| `CLAUDE_CODE_DISABLE_ATTRIBUTION_BASELINE_REUSE` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_DISABLE_REFUSAL_RETRY` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_GZIP_REQUEST_BODY_LEVEL` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_PARKED_RUN_BEFORE_CLEAR` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_PROJECTS_SESSION` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_REMOTE_TOOLS_SPECULATIVE_CLASSIFIER` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_WEBSEARCH_CCR_PROXY_FAST` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |
| `CLAUDE_CODE_WEB_SEARCH_FAST_ARG` | 2.1.282（09-25） | 1 | — | — | 2.1.282 仍在（比對日 09-25） |

## auto mode 擴張：兩族旗標歸群

> **旗標名不是承諾。** 下面只依名稱字面把同族旗標分堆，方便一眼看出這兩族在長什麼樣；除 `SERVER` 已升第 3 階外，每個旗標仍是第一階（只有名字），行為、用途、會不會出貨都不知道。版本與首見日以上方追蹤表為準。

**`CLAUDE_CODE_AUTO_MODE_*`（9 個，1 個已消失）**
- **名稱帶 `EMAIL`**：`EMAIL_SENDER_TURN`、`EMAIL_SENDER_REPLY_TURN`，同於 2.1.306（10-21）出現。
- **名稱帶 `THREAD`**：`THREAD_ASK_HELD`（2.1.308，10-22）、`COMPACT_THREAD_RULE`（2.1.299，10-14）。
- **名稱帶 `REMOTE`／`SERVER`**：`REMOTE_BROWSER`（2.1.304，10-19）、`SERVER`（2.1.262–2.1.272 跨版回填；已升 3 階，見追蹤表）。
- **其他單獨名稱**：`TIER`、`HEARTH_MEMBER_RELAY_ROWS`，同於 2.1.286（10-01）出現。
- **已消失**：`CANDIDATE_WORDING`（2.1.284 出現，2.1.286 消失，列 4 階）。

**`CLAUDE_CODE_CCR_*`（9 個含 1 個已消失；另 `WEBSEARCH_CCR_PROXY_FAST` 名稱含 CCR）**
- **名稱帶 `EARLY`**：`EARLY_REMOTE_CONNECT`（2.1.281）、`EARLY_PLUGINS_SYNC`（2.1.286）、`EARLY_SKILLS_SYNC`（2.1.287）、`EARLY_SYNC_AFTER_SETTINGS_REFUSAL`（2.1.306）。
- **名稱帶 `EVENT`／`POOL`／`MIGRATIONS`／`RESCAN`**：`EVENT_FLUSH_POLICY`（2.1.306）、`OWN_CONNECTION_POOL`（2.1.309）、`SKIP_FRESH_MIGRATIONS`、`FOLD_FIRST_TURN_RESCAN`（均 2.1.287）。
- **名稱含 CCR 的搜尋類**：`WEBSEARCH_CCR_PROXY_FAST`（2.1.282，前綴非 `CCR_`）。
- **已消失**：`CCR_LAZY_SUBAGENT_HYDRATE`（2.1.262–2.1.272 之間）。

## 代號旗標

兩個字拼成的名字，像內部實驗代號，看得出有東西、看不出是什麼。只記出現與消失，不解讀。

| 旗標 | 動靜 |
|---|---|
| `CLAUDE_CODE_JOYFUL_DOVE` | 2.1.336（12-03）出現 |
| `CLAUDE_CODE_MARL_SORREL` | 2.1.336（12-03）出現 |
| `CLAUDE_CODE_QUIET_GIRAFFE` | 2.1.333（11-30）出現 |
| `CLAUDE_CODE_WOBBLY_TOUCAN` | 2.1.333（11-30）出現 |
| `CLAUDE_CODE_ELEGANT_MIST` | 2.1.331（11-23）出現 |
| `CLAUDE_CODE_PEPPY_STARLIGHT` | 2.1.328（11-19）出現 |
| `CLAUDE_CODE_CRYPTIC_HORIZON` | 2.1.319（11-06）出現 |
| `CLAUDE_CODE_DEEP_TWILIGHT` | 2.1.317（11-03）出現 |
| `CLAUDE_CODE_FIZZY_GROVE` | 2.1.317（11-03）出現 |
| `CLAUDE_CODE_WITTY_DEWDROP` | 2.1.308（10-22）出現 |
| `CLAUDE_CODE_DAPPER_CUPCAKE` | 2.1.301（10-16）出現 |
| `CLAUDE_CODE_SNAPPY_PELICAN` | 2.1.296（10-10）出現 |
| `CLAUDE_CODE_CALM_MOCHI` | 2.1.289–2.1.291（跨版回填）出現 |
| `CLAUDE_CODE_CURRIED_TRINKET` | 2.1.289–2.1.291（跨版回填）出現 |
| `CLAUDE_CODE_HARMONIC_RIDDLE` | 2.1.289–2.1.291（跨版回填）出現 |
| `CLAUDE_CODE_RIPPLING_TULIP` | 2.1.289–2.1.291（跨版回填）出現 |
| `CLAUDE_CODE_STREAMED_BUMBLEBEE` | 2.1.289–2.1.291（跨版回填）出現 |
| `CLAUDE_CODE_WHIMSICAL_ELEPHANT` | 2.1.284（09-28）出現 |
| `CLAUDE_CODE_ELEGANT_MEADOW` | 2.1.282（09-25）出現 |
| `CLAUDE_CODE_SQUISHY_NEWT` | 2.1.282（09-25）出現；2.1.301（10-16）消失 |
| `CLAUDE_CODE_PARSED_WILLOW` | 2.1.278（09-19）出現 |
| `CLAUDE_CODE_POLISHED_DEWDROP` | 2.1.262–2.1.272 之間出現 |
| `CLAUDE_CODE_SLEEPY_SNOWFLAKE` | 2.1.262–2.1.272 之間出現 |
| `CLAUDE_CODE_CARVED_SLATE` | 2.1.262–2.1.272 之間消失 |
| `CLAUDE_CODE_DAPPER_LAGOON` | 2.1.276–2.1.278 之間消失 |
| `CLAUDE_CODE_GAULT_KESTREL` | 2.1.262–2.1.272 之間消失 |
| `CLAUDE_CODE_WALNUT_SPIRE` | 2.1.262–2.1.272 之間消失 |
| `CLAUDE_CODE_PARCHMENT_FERN` | 2.1.284–2.1.285 之間消失（首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表） |

## 已消失

- `CLAUDE_CODE_FORCE_SANDBOX`（2.1.299–2.1.300 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）
- `CLAUDE_CODE_INTRO_FRAME`（2.1.294–2.1.295 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）
- `CLAUDE_CODE_DIR_SYNC_DISABLE_ANCHORING`、`CLAUDE_CODE_DIR_SYNC_ENGINE`、`CLAUDE_CODE_DIR_SYNC_FFWD`（2.1.284–2.1.285 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）
- `CLAUDE_CODE_DIR_SYNC_GIT`、`CLAUDE_CODE_DIR_SYNC_STREAM`、`CLAUDE_CODE_DISABLE_DIR_SYNC`（同批消失，同屬 `DIR_SYNC` 家族，首見版本早於本頁追蹤範圍）
- `CLAUDE_CODE_ENABLE_NARRATION`（2.1.283–2.1.284 之間，首見版本早於本頁基線，未曾單獨列於追蹤表）
- `CLAUDE_CODE_CCR_LAZY_SUBAGENT_HYDRATE`（2.1.262–2.1.272 之間）
- `CLAUDE_CODE_HOLD_UNANSWERED_PARKED_PERMISSION`（2.1.274–2.1.276 之間，首見版本早於本頁基線，未曾單獨列於追蹤表）
- `CLAUDE_CODE_RETIRE_UNANSWERED_PARKED_PERMISSION`（2.1.274–2.1.276 之間，首見版本早於本頁基線，未曾單獨列於追蹤表）
- `CLAUDE_CODE_ADOPT_UNDERIVABLE_PARKED_PERMISSION`（2.1.306–2.1.308 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）
- `CLAUDE_CODE_SPARE_KEEPS_BOOT_SESSION_ID`（2.1.326–2.1.327 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）
- `CLAUDE_CODE_ARTIFACT_PREVIEW`（2.1.336–2.1.337 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）
- `CLAUDE_CODE_ARTIFACT_ROOM`（2.1.336–2.1.337 之間消失，首見版本早於本頁追蹤範圍，未曾單獨列於追蹤表）

## 相關實體

- [[entities/claude-code]]：Claude Mods／Function Hooks 的已知問題與版本紀錄住那裡
- [[feature-radar]]：升到第 4 階出貨的功能會進雷達

## 時序

> 2.1.341、2.1.346、2.1.347、2.1.348、2.1.351 五版（12-10～12-17）沒有可確定的新旗標名，不另列。

%% 維運備忘（不上讀者正文）：2.1.341～2.1.351 五版旗標清單無法判讀、未列入追蹤表的原始紀錄——
- 2026-12-17：2.1.351 旗標清單連續第五版異常：6 候選中 2 個黏連且混入已知名稱（`ADOPT_MCP`、`MARL_SORREL`），本輪不列入追蹤表
- 2026-12-16：2.1.348 旗標清單連續第四版異常（同 2.1.341／2.1.346／2.1.347）：多筆名稱黏連，本輪仍不列入追蹤表
- 2026-12-15：2.1.347 旗標清單連續第三版異常（同 2.1.341／2.1.346）：黏連且混入泛用環境變數名（`CDPATH`、`COMSPEC` 等），本輪不列入追蹤表
- 2026-12-12：2.1.346 旗標清單連續第二版異常，同 2.1.341：黏連且片段含表內舊旗標名（`MCP_SERVE_TOOL_OUTPUT` 等），本輪不列入追蹤表
- 2026-12-10：2.1.341 的旗標清單原始資料多筆名稱黏連、難以切分辨識（含消失旗標數達 728，遠高於以往每版個位數的量級），本輪不列入追蹤表，待資料恢復正常再補
%%

| 日期 | 事件 |
|---|---|
| 2026-12-22 | 2.1.355 新增 1 個第一階旗標 `COORDINATOR_EXTRA_TOOLS`；這版新增名單不完整，只列名字確定的 |
| 2026-12-20 | `AUTO_MODE_SERVER`、`ENABLE_DEPRECATED_ADVISOR` 依官方文件升 3 階；依官方 12-15 公告補列 `EXPERIMENTAL_MCP_EVENTS` |
| 2026-12-18 | 2.1.353 新增 2 個第一階旗標 `AGENT_VIEW_RELAUNCH`、`ENABLE_DEPRECATED_ADVISOR`；這版新增名單不完整，只列名字確定的 |
| 2026-12-18 | `DISABLE_MCP_TASKS` 升 3 階：官方 12-14 公告 MCP Tasks beta；2.1.352 新增名單不完整，只列入 1 個名字確定的 |
| 2026-12-06 | 2.1.337 新增 11 個第一階候選旗標（名單見追蹤表）；消失 3 個 artifact 旗標，`ARTIFACT_PREVIEW_EMULATOR` 列 4 階、另 2 個首見早於範圍；僅命中來源自身，暫不升二階 |
| 2026-12-04 | 2.1.336 新增 15 候選旗標，14 個已知名稱：10 第一階＋2 代號旗標；2 設定類條目誤列不入表；對帳僅命中來源條目自身，暫不升第二階 |
| 2026-12-03 | 2.1.335 新增 3 個第一階候選旗標（名單見追蹤表），無代號旗標；消失 1 個（`PROJECT_DOC_LOOK_TIMEOUT_MS`，逾時類設定旗標，依蒐集邊界過濾不入表）；對帳僅命中來源條目自身，暫不升第二階 |
| 2026-12-01 | 2.1.334 新增 8 個第一階候選旗標（名單見追蹤表），無代號旗標；本輪無消失旗標；對帳僅命中來源條目自身，暫不升第二階 |
| 2026-11-30 | 2.1.333 新增 13 個候選旗標：11 第一階＋2 代號旗標（`QUIET_GIRAFFE`、`WOBBLY_TOUCAN`）；另 3 設定類不列；原料未列消失旗標；對帳僅命中來源條目與日報鏡像，暫不升第二階 |
| 2026-11-25 | 2.1.332 新增 6 個第一階候選旗標（名單見追蹤表），無代號旗標；消失 1 個（`MCP_SERVE_MEMORY_WALKS_DEADLINE_MS`，逾時類設定旗標，依蒐集邊界過濾不入表）；對帳僅命中來源條目自身，暫不升第二階 |
| 2026-11-23 | 2.1.331 新增 13 候選旗標（11 名；1 代號）；`DISABLE_SHIP`、`DISABLE_DESKTOP_SHIP` 與 Claude Ship 名稱吻合升 3 階；其餘 8 第一階，僅命中來源條目 |
| 2026-11-21 | 2.1.330 新增 10 個第一階候選旗標（名單見追蹤表），無代號旗標；1 設定類不列；本輪無消失旗標；對帳僅命中來源條目自身，暫不升第二階 |
| 2026-11-20 | 2.1.329 新增 7 個第一階旗標（名單見追蹤表）；消失 8 個皆測試用旗標（`MOCK_TRIAL`、`TEST_FORCE_DENY` 等），先前已過濾未入表；對帳僅命中自身條目 |
| 2026-11-19 | 2.1.328 新增 8 個候選旗標：7 第一階＋代號旗標 `PEPPY_STARLIGHT`；消失 1 個：`CCR_SKIP_NEEDLESS_STARTUP_READS`（首見 2.1.323）列 4 階；僅命中來源條目，暫不升二階 |
| 2026-11-18 | 2.1.327 新增 10 個第一階候選旗標；2 設定類不列；消失 2 個：`CONSENT_POINTERLESS`、`SPARE_KEEPS_BOOT_SESSION_ID`；僅命中來源條目，暫不升二階 |
| 2026-11-17 | 2.1.326 新增 13 候選旗標，10 個已知名稱中 8 個入表（名單見追蹤表）；2 設定類不列、3 個名稱原料截斷無法登記；無消失；對帳僅命中自身條目 |
| 2026-11-14 | 2.1.325 新增 2 個第一階旗標（`DISABLE_EXPORTED_VARIABLE_PROMPT`、`MCP_APPS_NO_TOOL_ROUTE`）；1 設定類不列；對帳僅命中自身條目 |
| 2026-11-13 | 2.1.323 新增 13 候選旗標（9 設定類不列，消失 1，原未列表）；同日 Release 宣布 Code Mode，`EXPERIMENTAL_CODE_MODE` 系列升 3 階 |
| 2026-11-09 | 2.1.321（自 2.1.319 起）新增 11 個第一階候選旗標（名單見追蹤表），無代號旗標；2 設定類不列；本輪無消失旗標；對帳僅命中來源條目自身，不算獨立佐證 |
| 2026-11-06 | 2.1.319 新增 13 個候選旗標：12 第一階（名單見追蹤表）＋代號旗標 `CRYPTIC_HORIZON`；1 設定類不列；本輪無消失旗標；對帳僅命中來源條目自身，不算獨立佐證 |
| 2026-11-04 | 2.1.318 新增 12 個第一階候選旗標（名單見追蹤表），無代號旗標；4 設定類不列；`ENABLE_CONFIG_MISSING_READ_GUARD`（首見 2.1.317）消失列 4 階；對帳僅命中來源條目自身 |
| 2026-11-03 | 2.1.317 新增 12 旗標＋2 代號（名單見追蹤表）；3 設定類不列；`LAZY_ENV_GETTERS` 消失列 4 階；對帳僅命中來源與日報鏡像 |
| 2026-10-30 | 2.1.314（自 2.1.312 起）新增 7 個第一階候選旗標（名單見追蹤表）；另 1 個設定類旗標依蒐集邊界不列；對帳僅命中來源條目自身，不算獨立佐證 |
| 2026-10-28 | 2.1.312 新增候選旗標 `CLAUDE_CODE_HOST_GUARDS_ARTIFACTS_MCP`；`MCP_HANDED_LISTINGS`（首見 2.1.311）消失，列 4 階；僅命中來源與日報鏡像 |
| 2026-10-27 | 2.1.311 新增 15 個第一階候選旗標（名單見追蹤表）；`TOOL_CONTAINER_PLUGINS_NAMED`（首見 2.1.310）消失，列 4 階；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-24 | 2.1.310 新增 4 個第一階候選旗標（見摘要）；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-23 | 2.1.309 新增 4 個第一階候選旗標（見摘要）；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-22 | 2.1.308 新增 6 個第一階候選旗標＋代號旗標 `WITTY_DEWDROP`；`ADOPT_UNDERIVABLE_PARKED_PERMISSION` 消失（首見早於追蹤範圍）；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-21 | 2.1.306 新增 6 個候選旗標（見摘要）；`SETTLE_TOUCHED_FILES` 消失列 4 階；對帳僅命中來源條目，不算獨立佐證 |
| 2026-10-19 | 2.1.304 新增 11 個第一階候選旗標（名單見追蹤表）；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-17 | 2.1.302 新增 2 個第一階候選旗標：`ALLOW_OTHER_MODELS`、`MCP_SERVE_WORKSPACE_ROOT`；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-16 | 2.1.301 新增 1 候選旗標＋代號旗標 `DAPPER_CUPCAKE`；`SQUISHY_NEWT` 消失；對帳僅命中來源條目 |
| 2026-10-15 | 2.1.300 新增 4 候選旗標（PDF 頁數上限、隱藏伺服器名稱、訊息快取 TTL）；`FORCE_SANDBOX` 消失；對帳僅命中來源條目，不算獨立佐證 |
| 2026-10-10 | 2.1.296 新增 4 候選旗標：3 第一階（名單見追蹤表）＋代號旗標 `SNAPPY_PELICAN`；`ARTIFACT_TEXT_VARIANT`（首見 2.1.281）消失，列 4 階；對帳僅命中來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-09 | 2.1.295 新增 5 個候選旗標（見追蹤表）；`ARTIFACT_FIVE_CLASS_ASKS` 消失列 4 階、`INTRO_FRAME` 同批消失；對帳僅命中自身條目，不算獨立佐證 |
| 2026-10-08 | 2.1.294 新增 1 個第一階候選旗標 `CLAUDE_CODE_DESKTOP_SKILL_SWITCHES`；`build_flags_mentions.py` 對帳 2 筆，命中僅來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-07 | 2.1.292 新增 4 個第一階候選旗標（名單見追蹤表）；`build_flags_mentions.py` 對帳 4 個，命中僅來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-06 | 2.1.289–2.1.291（跨版回填比對）累積新增 18 個旗標（5 代號＋13 一般候選，名單見追蹤表）；`build_flags_mentions.py` 對帳 18 個，命中僅來源條目與日報鏡像，不算獨立佐證 |
| 2026-10-03 | 2.1.288 新增 7 個旗標；`DISABLE_STRUCTURED_OUTPUTS` 升第 4 階已出貨；其餘 6 個第一階（名單見追蹤表）；對帳僅命中自身條目，不算獨立佐證 |
| 2026-10-02 | `ENABLE_FUNCTION_HOOKS` 升第 4 階：v2.1.287 出貨為「Claude Mods」，已回報 [[feature-radar]] 新增；同版新增 7 個第一階候選旗標（名單見追蹤表） |
| 2026-10-01 | 2.1.286 新增 8 個第一階候選旗標（名單見追蹤表）；另 2 個設定類旗標依蒐集邊界不列；`AUTO_MODE_CANDIDATE_WORDING`（首見 2.1.284）消失，列 4 階；對帳僅命中自身條目，不算獨立佐證 |
| 2026-09-30 | 2.1.285 新增 9 候選旗標，`DISABLE_WEB_FETCH` 升 4 階已出貨；消失 7 個（`DIR_SYNC` 家族 6＋代號旗標），皆早於追蹤範圍 |
| 2026-09-28 | 2.1.284 新增 4 個第一階旗標＋代號旗標 `WHIMSICAL_ELEPHANT`（名單見追蹤表）；`COMMIT_BETWEEN_KEYS` 列 4 階、`ENABLE_NARRATION` 消失；不算獨立佐證 |
| 2026-09-25 | 2.1.282 新增 8 個第一階旗標＋2 個代號旗標（`ELEGANT_MEADOW`、`SQUISHY_NEWT`）；`OCHRE_KITE`（首見 2.1.273）消失，依來源條目消失清單列 4 階；對帳僅命中自身條目，不算獨立佐證 |
| 2026-09-24 | 2.1.281 新增 9 個第一階旗標（名單見追蹤表）；同批 1 個設定類旗標依蒐集邊界不列；對帳僅命中自身條目，不算獨立佐證 |
| 2026-09-15 | 建頁。基線 2.1.272；回填 2.1.261→2.1.272 十日差；`ENABLE_FUNCTION_HOOKS` 以 issue #91870 為證據列第 3 階 |
| 2026-09-16 | review 後修正：黏字清理（原「已消失」誤列 `GOAL_CHECKIN_MINUTES0`，實為位元組黏字）、過濾改 token 式、第 3 階列補連結與提及人數 |
| 2026-09-16 | 2.1.273 新增 3 個第一階旗標：`BRIDGE_CHILD_MACHINE_SETTINGS`、`GATEWAY_HINT_HEADERS`、`OCHRE_KITE`；對帳僅命中自身條目與日報鏡像，不算獨立佐證 |
| 2026-09-17 | 2.1.274 新增 6 個第一階旗標（名單見追蹤表）；對帳僅命中自身條目與日報鏡像，不算獨立佐證 |
| 2026-09-18 | 2.1.276 新增 2 旗標，消失 2 個；對帳僅命中自身條目，不算獨立佐證 |
| 2026-09-19 | 2.1.278 新增 3 第一階旗標（含代號旗標 `PARSED_WILLOW`），代號旗標 `DAPPER_LAGOON` 消失；對帳僅命中自身條目與日報鏡像，不算獨立佐證 |
