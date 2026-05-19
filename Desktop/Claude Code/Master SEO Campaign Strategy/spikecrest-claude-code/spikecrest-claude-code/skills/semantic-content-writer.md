---
name: semantic-content-writer
description: >
  Full-service semantic SEO content writer for four article types: Boolean Question,
  How-To, Listicle, and Definitional. Handles both NEW article creation and UPGRADES
  of existing articles. Begins every article with live SERP research — fetching and
  analysing the top 1–3 ranking pages for the target keyword to extract common H2
  patterns, schema types, named entities, word count benchmarks, and content gaps.
  SERP intelligence feeds directly into the outline before any writing begins.
  Also applies strict semantic triple sentence format, SPO/EAV structure, keyword
  cluster supplementary query absorption, query fanout methodology, featured snippet
  optimization, and WordPress-ready semantic HTML output with FAQPage schema.

  USE THIS SKILL whenever the user asks to write, create, draft, or upgrade any
  article — especially for behavioral health, pest control, industrial B2B, car hire,
  or any service niche. Trigger on phrases like "write an article", "upgrade this post",
  "content brief", "Boolean article", "listicle", "how-to post", "definitional post",
  "content for [topic]", "rewrite this article", or any request involving SEO content
  production. Also trigger when the user shares an article URL for upgrading, pastes an
  existing article draft, or mentions query fanout.
---

# Semantic Content Writer

A production-grade semantic SEO content writing system for four article types, with
new-article and upgrade variants. Follows NavickSEO's 17-point content production
standard.

---

## Step 0 — Gather Required Inputs

Before writing anything, confirm you have:

| Input | New Article | Upgrade |
|---|---|---|
| Article type (Boolean / How-To / Listicle / Definitional) | ✅ Required | ✅ Required |
| Main query / H1 | ✅ Required | ✅ Required |
| Existing article URL or content | ❌ | ✅ Required |
| New H1 (if rebranding) | ❌ | Optional |
| Client name | ✅ Required | ✅ Required |
| Niche / topic context | ✅ Required | ✅ Required |
| Supplementary queries from keyword map | Preferred | Preferred |
| Internal link plan from content calendar | Preferred | Preferred |

If any required input is missing, ask for it before proceeding.
If supplementary queries or the content calendar are not provided, proceed — but note in Step 2 that fanout is AI-generated rather than cluster-confirmed.

---

## Step 1 — SERP Intelligence Research (Run Before Writing Anything)

Before building the outline, identify what Google currently rewards for this keyword.
The goal is to extract proven on-page and semantic patterns from top-ranking pages so
the article is built to match or exceed SERP winners — not written in isolation.

**Process:**

### 1A — Identify Top-Ranking Pages

Use WebSearch to search the exact target keyword (from Step 0).
Record the top 1–3 organic results. Exclude: ads, YouTube videos, Reddit threads,
news results, and Wikipedia. If fewer than 3 organic results exist, use what's available.

### 1B — Fetch and Analyse Each Page

Use WebFetch on each URL. For each page, extract the following signals:

| Signal | What to extract |
|---|---|
| H1 / page title | Exact wording; where the keyword appears |
| H2 sections | Full list of H2 headings in order — these are the topic clusters Google rewards |
| H3 sub-headings | Topics within each H2; sub-question patterns |
| Estimated word count | Count approximate body text length |
| Schema types | Check `<script type="application/ld+json">` blocks — FAQPage, HowTo, LocalBusiness, Article, etc. |
| Named entities | Specific brands, locations, regulations, statistics, organisations, tools mentioned |
| FAQ topics | Questions answered and the format used (H2 FAQs vs accordion vs schema only) |
| Intro pattern | Does the page answer the main query directly in sentence 1, or does it delay? |
| Table / list use | Where structured data elements (tables, numbered lists) appear |
| CTA approach | How the page converts: soft recommendation, booking link, form, WhatsApp button |

If a page cannot be fetched (JS-rendered, paywall, bot-blocked), skip it and use the
next organic result. Always analyse at least 2 pages before proceeding.

### 1C — Produce a SERP Intelligence Summary

Compile findings into three sections before moving to Step 2:

**① Common patterns (appear in 2–3 top results — Google has validated these):**
- Shared H2 topics (list them — these become priority clusters in Step 3)
- Shared schema types (replicate these)
- Shared entity types (include these in the article)
- Word count range across top results (set the benchmark)
- Intro pattern consensus (direct answer or delayed)

