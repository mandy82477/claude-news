---
page: "entities/claude-personal-finance"
kind: "entity"
type: "feature"
status: "beta"
domain: "🛠️ 工具/功能"
last_updated: "2026-12-20"
last_news_update: "2026-12-20"
status_main: "beta"
matrix_role: "功能"
days_since_news: 11
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 11
inbound_links: 4
attribution_count: 8
attribution_last: "2026-12-20"
top_source: "google-news"
pending_count: 0
pending_overdue: 0
pending_next_review: null
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude Personal Finance

讓使用者連結銀行、信用卡、貸款與投資帳戶，供 Claude 直接分析消費狀況的 beta 功能，2026-11-05 推出。

**類型：** feature
**狀態：** beta
**領域：** 🛠️ 工具/功能
**對照角色：** 功能（Claude App 專屬）
**首次出現：** 2026-11-05
**最後更新：** 2026-12-20
**最後新聞更新：** 2026-12-20

> **最新動態**（2026-12-20）
> 新增隱私模式（beta，2026-12-18 公告）：開啟後在他人在旁時隱藏帳戶餘額，聊天紀錄本身不受影響；網頁／桌面版於三個點選單開啟，手機於設定內開啟。

---

## 現況

**隱私模式（beta，2026-12-18 新增）**：Personal Finance 新增隱私模式，開啟後會在他人在旁時隱藏帳戶餘額，但對話紀錄本身不受影響；網頁／桌面版走 Personal Finance 右上三個點選單開啟，iPhone／Android 於 Personal Finance > Settings > Privacy mode 開啟，開啟期間仍可個別顯示餘額（[Changelog](https://claude.com/changelog/personal-finance-privacy-mode)，2026-12-20 查證）。

Anthropic 於 2026-11-05 推出 **Personal Finance** beta，讓使用者把銀行、信用卡、貸款與投資帳戶連結進 Claude，由 Claude 直接分析使用者的消費狀況；Reuters、TechCrunch、9to5Mac 同日報導，TechCrunch 說明這讓 Claude 能直接分析使用者的消費狀況。Claude Help Center release notes 同日新增對應段落（查證 2026-11-06），原文片段：「We're rolling out Personal Finance, a beta that lets you link your bank, credit card, loan, and investment accounts to Claude」（官方原文於此處截斷，完整說明未載）。

**目前只能確認這些（細節未載）：** 功能名稱、推出日期、帳戶串接的四個類別（銀行、信用卡、貸款、投資）、Claude 可用這些資料分析消費、**明確不提供投資建議**（Yahoo Finance，2026-11-07）、**存取為唯讀、不能轉帳或操作資金、不收廣告費用與代銷佣金**（官方公告，2026-12-04）。**尚未確認：** 適用方案（Free／Pro／Max／Team／Enterprise）、串接機構範圍、是否僅限美國、關閉／解除授權方式；官方文件尚未查到完整頁面。

## 熱度與試用價值

| 項目 | 評分 |
|------|------|
| 社群熱度 | 🔥🔥🔥 |
| 試用價值 | ⏳ 觀望 |
| 最適合 | 待社群實測與官方完整說明後補齊 |
| 不適合 | 在意銀行帳戶存取範圍、尚未讀過官方說明的人先別急著連結 |

> 首日僅官方文件變動與媒體同步報導，尚無社群操作心得與安全審視；詳細最新熱度見 [[feature-radar]]

## 使用指南

官方公告未附操作路徑截圖或步驟說明，待補；考慮開啟者應先讀 [Claude Help Center release notes](https://support.claude.com/en/articles/12138966-release-notes) 掌握存取範圍再決定是否啟用。

## 核心功能

- **帳戶連結**：銀行、信用卡、貸款、投資帳戶四類，官方未附完整清單或支援機構範圍。
- **消費分析**：連結後 Claude 可直接分析使用者的消費狀況（TechCrunch 說明，官方原文未附細節）。
- **不提供投資建議**（Yahoo Finance，2026-11-07）：功能定位為消費分析工具，明確劃出與理財顧問的界線；是否逐日報導方自行歸納或有官方原文佐證未載。
- **唯讀存取、不收廣告費用、不代銷金融商品**（[官方公告](https://claude.com/resources/articles/introducing-personal-finance-in-claude)，2026-12-04）：官方明確聲明 Personal Finance 不能轉帳或操作資金，亦不透過此功能收取廣告費或代銷金融商品佣金。
- **隱私模式**（beta，[Changelog](https://claude.com/changelog/personal-finance-privacy-mode)，2026-12-18）：在他人在旁時隱藏帳戶餘額，聊天紀錄不受影響；網頁／桌面版三個點選單、手機版 Settings 內開啟，開啟後仍可個別顯示餘額。

## 相關議題

- [[entities/claude-code]]：同日官方文件批次更新另含 Claude Code 2.1.319 與 SDK 異動，屬同批但不同功能，分列追蹤。

## 參考來源

- [Claude Changelog：Privacy mode for Personal Finance is now available](https://claude.com/changelog/personal-finance-privacy-mode)（2026-12-18，2026-12-20 查證）
- [Claude Help Center release notes](https://support.claude.com/en/articles/12138966-release-notes)（官方文件變更偵測，2026-11-06 查，非新聞報導）
- Google News／Reuters「Anthropic rolls out personal finance feature for Claude」（2026-11-05，僅標題可用）
- Google News／TechCrunch「Claude can now analyze your spending with its new Personal Finance tool」（2026-11-05，僅標題可用）
- Google News／9to5Mac「Anthropic upgrades Claude with new Personal Finance feature」（2026-11-05，僅標題可用）
- Google News／Yahoo Tech「Anthropic Just Gave Claude Access to Your Bank Accounts – Here's What It Can See」（2026-11-06，僅標題可用，無新增細節，同一事件追加媒體）
- Google News／Yahoo Finance「Anthropic's Claude Can Now Link Bank Accounts and Analyze Transactions But Won't Offer Investment Advice」（2026-11-07，僅標題可用）
- [官方公告：Introducing Personal Finance in Claude](https://claude.com/resources/articles/introducing-personal-finance-in-claude)（HN Repo Bridge，200 分，2026-12-04）
- [[news/2026-11-06]]
- [[news/2026-11-07]]

## 歷史記錄

| 日期 | 事件 |
|------|------|
| 2026-12-18 | 新增隱私模式（beta）：他人在旁時隱藏帳戶餘額，聊天紀錄不受影響（[Changelog](https://claude.com/changelog/personal-finance-privacy-mode)）。 |
| 2026-12-04 | 官方完整公告確認存取唯讀、不能轉帳或操作資金，且不收廣告費用、不代銷金融商品（[官方公告](https://claude.com/resources/articles/introducing-personal-finance-in-claude)，HN Repo Bridge 200 分）。 |
| 2026-11-07 | Yahoo Finance 報導明確界線：可連結銀行、信用卡與投資帳戶分析消費，但不提供投資建議。 |
| 2026-11-05 | 建頁。Anthropic 推出 Personal Finance beta：可連結銀行／信用卡／貸款／投資帳戶供分析消費；Reuters、TechCrunch、9to5Mac 同日報導，Help Center 同步新增段落。 |
