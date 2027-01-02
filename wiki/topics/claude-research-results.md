---
page: "topics/claude-research-results"
kind: "topic"
status: "ongoing"
domain: "🤖 模型"
last_updated: "2026-12-27"
last_news_update: "2026-12-24"
status_main: "ongoing"
days_since_news: 9
parent: null
children: "[]"
page_role: "root"
days_since_news_subtree: 9
inbound_links: 20
attribution_count: 34
attribution_last: "2026-12-24"
top_source: "google-news"
pending_count: 7
pending_overdue: 0
pending_next_review: "2027-01-03"
pending_signalled: 0
staleness_exempt: null
signal: "健康"
generated_by: "scripts/gen_wiki_frontmatter.py"
---
# Claude 原創科研成果與驗證狀態

Claude 參與的科學與數學聲稱清單，逐項記錄是誰宣稱、有沒有經過同行審查或獨立驗證。

**狀態：** ongoing
**領域：** 🤖 模型
**開始日期：** 2026-08-11
**最後更新：** 2026-12-27
**最後新聞更新：** 2026-12-24
**蒐集邊界：** 只收 Anthropic 官方或媒體報導過的 Claude 科研／數學聲稱；第三方實驗室的獨立複驗只有在媒體報導時才會進來，漏收是常態。

> **最新動態**（2026-12-24）
> - **Conjectures 候選爭議**：哈佛研究者質疑候選 #163 細胞生物學有誤，為首宗具名學術質疑（Wccftech，12-22）。
> - **crypto-notes 規模曝光**：222 篇密碼學與數學筆記，幾乎每篇附 Lean 4 形式驗證；獨立研究者稱量太大，短時間難以逐篇覆核（symbolic.software，12-23）。

---

## 摘要

2026-12-22／23，兩件事考驗「聲稱快、驗證慢」：一名哈佛研究者質疑 Conjectures 候選 #163 有誤；`crypto-notes` 的 222 篇筆記被指量太大、短時間難以逐篇覆核。兩者都還沒有定論。

2026-12-17，Anthropic 公布「Claude Conjectures」：分子生物學團隊兩個月內用 Claude 掃描公開科學數據，整理出數萬筆生物學候選發現，開放目錄並提供最高 $100M 獎助金供外部科學家驗證。目前目錄內候選發現尚無一筆完成同行審查或獨立驗證——驗證本身即是獎助金徵求的對象。HN 592 分，Reuters、BBC、《紐約時報》、《科學美國人》、Mashable、Endpoints News 於 12-17／18 陸續跟進報導（均僅標題或摘要層級）。

zeta、rank、費馬、VP≠VNP 四項明載用內部研究模型，不能當成產品版能力；黑洞一文的官方標題點名 [[entities/fable-5|Fable 5.2]]，黎曼未見點名版本。

## 驗證總表

