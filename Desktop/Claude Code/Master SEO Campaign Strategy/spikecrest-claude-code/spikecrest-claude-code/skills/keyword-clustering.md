---
name: keyword-clustering
description: >
  Semantic SEO keyword clustering and cannibalization removal for site architecture planning.
  Use this skill whenever the user asks to clean, cluster, deduplicate, or organise a keyword list —
  including phrases like "remove duplicate intent", "cluster these keywords", "which keywords get their
  own page", "keyword map", "topical map", "content architecture from keywords", or "clean this keyword
  list". Also trigger when the user pastes a raw list of queries and wants to know what pages to build.
  This skill applies strict one-intent-per-page logic, clusters queries into user-defined or inferred
  categories, distinguishes page-worthy queries from supplementary content, and outputs a formatted
  two-sheet Excel workbook: one sheet for Pages to Create and one Supplementary Content Map.
---

# Keyword Clustering Skill

Produces a two-sheet Excel deliverable from a raw keyword list:
1. **Pages to Create** — deduplicated, one primary query per intent, clustered by category
2. **Supplementary Map** — queries that don't deserve a page, mapped to the parent page where they belong

---

## Step 0 — Gather Inputs

Before doing anything, confirm:

| Input | How to get it |
|---|---|
| Raw keyword list | Already in conversation, or ask user to paste it |
| Site URL / niche | Ask if not obvious from context |
| Category names | Ask the user; default to three inferred from niche if not given |
| Output filename | Default: `[domain]_keyword_map.xlsx` |

If the keyword list is already in the conversation and categories are obvious from context, proceed without asking — state your assumed categories and let the user correct.

---

## Step 1 — Intent Deduplication

Go through every query and assign it to an **intent group** — a short label for the core question being asked.

### Same-Intent Signals

Two queries share intent if they satisfy **any** of the following:

- They resolve to the same answer (e.g. "how much is car hire in Nairobi" and "car hire prices Nairobi")
- One is a near-synonym rephrasing of the other ("requirements to rent a car" vs "what documents do I need to hire a car")
- One adds a modifier that doesn't change the page structure needed ("best cars for long trips" vs "best cars for long distance travel Kenya")
- One is a sub-question fully answerable in 1–2 sentences within the other's page ("what is the minimum age to rent a car" is a FAQ inside a Requirements page)
- They would produce identical H1s and content outlines

### Primary Query Selection Rules

When collapsing a group to one primary query, pick the version that is:
1. **Most specific** to the site's geo/niche (include location if relevant)
2. **Most commercial** when multiple intents overlap (prefer transactional/commercial over pure informational if the page can serve both)
3. **Longest meaningful** — the query that would make the best page title and H1

List all removed duplicates in the "Removed Duplicates" column — never discard them silently.

---

## Step 2 — Page Worthiness Test

For each deduplicated primary query, apply this gate:

### ✅ Deserves Its Own Page if ALL are true:
- Can sustain 600+ words of unique, non-repetitive content
- Has a distinct search intent not covered by any other planned page
- Would require its own URL to avoid cannibalising a more valuable page
- Answers a question the target visitor would search as a standalone goal

### ❌ Supplementary Content (not its own page) if ANY is true:
- Answerable in a single paragraph or a data point (a number, date, distance, list item)
- Is a sub-question of another page's core topic
- Would produce a page that's nearly identical in structure to an existing planned page
- Is niche/seasonal/out-of-scope for the site's core service
- Is a duplicate phrasing already captured by another primary query

### Special Cases

| Scenario | Decision |
|---|---|
| Two pages are 80%+ overlapping but cover different audiences | Keep both — note the angle difference |
| A query is commercially strong but very thin | Keep as a page but flag "needs creative depth" in Notes |
| A query is out of scope for the site's niche or geography | Mark "REMOVE — no page" in the Supplementary Map |
| A query answers a competitor's product, not the client's | Mark "REMOVE — no page" |

---

## Step 3 — Cluster Assignment

