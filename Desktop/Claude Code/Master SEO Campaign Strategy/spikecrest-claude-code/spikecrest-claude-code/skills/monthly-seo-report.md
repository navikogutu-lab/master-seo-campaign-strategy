---
name: monthly-seo-report
description: >
  Generate a complete, client-ready monthly SEO report for any local business
  campaign. Produces an executive summary, traffic and rankings section, link
  building update, GBP performance review, content published, and next-month
  action plan — structured for easy client reading with clear wins, concerns,
  and priorities. Customised to the client's niche, location, month number,
  and campaign data.

  USE THIS SKILL whenever the user asks to: write a monthly SEO report, generate
  a client report, produce an SEO update, create a campaign performance summary,
  or write a monthly client deliverable. Trigger on phrases like "monthly report",
  "client report", "SEO report", "campaign update", "monthly SEO update",
  "write the report", "performance report", or any request to produce a
  client-facing SEO summary document. Also trigger when
  `spikecrest-full-seo-campaign` activates Track E Step E2.
---

# Monthly SEO Report Skill

Generates a complete, client-ready monthly SEO performance report.
Professional enough to send directly to clients. Structured for clarity,
not data overwhelm.

---

## Step 0 — Collect Inputs

Check context first. If missing, ask all at once:

```
To write your monthly SEO report:

1. Client / business name
2. Niche and location
3. Month number (e.g. Month 3 of 12) and calendar month
4. Organic traffic this month vs last month (sessions or clicks from GSC)
5. Top 5 keyword ranking movements (keyword + old position + new position)
6. New content published this month (titles + URLs)
7. New backlinks / referring domains acquired (count + notable wins)
8. GBP stats: calls, clicks, directions, new reviews this month
9. Top wins this month (best 2–3 results)
10. Any concerns or issues to flag
11. Planned priorities for next month
```

If the user provides raw GSC or Ahrefs data, extract the key metrics
before building the report. Never ask for data already visible in context.

---

## Step 1 — Generate Report

Produce the full report in clean, client-ready markdown format.
Replace all placeholders with actual data before outputting.

---

**[BUSINESS_NAME] — Monthly SEO Report**
**[MONTH] [YEAR] | Campaign Month [N] of 12**
Prepared by SpikeCrest | [DATE]

---

### Executive Summary

[3–5 bullet points — wins first, then concerns, then forward look]

- ✅ [Primary win — most impressive metric or milestone this month]
- ✅ [Secondary win — second-best result]
- [Neutral or work-in-progress item]
- ⚠️ [Concern if any — honest but constructive framing]
- **Next priority:** [Single most important action for Month N+1]

---

### Organic Traffic & Rankings

**Traffic overview**
| Metric | This month | Last month | Change |
|---|---|---|---|
| Organic sessions / clicks | [N] | [N] | [+/-X%] |
| Impressions (GSC) | [N] | [N] | [+/-X%] |
| Average CTR | [X%] | [X%] | [+/-X%] |
| Average position | [X] | [X] | [+/-X] |

**Top keyword movements**
| Keyword | Previous | Current | Change |
|---|---|---|---|
| [keyword 1] | [pos] | [pos] | [+/-N] |
| [keyword 2] | [pos] | [pos] | [+/-N] |
| [keyword 3] | [pos] | [pos] | [+/-N] |
| [keyword 4] | [pos] | [pos] | [+/-N] |
| [keyword 5] | [pos] | [pos] | [+/-N] |

**Notable:**
[1–2 sentences on what the ranking movements mean — e.g. "The money page
for car hire Nairobi has moved from position 14 to 9, entering the second
page and within striking distance of page 1 with continued link building."]

---

### Link Building

| Metric | This month | Cumulative |
|---|---|---|
| New referring domains | [N] | [N] |
| New backlinks | [N] | [N] |
| Current Domain Rating | [N] | — |

**Tactics run this month:**
- Niche edits: [N] placements secured
- Guest posts: [N] published
- [Other tactic]: [N] completed
- Digital PR: [status — pitched / in progress / links secured]

**Notable wins:**
[List any high-authority links earned this month with domain name and DR]

---

### Local SEO & GBP

| GBP metric | This month | Last month | Change |
|---|---|---|---|
| Phone calls | [N] | [N] | [+/-N] |
| Website clicks | [N] | [N] | [+/-N] |
| Direction requests | [N] | [N] | [+/-N] |
| GBP posts published | [N] | [N] | — |
| New reviews | [N] | [N] | — |
| Current star rating | [X] | [X] | — |
| Total reviews to date | [N] | [N] | — |

**GBP notes:**
[1–2 sentences — e.g. "Review velocity is on track at 6 new reviews this month.
The profile now has 34 total reviews at 4.8 stars, improving Map Pack visibility."]

---

### Content Published

| Title | URL | Type | Status |
|---|---|---|---|
| [Article title] | [URL] | [Cluster / Pillar / Asset] | Published |
| [Article title] | [URL] | [Type] | Published |

**Content notes:**
[1 sentence on content performance — early traffic, internal linking done, etc.]

---

### Next Month Priorities

| Priority | Action | Owner |
|---|---|---|
| 1 | [Most important action] | [SpikeCrest / Client] |
| 2 | [Second priority] | [SpikeCrest / Client] |
| 3 | [Third priority] | [SpikeCrest / Client] |
| 4 | [Fourth priority] | [SpikeCrest / Client] |
| 5 | [Fifth priority] | [SpikeCrest / Client] |

---

*Report prepared by SpikeCrest. Data sourced from Google Search Console,
Ahrefs, and Google Business Profile Insights. Next report: [DATE].*

---

## Step 2 — Formatting Rules

- Lead with wins — clients read the first paragraph and form their impression there
- Never lead with a concern or caveat
- Keep executive summary under 6 bullet points
- Tables for all numeric data — never paragraph form for numbers
- "Notable" sections keep commentary to 1–2 sentences max
- Concerns framed as: what the issue is + what action is being taken
- Next month priorities are specific, not vague (not "continue link building"
  — use "close 10 niche edits targeting [keyword]")

## Step 3 — Output Format

Produce as:
- Clean markdown in conversation (default)
- OR if user requests: create_file as .md to /mnt/user-data/outputs/[client]-report-[month].md
- For client-facing PDF: output markdown, user converts in their tool of choice

---

## Quality Standards

- [ ] All data cells populated — no empty table rows
- [ ] Changes calculated correctly (this month vs last month, direction correct)
- [ ] Executive summary leads with a genuine win — not a neutral statement
- [ ] At least one "notable" section has specific domain names or keyword names
- [ ] Next month priorities are specific and action-oriented
- [ ] Client name appears in header and at least once in body — not "the client"
- [ ] Report reads as professional but human — not automated-sounding
