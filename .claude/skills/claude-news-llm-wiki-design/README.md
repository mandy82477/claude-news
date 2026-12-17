# Claude News Wiki — Design System

Design reference for **CLAUDE NEWS · LLM-WIKI**: a daily Claude/Anthropic news digest plus a curated wiki, published as a static web reader.

**Authority.** The binding visual rules for the live site are in `.claude/rules/web-reader-design.md`. Where this folder and that file disagree, that file wins. This README only orients you; it does not restate those rules.

---

## Index

```
README.md             ← you are here
SKILL.md              ← skill manifest and quick reference
colors_and_type.css   ← brand tokens (paper/sumi palette, single ochre accent, type scale)
preview/              ← token and component preview cards
ui_kits/
  vault/              ← Obsidian-style three-pane editor mock
  web_reader/         ← public reader mock (today feed, entity list, archive)
```

The production site lives in `web_reader/` at the repo root (`assets/design.css`, `assets/app.js`); the kits here are mocks, not the shipped code.

---

## CONTENT FUNDAMENTALS

The wiki is written in **Traditional Chinese** with English technical terms left untranslated. Tone is that of an internal research analyst writing for other engineers — informative, terse, occasionally dry, never marketing-y.

### Voice

- **Third-person observational.** Almost never "you" or "we." The wiki narrates: *"Anthropic 正處於快速擴張與品質爭議並存的關鍵節點"* ("Anthropic is at a critical juncture of rapid expansion alongside quality controversy"). The reader is a peer researcher, not a customer.
- **Source-cited.** Every claim attaches a source line (`Hacker News · 04/30 14:36 UTC`, `Reddit / r/ClaudeAI`). Confidence is signaled — `> ⚠️ 待確認` ("pending confirmation") sits next to unverified items.
- **Non-promotional.** When Anthropic announces a product, the wiki summarizes capability and immediately notes community reaction, including negative. *"Opus 4.7 可以用一個改變來拯救"* ("Opus 4.7 could be saved by one change") is a real pull-quote.

### Casing & punctuation

- **English brand names keep their casing.** Anthropic, Claude Code, Opus, Mythos, Bugcrawl, MCP, Hooks, Skills. Never "claude code," never "Claude-Code."
- **CJK + Latin spacing:** a half-space implied between scripts (the vault relies on the renderer; in CSS we honor it via `text-spacing-trim: trim-start`).
- **No Oxford comma in English fragments;** lists in CJK use `、` not `,`.
- **Sentence-case headings** in English; CJK headings are unstyled (no all-caps equivalent exists).

### Emoji — used as semantic anchors, not decoration

The corpus uses a small, fixed emoji set with **specific meanings.** Do not invent new ones.

| Emoji | Meaning | Where it appears |
|---|---|---|
| ⭐ | Top story / pinned | Daily digest "重點話題" header |
| 🔧 | Technical update | Daily digest section header |
| 💬 | Community discussion | Daily digest section header |
| 💰 | Pricing / billing news | Daily digest section header |
| 📌 | Today's focus / takeaways | End-of-digest summary |
| ✅ | Source succeeded / verified | Source status table |
| ⚠️ | Caution / unverified | Inline next to claims awaiting confirmation |
| ⛔ | Stopped / failed | Pipeline diagrams |
| 🔥 | High discussion heat | Sentiment indicators in overview |
| 📈 | Trending up | Activity indicators |
| 🔒 | Restricted access | Mythos and similar |
| 😊 😐 😤 🤔 | Sentiment tags on posts | Reddit/HN items in 💬 section |

Outside this set, **no decorative emoji.** No 🚀 launches, no 🎉 celebrations, no 💡 tips.

### Specific examples

- A digest item: *"⭐ **[Claude Code refuses requests if your commits mention 'OpenClaw'](url)** — Claude Code 被發現存在異常行為：若 Git 提交訊息中含有特定 JSON 格式的 'OpenClaw' 字串，工具會直接拒絕請求…"* — observation, mechanism, evidence, source line.
- A wiki entity: *"**類型：** product / **狀態：** active / **首次出現：** 2025（正式推出） / **最後更新：** 2026-04-27"* — frontmatter-style metadata block at the top of every entity page.
- Wikilinks: `[[entities/claude-code]]`, `[[news/2026-04-25]]`. We render these as inline tags with a leading `[[` glyph.

---

## VISUAL FOUNDATIONS

Paper and sumi ink, light-first, with a dark theme by token swap.

- **Color:** warm paper background, sumi ink ladder for text, hairline ink-tinted borders, and one accent hue (ochre). No second accent, no red/green status colors.
- **Type:** serif for display and long prose, sans for UI, mono for metadata and code only.
- **Surfaces:** flat. No decorative gradients, no box shadows, corner radius at most 2px (pills excepted).
- **Icons:** inline stroke SVG in UI chrome; emoji stay in digest copy as section markers and are never used as UI icons.
- **Motion:** almost none; short opacity or tint changes on hover.

Exact tokens, limits and the list of banned patterns: `.claude/rules/web-reader-design.md`. Token values: `colors_and_type.css` (its `--shadow-*` tokens are not used on the live site; see the rule file).
