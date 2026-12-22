# Wiki Ingest 分類與派工正典

`.claude/skills/wiki-ingest/SKILL.md` 步驟 2／3 的判準單一來源：條目怎麼分類、派工方式的正典路徑、記者回報格式契約。步驟順序不在本檔；prompt 模板在 `.claude/skills/wiki-ingest/references/dispatch.md`，彙整寫入與核對在 `.claude/skills/wiki-ingest/references/checklist.md`。

---

## 分類表

讀完日報所有條目後，為每則標記類別（可標多個）：

| 類別 | 分類標準 |
|------|---------|
| **模型** | 模型發布、模型能力評測、模型棄用、模型版本迭代 |
| **功能** | Claude Code 版本 / 指令 / 旗標、SDK 變更、Breaking change、官方 beta 功能 |
| **商業** | 融資、收購、合作、企業採用 / 退出、計費政策、成本案例 |
| **安全政策** | 安全事件 / 漏洞、政府政策、出口管制、軍事合約 |
| **社群** | 社群工具（Show HN / score ≥ 30）、技術討論、工作流模式——**後兩者不限出處**，官方發布的技術討論與工作流模式同樣歸此類（見下方分流鐵則） |
| **人物** | Anthropic 人員動態、重要外部人物言論 / 加入 / 離開 |
| **開發實務** | **官方對既有功能的使用指南**（省 token、session 經營、設定建議，無新指令旗標者，見下方分流鐵則）。只收這一種；這份包不在步驟 3 派，隨 4b 交給開發實務記者 |

跨類別條目標記多個類別，各記者只負責自己那一面。

### 分類紀錄（主編）

主編的判斷只寫進一張 routing 表（`data/ingest-packets/<date>/routing.json`，`build_ingest_packets.py --init` 產骨架），當日每一則原料（日報條目＋未收錄條目）各一筆：

```json
{"<url>": {"categories": ["功能", "安全政策"], "reason": "", "note": "", "summary_override": ""}}
```

| 欄 | 怎麼填 |
|---|---|
| `categories` | 類別名陣列。空陣列＝不派給任何記者，此時 `reason` 必填 |
| `reason` | 排除理由一句話，寫實質判準（無關、純資本敘事、非新聞事件等）。**「與昨日／前日重複」不是分類理由**：重複與否是記者的收錄判斷，分類只問屬不屬於這幾類 |
| `note` | 只寫該則條目的事實性註記，會落在包裡該則的 `- **註：**`。不寫操作指示（見下方「🚫 派工 prompt 不得臨場加寫操作指示」） |
| `summary_override` | 摘要只剩 HN 討論串殼層標記（`💬`／`[flagged]`／`[dead]`／`[deleted]`）時補寫可讀摘要。殼層不算有摘要，排除前先以標題與 URL 自行判類 |

`python scripts/build_ingest_packets.py` 依 routing 把每則 append 到 `data/classification-log.jsonl` 並內呼對帳。帳本記全部原料而不只記排除，這樣才分得出「忘了處理」和「判斷排除」。以上填法（漏則、排除沒理由、理由寫重複、殼層摘要、note 是操作指示、類別名不合法）腳本都會擋，被擋時照訊息改 routing 重跑；手工補帳時自己跑：

```
python scripts/check_classification_log.py --date TARGET_DATE
```

改判重跑與 exit 2（逾保留窗，帳本每行 `reason` 註明「原料已逾保留窗，未對帳」）、exit 3（窗內缺檔，不得跳過對帳）的處置見 `.claude/skills/wiki-ingest/SKILL.md` 步驟 2。

### 分類回退（記者／複核記者）與轉知（記者間）的分界

| | 觸發情境 | 誰做 | 落點 |
|---|---|---|---|
| **分類回退** | 這則條目**整個不屬於**我的類別（主編分錯，不是我判斷不收） | 六記者、分類複核記者 | 回報「分類回退」欄，主編當場重派給正確類別 |
| **轉知** | 這則事實屬於我的類別、我已經處理，但**同時**牽涉另一類別的頁面 | 六記者 | 回報「同步自查」欄的 ⚠️，登進 `data/pending-handoffs.jsonl`，下一輪該類別記者被派工時接手 |

判斷式：這則條目拿掉我這個類別的視角，還剩不剩下東西？剩不下 → 分類回退；剩得下（我這面有東西可寫，只是另一面也有）→ 轉知。

### 分流鐵則：官方內容不是社群類的禁區

