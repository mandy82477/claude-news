---
page: "topics/skill-interest-watch"
kind: "topic"
status: "ongoing"
domain: "🌐 社群"
last_updated: "2026-12-25"
last_news_update: "2026-12-25"
update_freq: "🗓️ 每日快照（機器產出；「本週竄升」以七日星數差計）"
status_main: "ongoing"
days_since_news: 0
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 0
inbound_links: 11
attribution_count: 0
attribution_last: null
top_source: null
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# 社群工具規模榜

**狀態：** ongoing
**開始日期：** 2026-09-02
**領域：** 🌐 社群
**更新頻率：** 🗓️ 每日快照（機器產出；「本週竄升」以七日星數差計）
**最後更新：** 2026-12-25
**最後新聞更新：** 2026-12-25

> **本頁是什麼**（快照 2026-12-25）
> - **這頁是什麼**：各類社群工具在 GitHub 上現在誰最大、本週誰在漲（6 類可用 GitHub 辨識，每日快照）。
> - **該裝哪個**：看 [[topics/community-tech-tools]]「我卡在這裡」決策表——有人判斷過，帶證據等級與判定日；那頁另有 30 列工具目錄。
> - **星數是規模不是品質**：本頁不做推薦；每類底下的「本庫判斷 →」直接連到那頁對應的症狀列。
> - **🧭**：該 repo 在社群工具目錄已有判斷，點過去看結論。

---

## 各類別：本庫判斷＋規模榜

| 欄 | 意思 |
|---|---|
| 本庫判斷 | 該類別對應的 tools 決策表症狀列，連過去看首選 |
| 目前前 5 | 該類別 GitHub 搜尋命中的 repo 依星數排序，星數為快照當日值 |
| 本週竄升 | 七日內星數增量 ≥ 200 者，依增量排序；資料來自本庫每日記錄的星數 |
| 📰 | 本庫日報已報導過 |
| 🧭 | 決策表或工具目錄已有判斷 |

> 榜依 GitHub 描述機械比對，偶有跨類誤收（同一 repo 出現在兩類、或非本類工具混入）；星數與分類皆非推薦。

## A. 開發實務（按流程階段，對應 [[topics/coding-workflow-guide]]）

### 專案設定／CLAUDE.md 生成（對應 [[topics/coding-workflow-guide]] 第 1 段）

**本庫判斷**：標 🧭 者的判斷見 [[topics/community-tech-tools]] Skills 速查或工具目錄