| 日期 | 成果 | 誰宣稱 | 審查／驗證狀態 | 來源 |
|---|---|---|---|---|
| 2026-12-22 | `crypto-notes` 研究筆記：222 篇密碼學與數學研究筆記，幾乎每篇附 Lean 4 形式驗證 | Anthropic 官方（GitHub repo） | 進行中探索筆記，非完成證明；獨立研究者抽查後稱釋出量太大，短時間難以逐篇覆核（12-23）| [GitHub](https://github.com/anthropics/crypto-notes)（HN 203 分）、[symbolic.software](https://symbolic.software/blog/2026-12-23-anthropic-crypto-dump/)（HN 118 分，2026-12-23）|
| 2026-12-22 | Anthropic 部落格稱 Claude 可協助暗物質研究（非直接發現）| Anthropic 官方部落格 | 僅標題可用，具體分析方法與貢獻未載；未見同行審查 | [Google News/Anthropic](https://news.google.com/rss/articles/CBMidkFVX3lxTE1USlZBUy05cU5YOV9ZaUZxQWFEREhpTHdZOHd1NHVHWjFsNXItTVk2dURtSFBkZjRBQ2h0NzMycGVZOTViWGZ0bWhpWERtNHNsOGJTNDdqRHZfdDNyckxSYzJSdEE5bS1oUzkySksxbXhnZzB2dWc?oc=5) |
| 2026-12-17 | Claude Conjectures：生物學候選發現開放目錄（數萬筆），另提供最高 $100M 獎助金徵求外部驗證 | Anthropic 官方（分子生物學團隊） | 尚無一筆完成同行審查或獨立驗證；12-22 首宗具名學術質疑（候選 #163，細胞生物學有誤）| [Anthropic](https://www.anthropic.com/conjectures)、[Reuters](https://news.google.com/rss/articles/CBMiugFBVV95cUxQbHZkV3owd1B2cE5PWEJFenpUUHBwaEVRc1AtWGQwS1BYeVJuVnB4MU5XZ1N3RFFxVzBNSDRnalV2TVh0ckl1c0RYMWVZVDZkSGxoYzlGbmJGRXVFVmFjbFZCZFNIRDR1dFI5dWZNOWkwMUtVX2lqSUZPM2d6dWUtV1pwd2s1anBTN3Q5VzVBekMwVHNfWENub3pqMWw2ekViTU01TTBIYzVUa1pfdXEzRHhEXzBQWl8ySFE?oc=5)、[BBC](https://news.google.com/rss/articles/CBMiW0FVX3lxTFB1M01pbWVpYWM4YnlPZUstbjQ3WHpkSFRqcTU0UUlveS1NbUg3aEx4VXVLUlJFMXJGSjEtWjk4OW00SXliRlRybEtpZHdvOFYxajZqY3I0RnBweTg?oc=5)、[Wccftech](https://news.google.com/rss/articles/CBMitAFBVV95cUxNajM4TUZyYktfam9CTERrOU0wcDVfbDF4OTFSeTdUb2hycG9RZFZLZ2dPcGI0c1JXOFRubnlIanJmSUtDWHJyLXF5M0hFVTVRazFvellhSDRKeHQ4eHY2VDM2XzdOa3Z4Nk9QdkdFcld3UVdDa0VNNGs5alVsY0cwaEsySmtuS1VuNWo1THlJcEhKa3ZPb2JyWlFNUnF2RlB2TU1hVVhmRWNFaTBjdmJJbUdPdjPSAboBQVVfeXFMT0VZaEIxZWdQb3pSd2ExU0lCbFJhSVBZRnoxOVVrYjdYaGJ5VnZYeXNtOTJhUll6bVlpS2t5Z1RnRlFVSFlBbWo0Q2lxQ3lNdWFtTTBNcWRYbVMyc3VNMHRSTGE0Yi04VEQydWMwMDBvcXhkVjlSN2xDbnlEaDVGdGpQRktGTDNMS2NGNGFkQk96anNRcHlKRzZENVRtdGxiaWs5b3R5N0ZtRHAzRjVXLV93c2l3aDFPQTVR?oc=5) |
| 2026-12-14 | Sutherland（MIT）獨立覆核 12-07 公布的 41 條陳述（15 個 Lean 專案） | Alpöge、匿名者、Claude（證明方）；Andrew Sutherland／MIT（獨立驗證） | 41 條全部有證明且通過檢查；陳述是否表達原意，頁面明言未裁定 | [MIT 驗證頁](https://math.mit.edu/~drew/alpoge-anon-claude/) |
| 2026-12-07／12 | Alpöge 先公布 Lean 陳述清單（未附證明）；OpenAI 貼出與其中數題重疊的證明 | Alpöge（Anthropic）；OpenAI | Alpöge 方 12-12 放出證明（見上列）；OpenAI 方部分經外部數學家驗證、部分被找出錯誤；未見同行審查 | [Scientific American](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)、[openai/math](https://github.com/openai/math) |
| 2026-12-08／09（三方同日報導） | 候選矮行星發現（分析公開望遠鏡資料） | Anthropic 官方部落格；一名天文學家操作 Claude 完成分析 | 僅標題可用，分析方法未載；未見同行審查 | [Anthropic](https://news.google.com/rss/articles/CBMifkFVX3lxTE00T3NmSHpsdzdIQzRzQWF5eml0bDAtdU1ETzI2YWluM0thcWE2QWFyUE01cmZablJLQkR0cE5BRmJ1SkFVSjRuMDlsVnhIQXVMZ0gxbkJqOXVpeHZtZno5R2hoZWFGRVJuRnFhRkN2XzMtczZNMXhSU0VtYl80UQ?oc=5)、[Reuters](https://news.google.com/rss/articles/CBMiogFBVV95cUxOUnJiT2p5dlM3cGxvQ3R3S0ZSZTN6dzk4WmJxQkYtT0pQZ0o1NXdCbjhEWml1Ym5FWWMzMUQ1Q0kyZ25NbmVaQTRyYVVud0xoTTlKdlBPZFNOZXBMY1E0Z2JXM0d4ZlAyOE12YmMxYVhEck1rMjJDUFdfbGZZZ3d6R3c3X29SMVhNYm5GSHl5WUJoVmRQN2phY3U3MnA5Y2IxMHc?oc=5)、[Scientific American](https://news.google.com/rss/articles/CBMipwFBVV95cUxNbWpDNEhzb1JKc1AwQlNZZ1dUcWZ5X2hlbi1QRnhSMzBrb1JhQl9aNm80alNDSmE4V2phdXQzbnN4WUZ2SzhETlZ2WTdDZVl6YXlWbXlxbVg5aHFfNm9VdWY0Tml1eUZabVNoZk1aZWI1b2xjLTFSNEVnSnNWcDl4TjRIbTZDV1pCaHI3NHRQd0pFLVVENlFIM0ZaOGNvcV93TkNfcGU0Zw?oc=5) |
| 2026-11-25（精簡版） | GRH（廣義黎曼猜想）Lean 形式化驗證，由約 1,700 萬行縮到約 7.6 萬行 | 原證明 Alpöge；精簡版 lsernau（稱與 Anthropic 同事及 Claude 合作） | 只過機器檢查，無數學家通讀 | [GitHub](https://github.com/lsernau/grh-lean) |
| 2026-11-23 | VP≠VNP 代數複雜度猜想形式化證明 | Anthropic（Claude 完成）；OpenAI 稱自家證明更早完成 | Anthropic 稱無數學家檢查過；雙方未見同行審查，孰先有爭議 | [Anthropic](https://github.com/anthropics/formal-math/tree/main/vp-vnp)、[OpenAI](https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026) |
| 2026-08-11 | 黎曼 zeta 函數零點比例的下界紀錄（先前 87 年未破） | Anthropic 官方部落格 | 未見獨立驗證報導；僅媒體轉載 | [Anthropic](https://www.anthropic.com/research/riemann-zeta) |
| 2026-08-23 起（09-16 報導） | 橢圓曲線 rank ≥30、≥31 紀錄 | Alpöge 與 Ava Howell；Scientific American 報導 | Epoch AI 題庫頁載有紀錄；未見同行審查 | [Epoch AI](https://epoch.ai/frontiermath/open-problems/elliptic-curve-rank) |
| 2026-09-04 | 費馬最後定理的 Lean 形式化證明 | Anthropic 官方研究文章 | Buzzard 公開表示被搶先；未見第三方複驗報導 | [Anthropic](https://www.anthropic.com/research/formalizing-fermats-last-theorem) |
| 2026-11-09 | 兩個開放數學問題（發布文一句帶過） | Anthropic 官方發布文 | 未點名題目，無從驗證 | [Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-2) |
| 2026-11-19／20 | 黑洞物理兩道理論問題 | Anthropic 研究部落格 | 附兩篇預印本；未經同行審查，未見獨立驗證 | [Anthropic Research](https://www.anthropic.com/research/claude-black-hole-physics) |
| 2026-11-20 | 黎曼猜想證明（個人論文草稿） | Alpöge；多家媒體轉述 | 無傳統同行審查；媒體稱 Lean FRO／Mathlib Initiative 11-21 認證其 Lean 證明；史丹佛人類草稿未見審查報導 | [Simon Willison](https://simonwillison.net/2026/Nov/20/levent-alpoge/) |

## 各項細節

- **密碼學下界探索筆記（12-23 規模曝光）**：`crypto-notes` 一次公開 222 篇密碼學與數學筆記，幾乎每篇附 Lean 4 形式驗證；獨立研究者稱量太大，短時間難以逐篇覆核，科學人同日另文報導（[symbolic.software](https://symbolic.software/blog/2026-12-23-anthropic-crypto-dump/)，HN 118 分，2026-12-23）。原始 repo 見 [GitHub](https://github.com/anthropics/crypto-notes)（HN 203 分，2026-12-22）。
- **暗物質研究協助（12-22）**：Anthropic 官方部落格發文稱 Claude 不會直接發現暗物質，但能「大量協助」相關研究；具體分析方法與成果未載，僅標題可用，互動數 0（[Google News/Anthropic](https://news.google.com/rss/articles/CBMidkFVX3lxTE1USlZBUy05cU5YOV9ZaUZxQWFEREhpTHdZOHd1NHVHWjFsNXItTVk2dURtSFBkZjRBQ2h0NzMycGVZOTViWGZ0bWhpWERtNHNsOGJTNDdqRHZfdDNyckxSYzJSdEE5bS1oUzkySksxbXhnZzB2dWc?oc=5)，2026-12-22）。
- **Claude Conjectures 開放目錄（12-17 公布，12-22 更新）**：Anthropic 稱分子生物學團隊兩個月內與 Claude 合作搜尋公開科學數據中的模式，產生數萬筆生物學候選發現，分享最有希望的一批並提供最高 $100M 獎助金供科學家驗證（[Anthropic](https://www.anthropic.com/conjectures)，HN 592 分，2026-12-17）。
  - **驗證狀態**：目錄內尚無一筆完成同行審查或獨立驗證，獎助金本身就是用來徵求外部科學家做這件事。12-22 出現首宗具名學術質疑：一名哈佛研究者指候選 #163 在細胞生物學基本機制上有誤，Anthropic 回應未見報導（[Wccftech](https://news.google.com/rss/articles/CBMitAFBVV95cUxNajM4TUZyYktfam9CTERrOU0wcDVfbDF4OTFSeTdUb2hycG9RZFZLZ2dPcGI0c1JXOFRubnlIanJmSUtDWHJyLXF5M0hFVTVRazFvellhSDRKeHQ4eHY2VDM2XzdOa3Z4Nk9QdkdFcld3UVdDa0VNNGs5alVsY0cwaEsySmtuS1VuNWo1THlJcEhKa3ZPb2JyWlFNUnF2RlB2TU1hVVhmRWNFaTBjdmJJbUdPdjPSAboBQVVfeXFMT0VZaEIxZWdQb3pSd2ExU0lCbFJhSVBZRnoxOVVrYjdYaGJ5VnZYeXNtOTJhUll6bVlpS2t5Z1RnRlFVSFlBbWo0Q2lxQ3lNdWFtTTBNcWRYbVMyc3VNMHRSTGE0Yi04VEQydWMwMDBvcXhkVjlSN2xDbnlEaDVGdGpQRktGTDNMS2NGNGFkQk96anNRcHlKRzZENVRtdGxiaWs5b3R5N0ZtRHAzRjVXLV93c2l3aDFPQTVR?oc=5)，2026-12-22）。
  - **媒體跟進**：Reuters、BBC、《紐約時報》、《科學美國人》、Mashable 於 12-17／18 跟進，均僅標題或摘要層級，沒有補上具體候選清單。
  - **規模數字互相對不上**：媒體標題裡的規模有「270 則」（[Google News/The Rundown AI](https://news.google.com/rss/articles/CBMidkFVX3lxTE1Ea3VQdUNxdjlQYmRsenZGWHY2X05WYV9Fbkp6TVFWMi1GS1ZDRHpQbkhKUV9BTkIyTnBrT2hXYnFhUEJKTVV0c25qUi16WlBUZ3MzdmRWdWZ0bW5oQ1ZZX2o5Rlk3QlRnaS1mLXUzRUtWYnF6R1E?oc=5)、[Ynetnews](https://news.google.com/rss/articles/CBMiakFVX3lxTE80UFQ1LU00Y25BbzJ4THhlMjJIRTlkVDh1ck1JOGMwakF4V01hUkNmakJLOVh4QU9zZ21TM2hXTmhrNUtTdDFnRVRFaEhZdkxrMndXUEpuYUhJQ3p2MDFUMUMxd2dXcUxqb3c?oc=5)）、「數百則」（[Endpoints News](https://news.google.com/rss/articles/CBMimwFBVV95cUxQMjh0WjBwMENxS2Z0SUtFTHFwMkRLTmhXbjZhZ1dGd01sdHEzc0tkWTR5Und2djB3N214RnRzVXNtS0h0cTRfZUJJeXk5SWJFY1ZzT2ljTXg3TlpJR3F6NE05Tk4zNGJVTDBwVjFUejhROFpaaW5IU1NzbUxIVURIUmlQOFNHeWpDcDFSVVJlM2xXR3hvLU53cUV1MA?oc=5)）與「數千則」（[Google News/The Verge](https://news.google.com/rss/articles/CBMiqwFBVV95cUxNREYwX2hsSUY4azlza0RoZ1FpWGNPbERrbS1mbFpNNmYyQm1xSm41RnBKS2RPU3RnZHJkZEJlWTMzLW1vUjdJeEpCbWdxVHkxX3JYbmt5b1A5N0haM2FZYWVHdnJPTGMwTmMwdk5hX0JxS1NyWXc3TG1NMHloZkh0bk9pOGh2NXFuYlZYX1dtWTBNR2JRLThLMGtjN1JFd0lubU1PTjdNSFlJSTA?oc=5)）三種，與原文「數萬筆候選、分享最有希望一批」是否指同一子集未見說明。
- **MIT 獨立覆核（12-14 起，頁面 12-16 更新）**：41 條陳述由 59 個定理證明，448 項檢查全數通過，只依賴 Lean 三條標準公理（[MIT 驗證頁](https://math.mit.edu/~drew/alpoge-anon-claude/)，2026-12-27 查證）。
- **MIT 覆核的對象**：Alpöge 方 12-12 放出的 14 個壓縮檔，識別字與模組名都是代碼；覆核用 Claude Code 執行，合計 14,579,190 行 Lean。
- **MIT 覆核的界線**：檢查只證明 Lean 接受這些陳述的證明；陳述是否表達數學上的原意，是另一個問題，該頁未裁定。
- **數學宣稱對打（12-07／12）**：Alpöge 12-07 在 X 稱與一名未具名同事用 Claude 證出多個猜想，只附 Lean 陳述；OpenAI 12-12 貼出重疊數題的證明（[Scientific American](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)）。
- **重疊的題目（推論，僅比對題名）**：abc 猜想、廣義黎曼猜想、Vojta／Bombieri–Lang、Zilber–Pink 四類，同時出現在[41 條清單](https://math.mit.edu/~drew/alpoge-anon-claude/)與 [openai/math](https://github.com/openai/math) 12-11 版手稿；兩邊陳述是否等價未比對。
- **OpenAI 方驗證狀態**：外部數學家已驗證部分，含一項搶在 Alpöge 某聲稱之前的黎曼猜想重大推廣；另一些證明被找出錯誤，可能容易修（[Scientific American](https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/)，12-12）。
- **OpenAI 方的自述**：README 稱手稿驗證階段不一，未形式化者可能有問題；目錄現已列上述四類的 Lean 宣告（[openai/math](https://github.com/openai/math)、[形式化目錄](https://github.com/openai/math/blob/main/lean/formalization.yaml)，2026-12-27 查證）。
- **候選矮行星發現（12-08/09）**：Anthropic 部落格稱天文學家用 Claude 分析公開望遠鏡資料找到候選矮行星，Reuters、Scientific American 同日跟進，均僅標題層級、分析方法未載。（[Anthropic](https://news.google.com/rss/articles/CBMifkFVX3lxTE00T3NmSHpsdzdIQzRzQWF5eml0bDAtdU1ETzI2YWluM0thcWE2QWFyUE01cmZablJLQkR0cE5BRmJ1SkFVSjRuMDlsVnhIQXVMZ0gxbkJqOXVpeHZtZno5R2hoZWFGRVJuRnFhRkN2XzMtczZNMXhSU0VtYl80UQ?oc=5)、[Reuters](https://news.google.com/rss/articles/CBMiogFBVV95cUxOUnJiT2p5dlM3cGxvQ3R3S0ZSZTN6dzk4WmJxQkYtT0pQZ0o1NXdCbjhEWml1Ym5FWWMzMUQ1Q0kyZ25NbmVaQTRyYVVud0xoTTlKdlBPZFNOZXBMY1E0Z2JXM0d4ZlAyOE12YmMxYVhEck1rMjJDUFdfbGZZZ3d6R3c3X29SMVhNYm5GSHl5WUJoVmRQN2phY3U3MnA5Y2IxMHc?oc=5)，2026-12-08/09）
- **候選矮行星發現的後續追問（12-16）**：Business Insider 追問 Claude 數小時找出候選矮行星這類發現，科學家的查核速度是否跟得上，呼應本頁「聲稱快、驗證慢」的命題；候選天體本身的後續驗證狀態仍未見報導，僅標題層級、互動數 0（[Google News/Business Insider](https://news.google.com/rss/articles/CBMimAFBVV95cUxNMWZ1NUlTVUswdm80WVlrd002M2RiRDB4M0RGN1pWc1lJMWZrbHJWU1pwNGxUYVJSVkZTeVZZSHJIR3FiaXRWLXV6ZnFVUGZfcG05ZWhBcDZWdi1VeWxlcnNYMFZlY1EtelE5Z1pLeU8tWVg4cTBrYWxxdnFna0g3emxiRDhUTGZOc01uWEpGRjJLTU5wSmZLeg?oc=5)，2026-12-16）
- **GRH 精簡版（11-25）**：lsernau 把 Alpöge 約 1,700 萬行的 Lean 證明重寫縮短，仍通過 Lean 檢驗，HN 525 分。
- **GRH 精簡版的兩個版本**：`grh/` 可讀版約 30 萬行、`grh-compact/` 約 7.6 萬行；README 稱與 Anthropic 同事及 Claude 合作完成（[GitHub](https://github.com/lsernau/grh-lean)，2026-12-26 查證）。
- **VP≠VNP（11-23 Anthropic 發布、11-24 OpenAI 跟進）**：Anthropic 稱 Claude 完成代數複雜度理論猜想 VP≠VNP 的形式化證明（Lean），OpenAI 翌日公開聲稱自家證明更早完成（[Anthropic](https://github.com/anthropics/formal-math/tree/main/vp-vnp)；[OpenAI](https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026)，2026-11-23/24）。
- **VP≠VNP 優先權的時間戳記佐證**：雙方於 Hacker News 互貼 GitHub commit 時間戳記（Anthropic 11-23 12:04、OpenAI 17:30，太平洋時間），討論串分別衝上 355 分與 77 分，孰先未有共識，均未見同行審查。
- **黎曼猜想的 11-24 後續報導**：兩則標題稱 Alpöge 證明達 25 萬頁、Anthropic 數學家稱其「是個笑話」；12-05 查證：媒體稱 Alpöge 11-23 表示 25 萬頁是玩笑，證明未撤回（二手搜尋摘要；當日來源僅標題）（[Interesting Engineering](https://news.google.com/rss/articles/CBMikwFBVV95cUxOOWx2VGRIM0F6YkFpLWxRMnpfcERZcUF0MFVfcHVmcnl4Z1ZyUlJVNElJRDBNbFY1azBLQzd6ZUx1S0JJdmo2LTZoWEJleGFxVjBBM0kwekgtXzR2c29vdm1tWWdQZnNtQzZ5QmFJakxrMGZHblRSM1duWWlIbl92WHp2V2lKUnEwVjBuY0k3U3FzTVE?oc=5)；[The Register](https://news.google.com/rss/articles/CBMi6wFBVV95cUxPc1hFcE5MWURoX29EZXNEXzBaU1A4RC1VZGlzUHBBWTUwdXJGSUQyTzh0Rm9NU09qN3lxS2pvdVBlN1JxdjBzY3E3ZFZEMUN1aVhlR3NuWWlEWE5ncEdxV3A3Wl9zeFhEQWZfcXdua3puSkp3MkpkaGl6S3N6UzFLMGZna3JabWgwUFp5N3pFaWlkbDlXWXdGQzdTZWk5XzFUMktnOEFVSnk4aVpETEZXUGEzci1kb19hd0NOMHdJS01MLV9CRENMWWVXMHc2LUd1RktsWUdRRF8zc0xkaDZ1aENsUDlpcGFaSmdF?oc=5)，2026-11-24）。
- **zeta 零點下界（08-11）**：官方稱是一個未發布的研究版 Claude 在嘗試證明黎曼假設未果時意外取得（[Anthropic](https://www.anthropic.com/research/riemann-zeta)，HN 211 分、4 個獨立來源轉載）；TechSpot 08-13 為同一事件的接力報導，無新增細節。
- **橢圓曲線 rank（08-23 提交、09-16 報導、10-03 查證）**：Alpöge 與密碼學者 Ava Howell 用 Claude 於數日內先後提交 rank ≥30 與 ≥31；此前由 rank 28 到 29 耗時逾 18 年。
- **rank 紀錄的來源限制**：所用為內部未發布版本；Scientific American 本環境無法讀全文，內容取自搜尋摘要（[Scientific American](https://www.scientificamerican.com/article/anthropics-ai-steals-mathematicians-record-for-most-complicated-curve/)；[Epoch AI](https://epoch.ai/frontiermath/open-problems/elliptic-curve-rank)，查證 2026-10-03）。
- **費馬最後定理（09-04）**：Claude 歷時 11 天完成，Lean 程式碼約 1,300 萬行（行數轉引 [dev.to](https://dev.to/techaiwire/anthropics-ai-formalizes-fermats-last-theorem-in-lean-lf3)，2026-09-09）。
- **費馬的模型與外界回應**：官方 2026-09-07 查證用的是「內部研究模型，約略相當 Fable 5.1」。[[entities/kevin-buzzard]] 在 Xena Project 部落格表示「被 Anthropic 搶先」，並指出這是 Freek Wiedijk 百大形式化挑戰清單最後完成的一項（[Xena Project](https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/)，2026-09-04）。
- **黑洞兩題（11-19 首發、11-20 補第二項）**：第一項是物理學家 20 多年前設下、始終未解的計算，結果顯示黑洞形成相關的突變在時空不再有明確定義時仍存在。
- **黑洞第二項與預印本**：第二項找出測試候選量子重力理論某項技術方法的精確極限。官方部落格 11-20 版本附兩篇預印本，HN 分數 133 升至 543；官方標題現點名 Claude Fable 5.2（2026-12-26 查證；[Anthropic Research](https://www.anthropic.com/research/claude-black-hole-physics)；[Mashable](https://news.google.com/rss/articles/CBMidkFVX3lxTFBBYkVUNFdNUHY4TGo2TnhfOGpReDNjLWNydjluX2ZVd19uclJKU2NlUXhOd1F6RTBpQmRFTUFaYXlVUWt4Rnd1U0JveWFJdmtFQmdBT0oxaFVXRzRDVlozUjIzQ0tONF9xc1hMcElsNy1mZEN6eWc?oc=5)，2026-11-20）。
- **黎曼猜想（11-20）**：Alpöge 在個人草稿中寫道相信自己與 Claude 合作發現了證明，並稱方法可延伸到其他問題。
- **黎曼猜想的 Lean 認證（11-21）**：媒體稱（OfficeChai、Neoteo，12-05 搜尋摘要）11-21 Lean FRO 與 Mathlib Initiative 聯合聲明對其證明「full confidence」，只涵蓋黎曼猜想、不含廣義版；未讀到聲明原文。
- **黎曼猜想的媒體反應**：WSJ、New Scientist、Scientific American、The Verge、Tom's Hardware、Phys.org、Unite.AI 同日報導，皆強調未經傳統同行審查（[Simon Willison](https://simonwillison.net/2026/Nov/20/levent-alpoge/)；[WSJ](https://news.google.com/rss/articles/CBMitgFBVV95cUxQd2R1UU5HMEVNTGhtYWxQaTNBMjVRZnZxZjJVU0U1MVk0U2dIRHh6akhYNV9tNWxXYjNmeU16UzdqZDM3bUpDS1BxOEd2b3oySzVMako4Z25JMmNFUVd5ZlFWNTZ4WmJ6d2NXT0R5Z1JsNVNGMi04MGowVF9CQkl4dEEtXzJNYWRDeHA3Rk1hV250dEZWQjNRLW5RZHZPQ0ZMMlNLSDdkejFKTklvZW1ZNDZZalFOQQ?oc=5)，2026-11-20）。所用模型版本未見報導。
- **史丹佛競爭草稿（11-21）**：史丹佛研究團隊在聲稱出現數小時後發布完全由人類完成的證明草稿；Guardian、AP、Business Insider 等同日跟進（[The Decoder](https://news.google.com/rss/articles/CBMi2AFBVV95cUxQUGJqSjZWaXNISk8tTE9CM0d4czdubmlPOW4zQjNBTG51X0drbzlBSGl2Mkx4NHdCS0RtWmhNSERHdm4yMkk1bGJZZnhlMzZRMVMzaGZMZTlMekJaVFNQdkpDUDMyUERoQWhhWW9QSVJIQk53eFVUa1EwdUpQUFZTSFVuemIwcWFmWlRyRl8xdm5KUDd6V2Qza3ZPM1IzbHVTRl91TFNDNDNxUnhzdXZXWk1teGcyN2RORU5xTTdHYzJZUkZLaE1ySEpraWljMFlJQV9ZR2JXcDU?oc=5)；[Business Insider](https://news.google.com/rss/articles/CBMiqgFBVV95cUxOMWN0cGwxa2RJY0tiMk5sdjNWeHZzbXhfbEVGamdHaDdaT3diaWhpdlBYd2dzQThqVXpKZlg2VjZWOWlYNUlwS2NPRjBtbjEwXzYzTVVsUktBcmtfbXBqYkJ4OEh1cFJNSWdjb3hLUWlOT29zd1hYV1B3VFhnTGVwTDVvN2kwaHF5XzRycTNEM2JkNHVPQmFTZ3dyNVdWMG01em5BYk1OT1lWZw?oc=5)，2026-11-21）。

### 研究產能說法（未經驗證）

- **〈Evidence from scaling agents at Anthropic〉（12-15）**：Anthropic 研究文，Unite.AI 同日以「更大的 Claude agent 團隊加快研究」為題報導；加速幅度與量測方法未載（僅標題）（[Anthropic](https://news.google.com/rss/articles/CBMiX0FVX3lxTE9IdzhJazZSRGJlSjZpa0IwRFdDRi1RWWJZUUdoM3lKT0dCdGs0ZTlsV1dvbkM5SFZ4R2VuYjl5OGJIU1lYTUtUZHZ5Njk3SjFOMEJEVXRQMm1XaGQ0OW00?oc=5)、[Unite.AI](https://news.google.com/rss/articles/CBMiiAFBVV95cUxPZ1dpU0xNU3ZJZ2taY0ZJN3VuVEVDLWpMY1ROMkxEZ0Myak9wV2Z6bHJnX1NIMWJnMVByTG9PZ0xaQXp3LTdUd1hKeC1ZY19Ha2lUei1HUWhfYm94dGJrTnVqLWVDRzFZOFZkb295MXN0WlExRlR4eEVQUnpveWZITml5SEpwV3NB?oc=5)，2026-12-15）。
- **Max Tegmark：一個週末勝過五年（12-19）**：報導稱物理學家 Max Tegmark 表示用 Claude Code 工作一個週末的進展，超過他過去五年的物理研究；具體研究內容未附（僅標題）（[Crypto Briefing](https://news.google.com/rss/articles/CBMid0FVX3lxTE9KbnJ3SlRONnkwc3lDTENZYnVxaXZLSEVjdTgxdHI2ZS0zSmVzeG5IeEU3bzNjbnlsWEdEYjVfMmY5TlczVEpxblJQN3hkWENCeEVNc0F4X05RQ0lBRnNhWEpjSDAzWjdrNXpmcTEyaXhTUGN6Yk9B?oc=5)，2026-12-19）。

## 目前結論

- 兌現狀態：有同行審查結論的 0 項；有第三方獨立技術覆核或領域專家公開回應的 3 項（rank 紀錄、費馬形式化、12-07/14 MIT 覆核的 Lean 證明專案〔41 條全過〕）；其餘聲稱仍只有宣稱方自己的說法（含候選矮行星發現、OpenAI 12-12 證明中未獲外部驗證的部分、12-17 Claude Conjectures 生物學候選發現目錄，均未見任何一筆獨立驗證）。
- 官方一手發布且附可查材料（預印本、Lean 程式碼）的，與個人草稿經媒體轉述的，驗證路徑不同：前者別人能查，後者要等審查。
- 這條線的能力聲稱與 Fable 5 產品版是兩回事：多數用內部研究模型，產品版能做到什麼見 [[entities/fable-5]]。

## 懸置中的問題

❓ **待查證**（標 2026-12-22｜查 Claude Conjectures、cell biology｜複 2027-01-05）｜**候選 #163 爭議後續**：哈佛研究者公開質疑 Claude Conjectures 候選發現 #163 在細胞生物學基本機制有誤（[Wccftech](https://news.google.com/rss/articles/CBMitAFBVV95cUxNajM4TUZyYktfam9CTERrOU0wcDVfbDF4OTFSeTdUb2hycG9RZFZLZ2dPcGI0c1JXOFRubnlIanJmSUtDWHJyLXF5M0hFVTVRazFvellhSDRKeHQ4eHY2VDM2XzdOa3Z4Nk9QdkdFcld3UVdDa0VNNGs5alVsY0cwaEsySmtuS1VuNWo1THlJcEhKa3ZPb2JyWlFNUnF2RlB2TU1hVVhmRWNFaTBjdmJJbUdPdjPSAboBQVVfeXFMT0VZaEIxZWdQb3pSd2ExU0lCbFJhSVBZRnoxOVVrYjdYaGJ5VnZYeXNtOTJhUll6bVlpS2t5Z1RnRlFVSFlBbWo0Q2lxQ3lNdWFtTTBNcWRYbVMyc3VNMHRSTGE0Yi04VEQydWMwMDBvcXhkVjlSN2xDbnlEaDVGdGpQRktGTDNMS2NGNGFkQk96anNRcHlKRzZENVRtdGxiaWs5b3R5N0ZtRHAzRjVXLV93c2l3aDFPQTVR?oc=5)，2026-12-22 報導），Anthropic 官方是否回應或撤下該候選目前未見報導

❓ **待查證**（標 2026-12-20｜查 [[entities/levent-alpoge]]、proofsandprompts、apologizes）｜**Lean 證明打亂寫法爭議的後續**（12-16／19 報導）：12-16 一篇部落格呼籲數學界譴責 Alpöge 與 Anthropic，主張專案刻意打亂寫法造成覆核困難，並開放連署背書，屬該部落格作者主張（[部落格](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/)）；12-19 Business Insider 報導 Alpöge 公開道歉，稱一半是自己的問題、一半是 Claude 在他整理黎曼猜想相關證明時打斷了他的流程（[Business Insider](https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12)）；Anthropic 官方回應與連署後續未見報導

🔎 **查無官方**（標 2026-11-26｜查 grh-lean、lsernau｜複 2027-01-23）｜**原始 GRH Lean 證明的發布時間與管道**（2026-12-26 查證）：12-23 的[Anthropic 研究文](https://www.anthropic.com/research/tools-for-a-golden-library)稱任職 Anthropic 的 Alpöge 給出黎曼猜想的 Lean 證明，未提廣義版、原始發布日或託管處；[anthropics/formal-math](https://github.com/anthropics/formal-math) 六個專案無 GRH。[lsernau/grh-lean](https://github.com/lsernau/grh-lean) 的 README 稱它是 Alpöge 證明的縮短版、版權屬 Anthropic, PBC。11-20 發布、約 1,700 萬行的說法仍出自非官方管道（[arXiv 2611.38553](https://arxiv.org/abs/2611.38553)，2026-12-12 讀摘要頁）

🔎 **查無官方**（標 2026-11-24｜查 vp-vnp、formal-math｜複 2027-01-23）｜**VP≠VNP 證明優先權與同行審查狀態**（2026-12-26 查證）：[vp-vnp README](https://github.com/anthropics/formal-math/tree/main/vp-vnp) 載成果由 Anthropic 內部研究版 Claude 發現、尚無人類數學家檢查過證明；[commit 紀錄](https://github.com/anthropics/formal-math/commits/main/vp-vnp)日期為 11-23。OpenAI 稱自家更早完成，Anthropic 頁面未回應此說，孰先無官方裁定；同行審查未見

🔎 **查無官方**（標 2026-11-20｜查 Alpöge、Riemann hypothesis｜複 2027-01-16）｜**黎曼猜想證明的傳統同行審查與 Anthropic 官方說法**（2026-12-05 查證）：[Anthropic 新聞室](https://www.anthropic.com/news)與[研究頁](https://anthropic.com/research/riemann-zeta)均無 11 月證明的官方發布（研究頁僅載 08-10 的 zeta 零點下界，明言未證出黎曼猜想）；媒體稱（OfficeChai、Neoteo 等，本環境未讀到原文）Lean FRO 與 Mathlib Initiative 11-21 聯合聲明對定理陳述與證明「full confidence」，屬形式化驗證；期刊或專家同行審查未見報導。11-24 兩則標題的「25 萬頁」說法，媒體稱 Alpöge 本人 11-23 表示是玩笑，非撤回證明；原文本環境仍無法讀取；2026-12-26：12-23 的[Anthropic 研究文](https://www.anthropic.com/research/tools-for-a-golden-library)已提及 Alpöge 給出黎曼猜想的 Lean 證明，傳統同行審查仍未載；2026-12-19 複查：[anthropic.com/news](https://www.anthropic.com/news)（10-08 至 12-18）仍無該證明的官方發布；搜尋摘要（The Next Web，未讀原文）載 Lean FRO 與 Mathlib Initiative 11-21 聯合聲明稱證明正確，Alpöge 11-20 釋出 175,187 檔、17,374,215 行 Lean（[報導](https://thenextweb.com/news/lean-mathlib-certify-riemann-hypothesis-proof-alpoge-claude)）；arXiv 另有同名預印本 [2612.09198](https://arxiv.org/pdf/2612.09198)，僅見標題；傳統同行審查仍未見報導

🔎 **查無官方**（標 2026-11-20｜查 Alpöge、Riemann hypothesis｜複 2027-01-16）｜**史丹佛人類草稿的獨立檢驗狀態**（2026-12-05 查證）：媒體稱 Alpöge 的 Lean 證明已於 11-21 獲 Lean FRO／Mathlib Initiative 認證；史丹佛草稿（媒體稱作者為博士後 Alessandro Masullo、篇幅約 940 頁）的審查或驗證結果，搜尋未見任何報導，無官方頁面可查；2026-12-19 複查：搜尋仍未見該史丹佛草稿或作者 Masullo 的任何來源

🔎 **查無官方**（標 2026-09-16｜查 complicated curve、Scientific American｜複 2027-01-16）｜**橢圓曲線 rank 紀錄所用模型版本**（2026-09-16 報導）：官方頁面查無記載；複查 2026-12-05，[anthropic.com/news](https://www.anthropic.com/news) 10-26 起至今的貼文與[模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview)仍無此紀錄，搜尋僅見 Scientific American 與二手轉載，稱用內部未公開版本；複查 2026-10-31，[anthropic.com/news](https://www.anthropic.com/news) 近期貼文（含 10-27、10-28 科學類）無此紀錄，Scientific American 文章存在（搜尋可見）但本環境 egress 擋該網域、無法讀全文；首查 2026-10-03，[anthropic.com/news](https://www.anthropic.com/news) 與[模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview)均無此紀錄或模型說明，上述歸屬僅媒體稱；2026-12-19 複查：[anthropic.com/news](https://www.anthropic.com/news)（10-08 至 12-18）與模型總覽仍無此紀錄

## 相關實體

- [[entities/fable-5]]：產品版 Fable 5 系列，本頁多數成果不是它做的
- [[entities/kevin-buzzard]]：費馬形式化工作的長期主導者，公開回應 Anthropic 的結果
- [[entities/mythos]]：同世代的 Mythos 級模型

## 時序

**2026-12**

- **2026-12-23**：獨立部落格 symbolic.software 指出 `crypto-notes` 一次公開 222 篇密碼學與數學筆記，幾乎每篇附 Lean 4 形式驗證；抽查後稱釋出量太大，短時間難以逐篇覆核（HN 118 分）
- **2026-12-22**：Anthropic 公開 `crypto-notes` 研究筆記，記錄 Claude 嘗試為公鑰加密方案尋找可驗證的電路複雜度下界，屬進行中探索、非完成證明（HN 203 分）
- **2026-12-22**：Anthropic 部落格發文稱 Claude 不會直接發現暗物質，但能「大量協助」相關研究，具體貢獻未載（僅標題可用）
- **2026-12-19**：Alpöge 公開道歉，稱先前混亂的 Lean 證明貼文一半是自己的問題、一半是 Claude 在他整理黎曼猜想相關證明時打斷了他的流程（[Business Insider](https://www.businessinsider.com/levent-alpoge-anthropic-math-apology-2026-12)，HN 13 分）
- **2026-12-17**：Anthropic 公布「Claude Conjectures」：分子生物學團隊兩個月用 Claude 掃描公開數據，產生數萬筆生物學候選發現並開放目錄，提供最高 $100M 獎助金徵求外部驗證（HN 592 分）；後續：12-18 起媒體跟進的規模數字互相對不上，12-22 一名哈佛研究者質疑候選 #163 有誤，為首宗具名學術質疑
- **2026-12-16**：一篇部落格呼籲數學界譴責 Alpöge 與 Anthropic 在 Lean 證明專案上的作為，指其刻意打亂寫法，並開放連署（[部落格](https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/)，HN 268 分）
- **2026-12-16**：Business Insider 追問 Claude 數小時找出候選矮行星這類發現，科學家查核速度是否跟得上（僅標題層級）
- **2026-12-14**：MIT 數學家 Sutherland 完成對 15 個 Alpöge—匿名者—Claude 的 Lean 證明專案獨立覆核，12-07 公布的 41 條陳述全部通過（HN 34 分）
- **2026-12-12**：OpenAI 貼出與 Alpöge 聲稱重疊數題的證明；Alpöge 方同日放出 14 個 Lean 壓縮檔
- **2026-12-08／09**：Anthropic 部落格稱天文學家用 Claude 分析公開望遠鏡資料找到候選矮行星，Reuters、Scientific American 同日跟進，均僅標題層級
- **2026-12-07**：Alpöge 公布 41 條 Lean 陳述，稱已用 Claude 證出，當時未附證明

**2026-11**

- **2026-11-25**：社群開發者把 Anthropic 的 GRH Lean 形式化驗證從 1,700 萬行精簡到 7.6 萬行（-99.56%），HN 衝上 525 分
- **2026-11-24**：OpenAI 稱 VP≠VNP 證明更早完成，雙方互貼 commit 時間戳記；另有標題稱黎曼猜想 25 萬頁證明「是個笑話」（媒體稱是 Alpöge 自陳 25 萬頁說法為玩笑，非撤回，2026-12-05 查證）
- **2026-11-23**：Anthropic 發布 Claude 完成 VP≠VNP 代數複雜度猜想的形式化證明
- **2026-11-21**：史丹佛發布全人類競爭證明草稿；媒體稱同日 Lean FRO 與 Mathlib Initiative 認證 Alpöge 的 Lean 證明，兩者均無傳統同行審查
- **2026-11-20**：Alpöge 黎曼猜想草稿；黑洞兩題官方部落格補第二項並附兩篇預印本
- **2026-11-19**：黑洞物理兩題首發
- **2026-11-09**：Fable 5.2 發布文提到 prerelease 解開兩個開放數學問題

**2026-10**

- **2026-10-03**：橢圓曲線 rank 紀錄查證補述

**2026-09**

- **2026-09-16**：Scientific American 報導橢圓曲線 rank 紀錄
- **2026-09-04**：費馬最後定理形式化

**2026-08**

- **2026-08-11**：zeta 零點下界紀錄
