---
paths:
  - "src/news_aggregator/**"
  - "src/news_aggregator/sources/topic_watch.json"
---
# 蒐集範圍與目標讀者

新增／修改 source、調整收錄門檻、改日報選材規則時讀此檔。

**判斷標準（唯一判準）：**
> 這份資料能幫助**需要深度與穩定資訊的工程師**更了解 Claude / Anthropic 生態系嗎？若否，不收錄。

---

## 目標讀者

- **Claude Code 重度使用者**：想第一時間知道有什麼新功能、值不值得用，不用自己刷 HN。
- **AI 系統開發者**：在建 agent 或工作流，想知道社群驗證了什麼、踩過哪些坑、最近在討論什麼。
- **Anthropic 生態追蹤者**（條件收錄）：政策／融資／合作只在會改變工程師決策時收：定價、可用性、法規強制、供應商鎖定。

## 蒐集範圍

| 類型 | 內容 |
|------|------|
| **官方核心** | GitHub Changelog、SDK / API 迭代、定價結構變化、Anthropic 公告 |
| **社群實測** | 工程師驗證過的工作流模式、agent 設計、正在討論的新功能與替代方案、Bug 回報（HN / dev.to）；Reddit 已停止對外供料，社群熱度由週報的網路搜尋補 |
| **生態動態** | 融資、大型企業合作（AWS / Google）、政策趨勢、周邊工具——**只收會改變工程師決策的那些**：定價、可用性、法規強制、供應商鎖定。純資本敘事與市場觀感不收 |
| **專頁定向** | 為特定 wiki 專頁定向抓取的少量條目（`src/news_aggregator/sources/topic_watch.json`； 另含 `src/news_aggregator/sources/blogroll.json` 帶 `topic` 的各家 AI 廠商官方 blog／changelog，每 feed 每次至多 3 則），判準是「對該專頁有無價值」而非標題是否提及 Claude／Anthropic；廠商發布另加一道「會不會改變用 Claude 的人的選型、帳單、可用性或能力對比」的判斷，無衝擊不寫 |
| **存量盤點** | 已成名但本庫從未報導過的 GitHub repo，每日至多 3 則補進（`src/news_aggregator/sources/github_releases.py` C 窗，2026-09-25 由 2 調為 3）。含 Agent Skills 生態——SKILL.md 是 Anthropic originated 的格式，該生態整體屬 Claude 生態，但多數 repo 的描述不含 claude 字樣 |
| **出貨前訊號** | 每個新版 Claude Code 程式本體裡新增／消失的 `CLAUDE_CODE_*` 旗標（`src/news_aggregator/sources/build_flags_watch.py`，每版至多 1 則）。名字不是承諾，只進 `wiki/topics/claude-code-experimental.md` 的第一階，升階要證據；設定類旗標不列 |
| **使用者提問** | 使用者在對話中點名的事實（工具、事件、疑問），**經主編以 web 工具查證一手來源後**直接沉澱進 wiki，不經日報。紀律：查證是入場券（未查證只能標懸置）、寫入必標「查證日＋來源連結」、歸因 slug `user-query`、`wiki/log.md` Query 條目為溯源記錄。此通道證據等級不低於日報——入口即主編查證，記者通道反而無 web 工具 |

## 不收錄

- X / Discord 即時訊號（社交平台秒級爆料；26–30 小時延遲是設計取捨，非缺陷）
- NDA 保護下的企業非公開資訊
- 與 Claude / Anthropic 無直接關聯的通用 AI 新聞（**例外**：wiki 專頁定向抓取，見上表「專頁定向」——該通道有數量上限且在日報獨立成區，不混入正文六區塊）
- Agent Skills 生態以外、與 Claude 無關的 agent 工具存量（存量盤點通道綁定五條 scope（2026-09-25 加 `skills in:name`），不是通用 GitHub 熱門榜；scope 清單見 `src/news_aggregator/sources/github_releases.py` 的 `_INVENTORY_SCOPES`）
- 無技術內容的純行銷稿
- **同一事件的媒體覆述**——已有一則講完的，其餘不收。爬蟲 dedup 只合併「同一則」，合併不了「同一事件不同角度」；2026-09-11 媒體區 8 條裡 7 條是同一份威脅情報報告的不同覆述，而今日聚焦第一條已經講完了

## 新增來源的做法

繼承 `BaseSource`，實作 `fetch() -> list[FeedItem]`，在 `src/news_aggregator/main.py` 的 `sources` 列表加入即可。來源特性補丁（互動門檻、可比性註記）住 `data/source_registry.json`，不寫進規則檔。