**② Gaps and opportunities (missing from all top results — differentiation levers):**
- Topics the H2s don't cover that query fanout identifies
- Schema types not used that apply to this article type
- FAQ questions not answered
- Entities not mentioned that belong in a complete answer
- These must be included — they make the article more comprehensive than the current #1

**③ On-page benchmark (use to set targets for this article):**
- Target word count: match the highest-performing page in the top 3, or exceed it by 10–15%
- Schema required: list every schema type found across top results
- Table use: yes/no, and what kind (comparison, rate, step-by-step)
- Intro format: direct-answer or context-first

### 1D — Feed SERP Intelligence into Steps 2–3

- Use confirmed common H2 topics as priority clusters in query fanout (Step 3)
- Use gap topics as additional H2 candidates or FAQ questions
- Match or exceed the word count benchmark
- Replicate all schema types identified across top results
- Note the intro pattern consensus — use it or deliberately beat it with a more direct answer

**Do not skip this step.** An article written without SERP research is written blind.
Even if the supplementary queries from Step 2 are rich, SERP research confirms which
topics Google is actively rewarding for this exact keyword right now.

---

## Step 2 — Load Cluster Context (Run Before Fanout)

Before expanding via query fanout, check whether the client's keyword map assigns
supplementary queries to this specific page.

**How to find supplementary queries:**
- Open `clients/[slug]/outputs/carhirenairobi_keyword_map.xlsx` (or equivalent)
- Go to Sheet 2 "Supplementary Map"
- Filter the "Recommended Parent Page" column to match this article's URL slug
- All matching rows are **confirmed targets** — they must be absorbed into the article

**How supplementary queries are absorbed:**
| Supplementary query type | Where it goes in the article |
|---|---|
| Closely related to the H1 (same topic) | H2 section |
| Narrower sub-topic of the main intent | H3 within the relevant H2 |
| Question format (who/what/when/why/how) | FAQ section |
| Definition or explanation variant | Intro paragraph or Definitional H2 |
| Comparison query (X vs Y) | Dedicated comparison H2 or table row |

**Rule:** Every supplementary query assigned to this page must be addressed somewhere
in the article — as a heading, a table row, a list item, or an FAQ answer.
Do not rely on fanout alone if confirmed cluster queries are available.

**Internal link plan:**
- Check `clients/[slug]/outputs/content/content-calendar-12mo.md` for the target page's
  internal link note (shown under "Month X internal links")
- Use those planned URLs as actual `<a href="">` links in the article body
- Do NOT use `[INTERNAL LINK: topic]` placeholders when the real URL is known
- If the URL is not yet live, use the planned slug from the calendar as the href value

---

## Step 3 — Query Fanout (Extend the Cluster)

Query fanout extends the cluster beyond the pre-mapped supplementary queries.
If no keyword map is available, fanout generates the full query set from scratch.

**Process:**
1. List all confirmed supplementary queries from Step 2 first.
2. Take the main query/H1 as the seed query.
3. Expand it into 15–25 semantically related sub-queries covering:
   - Definitional variants (what is X, X meaning, X definition)
   - Causal variants (what causes X, why does X happen)
   - Comparative variants (X vs Y, X or Y)
   - Procedural variants (how to X, steps to X)
   - Outcome variants (X effects, X symptoms, X results)
   - Population variants (X in adults, X in teens, X for women)
   - Temporal variants (how long does X last, X timeline)
   - Authority/credibility variants (X statistics, X research, X treatment)
4. Merge the fanout list with the Step 1 supplementary queries — remove duplicates.
5. Group all queries into thematic clusters — each cluster becomes a candidate H2.
6. Select 4–7 clusters most relevant to user intent and build the outline from them.
7. Prioritise confirmed supplementary queries when selecting clusters.
8. Use PAA (People Also Ask) patterns for FAQ generation, supplemented by
   any question-format supplementary queries from Step 1.

The merged query set drives the entire article structure. Do not skip either step.

---

## Step 4 — Identify Article Type and Action

Determine from user input:
- **Article Type**: Boolean Question | How-To | Listicle | Definitional
- **Action**: New Article | Upgrade Existing

Then load the appropriate template from:
→ `references/article-types.md`

---

## Step 5 — Apply Semantic Writing Rules (Non-Negotiable)

All content, regardless of type, must follow the rules in:
→ `references/semantic-rules.md`

Critical rules to apply at all times:
- **Semantic triple format**: Every sentence = Subject → Predicate → Object (SPO).
  Prefer EAV (Entity → Attribute → Value): "Cognitive behavioral therapy reduces
  depressive symptoms by 50% in 16 sessions." Not: "CBT is a helpful therapy."