| 目前前 5 | ★ | 一句話 |
|---|---|---|
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) 🧭 📰 | 243,093 | A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's o… |
| [drona23/claude-token-efficient](https://github.com/drona23/claude-token-efficient) | 6,369 | One CLAUDE.md file. Keeps Claude responses terse. Reduces output verbosity on heavy workf… |
| [gadievron/raptor](https://github.com/gadievron/raptor) | 4,145 | Raptor turns Claude Code into a general-purpose AI offensive/defensive security agent. By… |
| [centminmod/my-claude-code-setup](https://github.com/centminmod/my-claude-code-setup) | 2,786 | Shared starter template configuration and CLAUDE.md memory bank system for Claude Code |
| [BayramAnnakov/claude-reflect](https://github.com/BayramAnnakov/claude-reflect) | 2,049 | A self-learning system for Claude Code that captures corrections, positive feedback, and… |

| 本週竄升 | 七日增量 | ★ 現值 |
|---|---|---|
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | +1,263 | 243,093 |

### codebase 探索與理解（對應 [[topics/coding-workflow-guide]] 第 2a 段）

**本庫判斷 →** 見 [[topics/community-tech-tools]]「接手沒碰過的大 repo，agent 讀不懂」列

| 目前前 5 | ★ | 一句話 |
|---|---|---|
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) 🧭 📰 | 164,795 | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowle… |
| [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) 🧭 📰 | 97,609 | Graphs that teach > graphs that impress. Turn any code into an interactive knowledge grap… |
| [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) 🧭 📰 | 81,119 | Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gem… |
| [getzep/graphiti](https://github.com/getzep/graphiti) | 33,908 | Build Real-Time Knowledge Graphs for AI Agents |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) 📰 | 17,322 | Self-organizing AI second brain for Obsidian + Claude Code. Drop any source and Claude re… |

| 本週竄升 | 七日增量 | ★ 現值 |
|---|---|---|
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | +2,509 | 164,795 |
| [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | +723 | 97,609 |
| [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) | +719 | 81,119 |
| [Bennettxai/FounderOS](https://github.com/Bennettxai/FounderOS) | +309 | 2,268 |
| [getzep/graphiti](https://github.com/getzep/graphiti) | +252 | 33,908 |

### 規劃與拆解（對應 [[topics/coding-workflow-guide]] 第 3 段）

**本庫判斷**：本庫尚無判斷（榜上無 🧭 條目）——星數不是推薦，裝前自行查證

| 目前前 5 | ★ | 一句話 |
|---|---|---|
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 77,812 | Spec-driven development (SDD) for AI coding assistants. |
| [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) 📰 | 64,002 | A light-weight and powerful meta-prompting, context engineering and spec-driven developme… |
| [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) | 12,587 | Spec-driven workflow that takes AI coding agents from plan to verified ship. Claude Code… |
| [gsd-build/gsd-2](https://github.com/gsd-build/gsd-2) | 7,706 | A powerful meta-prompting, context engineering and spec-driven development system that en… |
| [buildermethods/agent-os](https://github.com/buildermethods/agent-os) | 5,708 | Agent OS is a system for injecting your codebase standards and writing better specs for s… |

| 本週竄升 | 七日增量 | ★ 現值 |
|---|---|---|
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | +464 | 77,812 |

### 實作期攔錯（hook／lint／型別）（對應 [[topics/coding-workflow-guide]] 第 4 段）

**本庫判斷 →** 見 [[topics/community-tech-tools]]「CLAUDE.md 寫了它不聽」列

規模榜：無——這類需求無法用 GitHub 描述辨識（治理型需求是讀者講痛點的語言，在 HN／dev.to 全文不在 repo 描述），本庫不掛空榜。

### Code review（對應 [[topics/coding-workflow-guide]] 第 5 段）

**本庫判斷**：本類本庫不推薦單一工具——官方各入口的方案限制與計費見 [[topics/coding-workflow-guide]] 第 5 段；社群面做法（Read-Only Reviewer、跨模型互審）見 [[topics/community-tech-patterns]]

規模榜：無——這類需求無法用 GitHub 描述辨識（治理型需求是讀者講痛點的語言，在 HN／dev.to 全文不在 repo 描述），本庫不掛空榜。

### 測試與驗證（含 evidence-gated done）（對應 [[topics/coding-workflow-guide]] 第 6 段）

**本庫判斷 →** 見 [[topics/community-tech-tools]]「它說做完了，但根本沒做」列

規模榜：無——這類需求無法用 GitHub 描述辨識（治理型需求是讀者講痛點的語言，在 HN／dev.to 全文不在 repo 描述），本庫不掛空榜。

### 除錯與靜默失敗偵測（對應 [[topics/coding-workflow-guide]] 第 9 段）

**本庫判斷**：「感覺變笨，想先量測歸因」目前沒有成熟到可推薦單一工具，量測起點與訊號群見 [[topics/code-quality-decline]]

規模榜：無——這類需求無法用 GitHub 描述辨識（治理型需求是讀者講痛點的語言，在 HN／dev.to 全文不在 repo 描述），本庫不掛空榜。

### 規則維護：跟上改動＋不腐爛（CLAUDE.md）（對應 [[topics/coding-workflow-guide]] 第 7、8 段）

**本庫判斷**：標 🧭 者的判斷見 [[topics/community-tech-tools]] Skills 速查或工具目錄

| 目前前 5 | ★ | 一句話 |
|---|---|---|
| [tw93/Kami](https://github.com/tw93/Kami) | 12,894 | 👩‍🚒 Good content deserves good paper. Layout rules and templates that let AI agents expor… |
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | 11,863 | Rules for an AI coding agent to filter out generic AI-generated UI designs, text, and cod… |
| [WorldFlowAI/everything-claude-code](https://github.com/WorldFlowAI/everything-claude-code) | 7,794 | Claude Code toolkit - agents, commands, skills, rules, and hooks for productive AI-assist… |
| [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) 🧭 📰 | 7,681 | ASD-STE100 Simplified Technical English rules, repurposed as a Claude Code skill for rewr… |
| [Blazity/next-enterprise](https://github.com/Blazity/next-enterprise) | 7,472 | 💼 An enterprise-grade Next.js boilerplate for high-performance, maintainable apps. Built… |

| 本週竄升 | 七日增量 | ★ 現值 |
|---|---|---|
| [awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows) | +735 | 7,356 |
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | +258 | 11,863 |
| [ThreatDefence/agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections) | +235 | 2,506 |
| [WorldFlowAI/everything-claude-code](https://github.com/WorldFlowAI/everything-claude-code) | +230 | 7,794 |

## B. 治理（管 agent 的需求）

### multi-agent orchestration

**本庫判斷 →** 見 [[topics/community-tech-tools]]「多個 agent 在同一 repo 互相覆蓋」；「一堆 agent 在跑，看不到誰卡住」列

> 同名提醒：決策表首選已改名 ness（ness-dev/ness，原名 Harness，多 worktree 並行管理）；榜上的 revfactory/harness（設計 agent team 的 meta-skill）不是同一個專案，裝前認清 owner。

| 目前前 5 | ★ | 一句話 |
|---|---|---|
| [Yeachan-Heo/oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex) | 33,988 | OmX - Oh My codeX: Your codex is not alone. Add hooks, agent teams, HUDs, and so much mor… |
| [rowboatlabs/rowboat](https://github.com/rowboatlabs/rowboat) | 18,407 | Your agent team, in one group chat. |
| [NanmiCoder/cc-haha](https://github.com/NanmiCoder/cc-haha) 📰 | 15,922 | 本地优先的跨平台 Claude Code / AI Agent 桌面工作台：多 Agent 协作、Git Worktree、代码 Diff、技能市场、多模型、Computer U… |
| [MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI) | 10,623 | Open-source Python framework for AI agent teams. Run them in Telegram, Discord, Slack or… |
| [revfactory/harness](https://github.com/revfactory/harness) | 9,483 | A meta-skill that designs domain-specific agent teams, defines specialized agents, and ge… |

| 本週竄升 | 七日增量 | ★ 現值 |
|---|---|---|
| [future-agi/omega](https://github.com/future-agi/omega) | +3,201 | 5,122 |

### git／commit 衛生自動化

**本庫判斷 →** 見 [[topics/community-tech-tools]]「多個 agent 在同一 repo 互相覆蓋」列

規模榜：無——這類需求無法用 GitHub 描述辨識（治理型需求是讀者講痛點的語言，在 HN／dev.to 全文不在 repo 描述），本庫不掛空榜。

### LLM 知識庫／文件策展／知識傳承

**本庫判斷**：本庫尚無判斷（榜上無 🧭 條目）——星數不是推薦，裝前自行查證

| 目前前 5 | ★ | 一句話 |
|---|---|---|
| [Tencent/WeKnora](https://github.com/Tencent/WeKnora) | 40,021 | Open-source LLM knowledge platform: turn raw documents into a queryable RAG, an autonomou… |
| [TencentCloud/TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory) | 31,668 | TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations,… |
| [nashsu/llm_wiki](https://github.com/nashsu/llm_wiki) | 22,456 | LLM Wiki is a cross-platform desktop application that turns your documents into an organi… |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) 📰 | 17,322 | Self-organizing AI second brain for Obsidian + Claude Code. Drop any source and Claude re… |
| [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | 15,550 | Convert documentation websites, GitHub repositories, and PDFs into Claude AI skills with… |

| 本週竄升 | 七日增量 | ★ 現值 |
|---|---|---|
| [Tencent/WeKnora](https://github.com/Tencent/WeKnora) | +352 | 40,021 |

---

## 參考來源

- 該裝哪個（決策表與判斷）：[[topics/community-tech-tools]]（每週整理）
- 規模榜：GitHub Search API（依星數排序，每日快照）；「本週竄升」以本庫每日記錄的星數差計算，保留 60 天
- 類別與搜尋條件由維護者校準（每條 query 上線前實測命中；找不到有辨識力 query 的類別只印判斷，不掛空榜）