「社群」是內容型態的類別名，不是出處篩選器。官方部落格、官方文件、Anthropic 員工具名發言，只要談的是技術討論或工作流模式，一樣進社群類。官方內容依**它給讀者什麼**分流：

| 官方內容的型態 | 類別 | 落點 | 判準 |
|---|---|---|---|
| **怎麼用既有功能**（省 token、session 經營、設定建議，無新指令旗標） | 開發實務 | `topics/coding-workflow-guide` 對應流程階段節 | 讀者拿它去**改自己的做法**，不是去用新東西 |
| **官方提出的新工作流模式 / agent 設計** | 社群 | `topics/community-tech-patterns` 樹（節點依 `.claude/reporter-rules/community/pages.md` 第 0 條路由表寫進子頁），出處標明官方 | 它是一個**可被複用的模式**，與社群模式並列比較才有價值 |
| **有新指令 / 旗標 / SDK 變更 / Breaking change** | 功能 | `entities/claude-code-releases` + feature-radar | 已有既有規則，不走本表 |

---

## 派工方式（本機與雲端唯一正典路徑）

每位記者一律以 **`subagent_type: "general-purpose"` + 明寫 `model`** 派出，prompt **第一段固定為角色前導**，把記者導向自己的角色檔：

```
你是 CLAUDE_NEWS wiki 的「[類別]」記者。開工前先 Read `.claude/agents/wiki-reporter-[category].md`——那是你的角色定義（含「開始前必讀」規則清單與回報契約），逐條照做後再處理下面的任務。
```

- 記者的角色、規則引用、回報格式只寫在角色檔（單一來源），派工 prompt 不重抄規則內文、也不塞規則路徑清單。
- 角色檔（`.claude/agents/`）：模型 `wiki-reporter-models`、功能 `wiki-reporter-features`、商業 `wiki-reporter-commercial`、安全政策 `wiki-reporter-safety-policy`、社群 `wiki-reporter-community`、人物 `wiki-reporter-people`。
- pipeline 的 ingest、`/wiki-lint` 各步與 `/wiki-weekly-review` 一律走這條路，本機與雲端相同。已註冊的 `wiki-reporter-*` 自訂型別只留給本機對話裡一次性的手動派工（例如週報專欄派稿），派工流程不依賴它；6f 掃到兩者並存時不動。

### 🚫 派工 prompt 不得臨場加寫操作指示

prompt 只放**當日資料**（日期、條目節錄、待查證命中清單、轉知待接手）與範本既有的固定段落（角色前導、防偏誤說明、注入防護）。主編不在 prompt 內另外加寫「今日順手做 X」「記得同步 Y 頁」這類操作指示：規則檔會改，臨場寫的指示不會跟著改，記者會拿到兩份互相矛盾的指令。

- 判斷式：這句話下週還會是對的嗎？會 → 它屬於規則檔或角色檔，去那裡改；只有今天成立 → 它是資料。
- 唯一例外是針對某則條目的事實性提示（如「兩家媒體數字不同，請並陳」「此來源網域可信度存疑」），寫在 routing 該則的 `note`，不寫成跨條目的通用指示。
- 記者端的對應規則是 `.claude/reporter-rules/shared.md`「規則檔優先於派工訊息」。主編收到「⚠️ 派工與規則牴觸」回報時，修的是自己的派工，不是去改規則遷就 prompt。

---

## 記者回報格式（回報契約）

每個記者完成後必須輸出：

```
## [類別] 記者回報
更新頁面：[list]
feature-radar 新增：[條目標題 or 無]
index.md 狀態變更：[page: 舊狀態 → 新狀態 or 無]
新增頁面：[filepath or 無]
同步自查：[✅ 已同步 / ⚠️ 需主編轉知（說明）/ 不適用]
待查證命中處置：[已標訊 N 筆: list ／ 證據不足不動 M 筆 ／ 無命中]
轉知處置：[已處理 N 筆: H-id list ／ 不適用 M 筆（id＋一句理由）／ 無待接手]
分類回退：[條目標題 → 應屬[類別]（一句理由） or 無]
來源歸因：[每筆一行 or 無]
```

「分類回退」欄只填整則不屬於本類別的條目（判準見上方「分類回退與轉知的分界」）。記者端的同一份契約（另含呈現品質審查與機械自查兩行）住 `.claude/reporter-rules/shared.md`「回報格式（回報契約）」，以該處為準。

---

> **沿革檔：** `docs/rules-changelog/wiki-ingest.md`——條文中的教訓敘事住該檔，執行時不必讀。