- **No fluff**: Delete any word that, if removed, does not change meaning.
- **No contextless words**: Every word must add contextual value.
- **Definitive answers first**: Answer in sentence 1, expand after. Never delay.
- **Short sentences**: Prefer sentences under 20 words. Never exceed 35.
- **No opinion**: Never write "we believe", "arguably", "it seems". State facts.
- **Certitude**: Avoid "will, should, need to, have to" — these are invalid for fact extraction.
- **Numbers over vague qualifiers**: "64% of patients" not "many patients".
- **No pronouns for entities**: Use the entity name, not "it" or "they".
- **Bold the answer, not the search term**.
- **Featured snippet target**: First answer ≤ 320 characters.

---

## Step 6 — Universal Output Requirements (All Types)

Every article output must include ALL of the following:

### Structure
- **Intro**: 1 short paragraph (new: 2 paragraphs for Boolean/Listicle new only)
- **Key Takeaways**: 5–7 bulleted points summarizing the whole article
- **H2 Sections**: 4–7 sections from query fanout clusters
- **FAQs**: 5–7 questions using H3 tags, pulled from PAA patterns in query fanout
- **Conclusion/Summary**: 1–2 sentences max
- **Client Promotion**: 1 short paragraph, natural, non-promotional tone

### Technical
- **Format**: WordPress-ready semantic HTML (copy-paste ready, no Word formatting)
- **Semantic HTML tags**: `<article>`, `<section>`, `<strong>` (answer bolding),
  `<em>`, `<ul>`, `<ol>`, `<li>`, `<table>`, `<thead>`, `<tbody>`, `<blockquote>`
- **FAQPage Schema**: Include JSON-LD at the bottom of the output
- **Sources**: List all cited sources at the end; only `.org` or `.gov` TLDs
- **Outbound links**: 1–2 authority links inline (`.org`/`.gov` only), no competitor links
- **No inline citation links** within body paragraphs (list at bottom only)
- **Internal links**: Use real URLs from the content calendar's internal link plan (Step 1).
  Only fall back to `[INTERNAL LINK: topic]` placeholder if the URL is genuinely unknown.
- **SERP benchmark**: Match or exceed the average word count from Step 1. Use schema types
  identified in Step 1. Cover H2 topics validated by top-ranking pages.

### Word Counts by Type
| Type | New Article | Upgrade |
|---|---|---|
| Boolean Question | 1,500–1,800 | 1,800–2,200 |
| How-To | 2,500–3,000 | 1,800–2,200 |
| Listicle | 1,800–2,200 | 1,800–2,200 |
| Definitional | 2,500–3,000 | 1,800–2,200 |

---

## Step 7 — Validate Before Output

Run this checklist before delivering content:

- [ ] Every stat is verifiable and cited from `.gov`/`.org` source
- [ ] No competitor sites cited
- [ ] First sentence of every H2 answers the heading question directly
- [ ] Intro first sentence matches the required format for the article type
- [ ] Key takeaways are bullets, not prose
- [ ] 5–7 FAQs present with H3 tags
- [ ] FAQPage JSON-LD schema included
- [ ] Client promotion is 1 paragraph, natural, not salesy
- [ ] Word count within range for the type
- [ ] Zero fluff sentences — every sentence passes the deletion test
- [ ] Output is WordPress-ready HTML, not Markdown or Word
- [ ] Every supplementary query from Step 2 is addressed (H2, H3, table row, or FAQ)
- [ ] Internal links use real URLs from the content calendar, not generic placeholders
- [ ] Each article in the same month's cluster cross-links to the other cluster articles
- [ ] Article meets or exceeds the word count benchmark from Step 1 SERP research
- [ ] All schema types identified in Step 1 are implemented
- [ ] H2 topics validated by top-ranking pages are covered; SERP gaps are addressed

---

## Client Promotion Guidelines

The client promotion paragraph must:
- Appear after the conclusion/summary
- Be 3–5 sentences max
- Mention the client by name once
- Refer to their relevant service naturally (e.g., "treatment", "service", "program")
- Never use superlatives ("best", "leading", "top-rated") unless verified
- End with a soft CTA (e.g., "Contact [Client] to learn more about [service].")

---

## Reference Files

Read these files as needed:

- **`references/article-types.md`** — Detailed templates and first-sentence formats
  for all 4 article types (new + upgrade). Read when starting any article.

- **`references/semantic-rules.md`** — Full semantic writing ruleset including
  sentence structure patterns, NLP optimization rules, listing rules, table rules,
  and featured snippet targeting. Read when in doubt about any writing rule.