Assign every **page-worthy** query to a category. Use the user-supplied category names. If none given, infer 3–5 from the niche:

- Group by the broadest topical theme (e.g. "Car Hire in General", "Nairobi", "Car Knowledge")
- A query belongs to only one category — pick the dominant intent
- Within each category, assign a short **Cluster label** (2–4 words) that names the intent group

Also assign the supplementary queries to the same categories in Sheet 2.

---

## Step 4 — Supplementary Placement

For every query that failed the Page Worthiness Test, specify:
- **Reason**: one of — "Same intent as primary", "Single-fact FAQ", "Sub-topic / section", "Data point", "Duplicate phrasing", "Out of scope", "Too niche"
- **Recommended Parent Page**: the exact page title from Sheet 1 where this query should live (as a FAQ block, H2 section, table row, or inline mention)

If no parent page exists in Sheet 1 that can logically absorb the query, flag it as "REMOVE — no page".

---

## Step 5 — Excel Output

Read `/mnt/skills/public/xlsx/SKILL.md` before writing any code.

Build a two-sheet `.xlsx` workbook using `openpyxl`. Follow the colour scheme below.

### Sheet 1: "Pages to Create"

Columns:
| Col | Header | Width | Notes |
|---|---|---|---|
| A | Category | 20 | Colour-coded by category |
| B | Intent Cluster | 24 | Short label |
| C | ✅ Primary Query (Page Title) | 42 | Bold; same category fill |
| D | 🗑 Removed Duplicates (Same Intent) | 58 | Smaller font, grey fill; pipe-separated |
| E | Page Type | 15 | Badge: Transactional / Commercial / Informational |
| F | Notes | 40 | Optional — depth flags, interlinking notes |

**Page Type Colours:**
- Transactional → `FFD700` (gold)
- Commercial → `FFA500` (orange)
- Informational → `90CAF9` (blue)

**Category Colours (assign 3 distinct light fills + matching header colour):**
- Cycle through: `E3F2FD` / `E8F5E9` / `F3E5F5` / `FFF9E6` for backgrounds
- Use `2E86AB` / `1B7A48` / `6A0572` / `C47D0E` for header accents

Row 1: Title banner (navy `1F3864`, white text, merged A:F)
Row 2: Subtitle/instructions (light grey)
Row 3: Column headers (teal `2E86AB`, white text)
Freeze row 3. Row height ~52pt for data rows.

### Sheet 2: "Supplementary Map"

Columns:
| Col | Header | Width |
|---|---|---|
| A | Category | 22 |
| B | Query (No Standalone Page) | 46 |
| C | Reason | 36 |
| D | Recommended Parent Page | 50 |

- Same category colour-coding as Sheet 1
- Parent Page column: `FFF9E6` (light yellow), bold
- "REMOVE — no page" rows: `FFE0E0` (light red), red text
- Footer row explaining red rows

Use `thin_border()` on all data cells. Run `scripts/recalc.py` after saving.

Output file to `/mnt/user-data/outputs/[domain]_keyword_map.xlsx`.

---

## Step 6 — Present & Summarise

After presenting the file, give the user a plain-text summary:

```
Pages to Create: [N total]
  - [Category 1]: [n] pages
  - [Category 2]: [n] pages
  - [Category 3]: [n] pages

Supplementary queries mapped: [N]
Queries recommended for removal: [N]

Key clustering decisions:
  - [2–4 notable decisions worth flagging — e.g. merged intents, pages removed, surprising calls]
```

---

## Quality Checklist

Before delivering, verify:
- [ ] No two rows in Sheet 1 share the same core intent
- [ ] Every supplementary query in Sheet 2 has a named parent page from Sheet 1 (or is marked REMOVE)
- [ ] No query from the original list is silently dropped — it's either in Sheet 1 or Sheet 2
- [ ] Page types are correctly assigned (Transactional = buy/hire/book, Commercial = best/compare/review, Informational = how/what/why/guide)
- [ ] Zero formula errors in workbook
- [ ] Row heights, freeze panes, and column widths match spec
