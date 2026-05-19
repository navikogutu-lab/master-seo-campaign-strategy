---
name: spikecrest-full-seo-campaign
description: >
  The master orchestration skill for running a complete 12-month local SEO campaign
  for any client, niche, or location. Integrates all 25 SpikeCrest SOPs across 5
  tracks: Technical & On-Page, Content Strategy, Link Building (16 SOPs), Local SEO
  & GBP (9 SOPs), and Monitoring & Reporting. Produces the full campaign Gantt,
  niche-calibrated link building plan, content calendar, GBP strategy, review
  generation workflow, Digital PR campaign briefs, reverse relevance plan, local
  content assets, and monthly reporting templates — all customised to the client's
  business, niche, and location from a single brief.

  USE THIS SKILL whenever the user wants to: build a full SEO campaign for a client,
  generate any major SEO campaign deliverable, start a new client onboarding, run
  any of the 25 SOPs for a specific client, or produce campaign materials for a new
  niche or site. Trigger on phrases like "build a campaign", "full SEO plan",
  "onboard a new client", "SEO strategy for [niche]", "generate the campaign",
  "run the [track name] track", "build the Gantt", "link building plan for [client]",
  "GBP strategy for [client]", "content plan for [client]", "reverse relevance for
  [client]", or any request that names a client + a campaign deliverable. Also
  trigger when the user says "new client" or pastes a client brief.

  This skill can run in three modes:
  FULL BUILD — generates all tracks and deliverables for a new client.
  TRACK MODE — runs one of the 5 tracks (e.g. "run the link building track").
  DELIVERABLE MODE — produces one specific output (e.g. "write the Digital PR
  Campaign 1 brief for this client").
---

# SpikeCrest — Full SEO Campaign System

Master orchestration skill for a complete 12-month local SEO campaign.
Adapts to any niche, location, and client. All 25 SOPs are embedded.

---

## System Architecture

Five parallel tracks run across a 12-month timeline:

| Track | SOPs | Primary Output |
|---|---|---|
| A — Technical & On-Page | 6 | Audit, fixes, schema, sitemap, CWV |
| B — Content Strategy | 5 | Topical map, keyword cluster, calendar |
| C — Link Building | 16 | 16-tactic plan with velocity ramp |
| D — Local SEO & GBP | 9 | GBP optimization, posts, reviews, citations |
| E — Monitoring & Reporting | 4 | Monthly reports, KPIs, audits |

Sub-skills available in this environment:
- `keyword-clustering` → keyword map + content architecture
- `semantic-content-writer` → all article types
- `sitemap` → full site sitemap + navigation
- `rank-rent-landing-page` → rank-and-rent / lead gen pages
- `review-generation-workflow` → complete review system
- `linkedin-comment-generator` → LinkedIn engagement
- `barguts-confirmation` → Barguts Tours documents only

---

## Step 0 — Determine Run Mode

Check what the user asked for:

| If the user says... | Mode | Next step |
|---|---|---|
| "new client" / "full campaign" / "full build" | FULL BUILD | → Step 1 |
| "run the [X] track" / "build the [X] plan" | TRACK MODE | → Jump to that track section |
| "write the [specific deliverable]" | DELIVERABLE MODE | → Jump to that deliverable |
| Pastes a client brief with details | FULL BUILD | → Step 1 with available info |

In TRACK MODE and DELIVERABLE MODE, still check if client details are in
context before asking. If they are, proceed. If not, ask for the minimum
needed inputs for that track only.

---

## Step 1 — Client Brief Intake

If missing from context, ask all at once — never one at a time:

```
To build your SEO campaign, I need the client brief:

BUSINESS
1. Business / brand name
2. Website URL (or "new site" if not built yet)
3. Niche / service type (e.g. car hire, pest control, dental, rehab, landscaping)
4. Location(s) served (primary city + any secondary areas)
5. Business type: Local (serves one city) / Regional / National / Multi-location

CURRENT STATE
6. Current Domain Rating / DA (Ahrefs or Moz — or "unknown")
7. GBP status: Not set up / Set up, not optimised / Optimised
8. Approximate monthly organic traffic (GSC — or "unknown")
9. Top 3–5 competitors (domain or business name)

CAMPAIGN CONTEXT
10. Primary money pages / target keywords (or "I'll generate these")
11. Monthly budget range (link building + content): e.g. $500–$1,000 / $1,000–$3,000
12. Campaign start date (Month 1 = when?)
13. Any existing content assets, linkable tools, or resources?
14. YMYL niche? (health, finance, legal, addiction treatment) → Y / N
```

Store all answers as client variables. Reference them in every deliverable.
Proceed to Step 2 without waiting for confirmation.

---

## Step 2 — Niche Calibration Engine

Before generating any track output, run this calibration. This determines
the language, tactics, priorities, and tone for every deliverable.

### 2A — Transaction Language Map

Define the niche-specific terms used throughout ALL scripts, posts, and content:

| Variable | How to determine |
|---|---|
| `TRANSACTION` | The primary service event: trip / appointment / job / booking / session / treatment / consultation / installation / project |
| `CUSTOMER` | What you call them: customer / client / patient / guest / resident / member |
| `COMPLETION_MOMENT` | When the job ends: end of trip / discharge / sign-off / checkout / handover / final walkthrough |
| `PRIMARY_SERVICES` | 3 core services: e.g. airport transfer, self-drive, chauffeur / cleaning, extermination, inspection |
| `REVIEW_TIMING` | When to ask: 2–4hrs after (service) / next morning (dental/medical) / upon completion (trades) / on discharge (rehab) |
| `CRM_TRIGGER` | What marks job done in CRM: "Trip Completed" / "Job Signed Off" / "Appointment Complete" / "Patient Discharged" |

### 2B — YMYL Flag

If niche is health, addiction treatment, mental health, legal, or financial:
- Set `YMYL = TRUE`
- Content must follow E-E-A-T rules: author credentials, cited sources (.gov/.org only), medical/professional review notes
- Link building prioritises authoritative editorial sources over volume
- No thin content — minimum 1,800 words per article
- GBP description must avoid any claims that could be interpreted as medical advice

If `YMYL = FALSE`: standard content rules apply.

### 2C — Competition Level

| DR of top competitors | Competition level | Link building approach |
|---|---|---|
| 60–90+ | Very High | Digital PR first, then niche edits at scale |
| 40–60 | High | Guest posts + niche edits, 1 PR campaign |
| 20–40 | Medium | Resource pages + broken links + niche edits |
| 0–20 | Low | Citations + niche edits sufficient early on |

Set `COMPETITION = [level]` and use to determine link velocity targets.

### 2D — Link Building Tactic Priority by Niche

Order the 16 tactics by ROI for this niche:

**Behavioral health / rehab / medical:**
1. Digital PR (data studies, CDC/SAMHSA citations)
2. Guest posts (health publications, psychology blogs)
3. Resource page outreach (.edu, .org, hospital sites)
4. Niche edits (health/wellness content)
5. Podcast appearances (healthcare marketing shows)
6. Broken link building (health resource pages)
7. Local content assets (treatment statistics, cost guides)
8. Reverse relevance (bridge content via insurance/therapy topics)
9. Forum links (Reddit r/REDDITS: stopdrinking, mentalhealth)
10. Tiered links (T2/T3 support)

**Local services (pest control, car hire, landscaping, trades):**
1. Local content assets (geo-targeted guides, data)
2. Citations — generic / niche / geo
3. GBP optimization and posting (highest local ROI)
4. Resource page outreach (local directories, chamber of commerce)
5. Niche edits (home/service blogs)
6. Reverse relevance (bridge content via broader topic)
7. Broken link building (local resource pages)
8. Guest posts (home improvement, local blogs)
9. Digital PR (local data angle — e.g. traffic report, cost study)
10. Tiered links + social signals

**B2B / Industrial / SaaS:**
1. Guest posts (industry publications)
2. Podcast appearances (B2B shows)
3. Linkable assets (ROI calculators, benchmark reports)
4. Digital PR (industry data studies)
5. Niche edits (trade publications)
6. Resource page outreach
7. Reverse relevance
8. Forum links (LinkedIn groups, industry forums)
9. Broken link building
10. Tiered links

Store as `TACTIC_ORDER` — use in Track C.

---

## Step 3 — Generate 12-Month Campaign Gantt

Build the full campaign Gantt using the HTML visualizer. Adapt the 48 standard
deliverables to this client's niche, competition level, and budget.

### Gantt Customisation Rules

**If budget is LOW ($200–$500/month):**
- Reduce niche edits to 3–8/month (not 30)
- Remove podcast outreach (defer to Month 6+)
- Keep Digital PR but target Tier 2/3 publications only
- GBP posting: 3/week minimum
- Content: 2–3 pieces/month (not 4–8)

**If budget is MID ($500–$1,500/month):**
- Standard Gantt. Niche edits 5–15/month
- 1 Digital PR campaign per quarter
- Content: 4–6 pieces/month

**If budget is HIGH ($1,500+/month):**
- Accelerated velocity. Niche edits 15–30/month from Month 3
- Monthly Digital PR pitches (not quarterly campaigns)
- Content: 6–10 pieces/month
- Add podcast appearances from Month 2

**If new site (DR 0–5):**
- Extend foundation phase to Month 1–3 (not 1–2)
- Delay link building to Month 2 (not Month 1)
- Heavy technical and on-page focus in first 6 weeks
- Schema in Month 1 is non-negotiable

**Output:** Generate the Gantt as an interactive HTML widget using the
visualizer. Use the same 5-track colour coding:
- Pre-Launch: amber (#fbbf24) — `.bpl` CSS class
- Technical: blue (#3b82f6)
- Content: green (#22c55e)
- Links: orange (#f97316)
- GBP: teal (#0d9488)
- Reporting: slate (#64748b)

**Pre-Launch block (mandatory):** Insert a Pre-Launch track ABOVE Track A.
It spans Week 1 of Month 1 only. Include these 7 rows, one per checklist category:
1. Technical — HTTPS, canonical, robots.txt, XML sitemap, indexability, status codes (8 tasks)
2. Architecture — site hierarchy, click depth, internal linking, orphan pages, breadcrumbs (5 tasks)
3. On-Page — keyword mapping, title tags, meta descriptions, H1s, content depth, semantic SEO (6 tasks)
4. Performance — page speed (<2.5s LCP), mobile, image optimisation, code minification (4 tasks)
5. Schema — LocalBusiness, BreadcrumbList, FAQPage, Service structured data (1 task)
6. Tracking — GA4 setup & verify, conversion tracking (WhatsApp click, phone tap, forms) (2 tasks)
7. Testing — verification crawl, fix remaining errors, manual QA sign-off (3 tasks)

Track header label: "▶ Pre-Launch: Site Setup & Remediation (Week 1, M1 — implement audit fixes; verify site is clean before any active track begins) · see pre-post-launch-checklist.html"

Label each row with the client name and niche.

---

## Track A — Technical & On-Page SEO

### A1 — Pre-Launch: Site Setup & Remediation

**What this phase is:** Actions implemented AFTER the initial audit has identified
issues and BEFORE the active campaign begins. This is not the discovery audit —
it is the fix-and-verify phase. The site must pass all checks before any content,
link building, or GBP track goes live.

**Output:** Generate an interactive standalone HTML file saved to
`clients/[slug]/outputs/pre-post-launch-checklist.html`. Use dark theme (#0d1117),
checkbox state saved in localStorage, progress bars per phase. Do NOT output a
static markdown checklist — always generate the interactive HTML.

**Pre-Launch tasks — 29 items across 7 categories:**

**Technical (8 tasks — High priority):**
- HTTPS enforced; no mixed content errors
- Canonical version chosen; 301 redirect to single version (https, non-www or www)
- robots.txt reviewed; no Disallow / and only private sections blocked
- XML sitemap generated with indexable URLs only; submitted to GSC
- All key pages are indexable (no erroneous noindex tags)
- All key pages return 200 status; no 404s or redirect chains on live URLs
- Self-referencing canonical tags present on every page
- URLs are clean, readable, keyword-focused — no parameters or session IDs

**Architecture (5 tasks — High priority):**
- Site hierarchy logical: Home → Services/Fleet → Individual page
- All important pages reachable within 3 clicks from homepage
- Contextual internal links with keyword-relevant anchor text in place
- No orphan pages — every published page linked to internally
- Breadcrumb navigation active on all non-homepage pages with BreadcrumbList JSON-LD

**On-Page (6 tasks — High priority):**
- One primary keyword assigned per page; no two pages targeting the same intent
- Title tags: 50–60 characters, primary keyword included, unique per page
- Meta descriptions: 140–160 characters, keyword + CTA, unique per page
- One H1 per page, aligned with search intent; no duplicate H1s site-wide
- Money pages cover topic comprehensively: FAQs, comparisons, rates, trust signals
- Semantic SEO: related entities and terms used on each page

**Performance (4 tasks — High/Medium priority):**
- LCP < 2.5s on mobile — tested via PageSpeed Insights
- Mobile-responsive: no horizontal scroll, tap targets ≥ 48px
- Images compressed, converted to WebP, lazy-load active
- CSS/JS minified; render-blocking resources deferred

**Schema (1 task — Medium priority):**
- Structured data added: LocalBusiness, BreadcrumbList, FAQPage, Service
- If YMYL=TRUE: add MedicalOrganization or relevant health schema
- Validate all schema in Google Rich Results Test before go-live

**Tracking (2 tasks — High priority):**
- GA4 installed; data stream verified; GSC connected
- Conversion events tracking: WhatsApp click-to-chat, phone tap, contact form

**Testing (3 tasks — High priority):**
- Verification crawl (Screaming Frog): run AFTER all fixes are applied to confirm
  zero critical errors remain — this is not the discovery audit, it confirms fixes worked
- Fix any residual errors found in the verification crawl before sign-off
- Manual QA: test all forms, navigation, WhatsApp, mobile UX on a real device

---

### A1b — Post-Launch: Periodic Health Checks

**What this phase is:** Ongoing audits run monthly throughout the active campaign
to confirm everything is working correctly. These are recurring monitoring checks,
not one-time setup tasks.

**Output:** Included in the same `pre-post-launch-checklist.html` file as a
separate "Post-Launch: Periodic Health Checks" phase block with its own progress
bar and checkboxes.

**Post-Launch tasks — 19 items across 8 categories:**

**Indexing (4 tasks — run monthly):**
- Check all money pages are indexed via `site:domain.com` search
- Review GSC Index Coverage report for errors and excluded pages
- Confirm XML sitemap status shows Success in GSC → Sitemaps
- Submit any new priority pages via GSC URL Inspection → Request Indexing

**Crawling (3 tasks — run monthly):**
- Monitor GSC Crawl Stats for crawl frequency and anomalies
- Identify crawl waste (tag pages, pagination, admin paths) and block via robots.txt
- Optimise crawl budget via internal linking from high-crawl-frequency pages

**Ranking (2 tasks — run monthly):**
- Track keyword rankings for all money page target keywords; record MoM movement
- Monitor GSC Search Results: impressions, clicks, CTR, average position

**Technical (2 tasks — run monthly):**
- Monitor for new 404s and redirect chains; fix within 48 hours of detection
- Check Core Web Vitals in GSC (LCP, CLS, INP) and PageSpeed Insights

**Optimisation (3 tasks — run monthly):**
- Add internal links from high-authority pages to newly published pages
- Expand content on pages with high impressions but low CTR
- Rewrite title tags and meta descriptions for pages at positions 5–20 with CTR < 2%

**Authority (1 task — ongoing):**
- Track C link building is active: citations, directories, guest posts, digital PR

**UX (2 tasks — run monthly):**
- Validate GA4 conversion events are firing on WhatsApp, phone, and forms
- Analyse engagement rate, bounce rate, session duration by landing page in GA4

**Local SEO (1 task — run monthly):**
- GBP health check: photos, services, description, Q&A, review velocity

### A2 — Competitor Analysis Framework

For each of the 3–5 competitors:
1. Domain Rating / referring domains count (Ahrefs)
2. Top pages by traffic (Content Gap analysis)
3. Top linked pages (link gap targets)
4. Primary GBP categories (use Competitor GBP Categories SOP)
5. Content topics they rank for that client doesn't
6. Anchor text distribution
7. Backlink gap = competitor RDs − client RDs ÷ 12 = monthly RD target

Output a competitor gap table with the monthly referring domain target.

### A3 — Schema Markup Plan

Generate the JSON-LD markup blocks for:
1. Organization or LocalBusiness (with NAP)
2. BreadcrumbList (for all key pages)
3. FAQPage (for content pages — pull from page H2s)
4. Service (one per primary service page)
5. If YMYL=TRUE: MedicalOrganization + relevant health schemas

Output ready-to-paste JSON-LD for each page type.

---

## Track B — Content Strategy

### B1 — Topical Authority Map

Generate a topical map with 3 levels:
- **Pillar pages** (3–5): broad topic hubs, 2,000–3,000 words
- **Cluster pages** (20–40): supporting posts, 1,200–1,800 words
- **Supplementary** (FAQ, comparison, location pages): 600–900 words

Use the `keyword-clustering` skill for the raw keyword list if provided.
Otherwise generate a recommended keyword set from the niche + location inputs.

Map each cluster page to its parent pillar. Show internal link direction.

### B2 — 12-Month Content Calendar

Produce a month-by-month content schedule:

| Month | Content volume | Focus |
|---|---|---|
| 1–2 | Core pages only | Commercial + service pages |
| 3 | 2–3 pieces | First cluster articles |
| 4–6 | 4–6 pieces/month | Pillar + cluster expansion |
| 7–9 | 6–8 pieces/month | Authority content + linkable assets |
| 10–12 | 6–10 pieces/month | Topical saturation + Digital PR assets |

For each content piece, specify:
- Title / H1
- Article type (Boolean / How-To / Listicle / Definitional)
- Target keyword
- Internal links: which pages it should link to
- Whether it's a linkable asset (attracts external links)

Use the `semantic-content-writer` skill to produce each article.

### B3 — Linkable Asset Schedule

Plan 8–12 linkable assets over 12 months:

**Asset types (choose 2–4 per niche):**
- Cost / pricing calculator (interactive tool)
- Industry data study (original research)
- Ultimate guide / hub page
- Local resource directory
- Free checklist / download
- Industry benchmark report
- Interactive locator / map tool
- Statistics page (cited, updated annually)

For each asset:
- Asset name + URL slug
- Why it attracts links (which linker pool)
- Outreach targets (3–5 specific site types)
- Build month
- Internal link to money page

### B4 — Reverse Relevance Plan

For each primary money page, identify:
1. **Money page** — target keyword + URL
2. **Bridge pages** (2–3) — broad informational content adjacent to niche
   - Must be genuinely useful to a different linker pool than the money page
   - Each bridge page targets a different outreach audience
3. **Cluster content** (4–6) — supporting articles linking to bridge + money page
4. **Anchor text** for internal links → money page:
   - Branded (30%) / Partial match (25%) / Exact match (15%) / Generic (30%)

Output: architecture diagram description + table of all pages and links.

### B5 — Pillar Content Briefs

For each pillar page identified in B1, produce:
- H1 + target keyword
- Query fanout (15–25 sub-queries)
- Outline (H2s + H3s)
- Word count target
- Schema type
- Internal linking map (which clusters link here, where does this link out)
- E-E-A-T notes (if YMYL=TRUE: author credentials required, sources list)

---

## Track C — Link Building System (16 SOPs)

Run this track against the `TACTIC_ORDER` from niche calibration.
Build the full 12-month link building plan with velocity ramp.

### C1 — Velocity Targets

Calculate from competitor gap analysis (Track A2):

| Phase | Months | Referring domains/month |
|---|---|---|
| Foundation | 1–2 | 8–15 |
| Launch | 3 | 15–25 |
| Scaling | 4–6 | 25–40 |
| Authority | 7–9 | 40–65 |
| Compound | 10–12 | 60–80+ |

Scale these DOWN if budget is LOW. Scale UP if budget is HIGH or competition is
Very High and client needs to close a large DR gap.

### C2 — Month-by-Month Tactic Schedule

**Month 1:**
- Backlink audit (full 10-step framework)
- Citation build: generic + niche + geo
- Homepage link building (niche edits or resource links)
- Linkable asset 1: define + begin build

**Month 2:**
- Resource page outreach (begin)
- Niche edits: 5–10
- Broken link prospecting (build target list)
- Tier 2 links: 2–5 Web 2.0 posts supporting Month 1 links
- Social signal distribution: set up profiles, begin posting
- Podcast: set up Spotify for Creators, publish first episode
- Linkable asset 1: publish + begin outreach

**Month 3:**
- Digital PR Campaign 1: publish data study, pitch 50–100 journalists
- Guest post outreach: 30–50 prospects, site score ≥ 6/10
- Broken link execution: close 3–8 from Month 2 list
- Podcast guest outreach: build list of 30–50 shows
- Forum link building: 3–5 contextual placements/day
- Niche edits: 8–12
- Tier 2 + Tier 3: support Month 2–3 Tier 1 links

**Month 4–6:**
- Niche edits: scale to 10–20/month
- Guest posts: 1–2/week
- Podcast appearances: 1–3 per month
- Reverse relevance: build 1–2 bridge pages/month with outreach
- Local content assets: 1 per month, outreach immediately
- Forum: daily (15–30 min, 3–5 threads)
- Social: LinkedIn + X weekly insight posts
- Monthly backlink audit: anchor review, lost links, gap analysis

**Month 7:**
- Digital PR Campaign 2: behavioral insights / newsjacking angle
- Podcast + PR hybrid: pitch data to journalists AND podcast hosts simultaneously
- Niche edits: 15–25/month
- All ongoing tactics continue

**Month 8–9:**
- Linkable asset 3: interactive tool or benchmark report
- Podcast: authority stacking (3+ appearances secured)
- Reverse relevance: 3–5 bridge pages active

**Month 10:**
- Digital PR Campaign 3: annual data report (strongest linkable asset format)
- 150+ journalist pitches
- Competitor link gap: final audit, replicate all top sources
- Niche edits: 20–30/month

**Month 11–12:**
- Full tier stack maintained (T1 + T2 + T3)
- Annual link audit: all 10 Backlink Audit SOP steps
- Year 2 strategy brief

### C3 — Outreach System

For each tactic, specify:

**Niche edits:**
- VA-driven prospecting: 20–50 prospects/day
- Qualification: organic traffic confirmed in Ahrefs, topical match, no spam footprint
- Pitch: value-add framing only (not "please add my link")
- Follow-up: Day 3, one time only
- Track: Google Sheet CRM (URL, contact, type, status, anchor, target page, DR, date)

**Guest posts:**
- Site qualification score ≥ 6/10 (traffic + relevance + outbound link quality + spam check)
- Content: hook → context → deep explanation → case examples → action steps
- Link rules: 1–2 contextual links max, natural anchor
- Pitch: 2–4 topic ideas tailored to their audience

**Digital PR:**
- Data sources: Ahrefs, Google Trends, GSC, CDC/WHO (YMYL), public datasets
- Hook test: Is this surprising? Emotional? Statistically valuable?
- Pitch structure: 1 hook sentence, 2–3 key findings, why it matters, full report link, offer comment
- Tier 1 targets: Forbes, Healthline, Psychology Today (YMYL) / Business Daily Africa, The Standard (local)
- Tier 2 targets: niche blogs, industry publications
- Tier 3 targets: local media, regional news

**Podcast:**
- Pitch TOPICS not personal identity: "Why [niche] websites lose traffic after Google updates"
- Filtering: active last 60 days, accepts guests, relevant audience
- Secure: show notes link + website link in bio section
- Repurpose: each episode → blog snippet → LinkedIn post → forum link → social clip

**Broken link building:**
- Find via Ahrefs: competitor 404 pages with existing backlinks
- Rebuild content: use Wayback Machine, make it better than original
- Pitch: fix-first framing — "noticed a dead link on your page"
- Reply rate target: 5–15% / Link conversion: 2–8%

### C4 — Anchor Text Distribution

Maintain this ratio across ALL Tier 1 links:

| Type | Target | Examples |
|---|---|---|
| Branded | 30% | "[Business Name]", "[Brand] services" |
| Partial match | 25% | "[niche] in [city]", "hire a [service]" |
| Exact match | 15% | "[primary keyword]" |
| Naked URL | 15% | "yourdomain.com" |
| Generic | 15% | "click here", "learn more", "this resource" |

Audit monthly. If exact match exceeds 20%, pause exact match anchors for 4–6 weeks.

### C5 — Local Content Asset Plan

For local/service niches, generate:

**Asset 1 (Month 4):** Pricing / rates comparison for the niche in the location
- Attracts: travel/finance/comparison blogs, journalists, expat sites
- Outreach: pitch as data resource for "[niche] cost in [city]" articles

**Asset 2 (Month 5):** Complete local guide (driving, treatment, service options)
- Attracts: embassies, NGOs, relocation firms, hotel concierge pages
- Outreach: submit to resource page lists, pitch as newcomer reference

**Asset 3 (Month 7):** Interactive tool (calculator, locator, comparison)
- Attracts: passive links from bloggers who embed it
- Build: React component with shareable output URL

**Asset 4 (Month 9):** Local data study (statistics, trends, benchmark for niche in location)
- Attracts: local journalists, industry publications
- Digital PR hook: "[City] [Niche] Market Report [Year]"

---

## Track D — Local SEO & GBP (9 SOPs)

### D1 — GBP Setup & Verification (Month 1)

1. **Pre-check:** Search business name + location on Google Maps. Claim if exists.
   Never create a second listing. Follow: Check Existing Listing SOP.
2. **Business name:** Legal name ONLY — zero keywords, zero city names.
   Keyword stuffing = suspension risk.
3. **Primary category:** Use competitor category audit (View Page Source method).
   Choose most revenue-relevant category.
4. **Secondary categories:** Add 3–5 based on actual services offered.
   Cross-reference top 3 Map Pack competitors for patterns.
5. **Address/SAB:** Physical address if customers visit. Service Area Business if mobile.
6. **Description:** What / who / where / USP. 750 chars max. No links. No spam.
7. **Hours, phone, website:** Must match site and all citations exactly (NAP).
8. **Photos:** Logo, cover, team, fleet/products, location shots. Real photos only.
9. **Verification:** Follow Google's method. Do not create multiple requests.
10. **Post-verification:** Add services, products, FAQs immediately.

### D2 — Competitor GBP Category Audit (Month 1)

For each top 3 Map Pack competitor:
1. Find listing on Google Maps
2. Note visible primary category
3. Right-click → View Page Source → Ctrl+F → paste primary category
4. Identify all secondary categories in source code
5. Document in competitor research sheet
6. Compare against client's current categories
7. Update client categories based on findings (only genuine matches)

Output: category comparison table with recommended primary + secondary for client.

### D3 — Citation Strategy (Month 1–2)

**Audit first:**
- Search "business name + location" → find all existing citations
- BrightLocal scan → export list
- Fix: wrong NAP, duplicates, incomplete fields

**Build in order:**
1. Generic: Yelp, Yellow Pages, Foursquare, Bing Places, Apple Maps
2. Niche: industry-specific directories for this niche
3. Geo: local business directories for this city/region

**Niche citation targets:**
- Car hire: TripAdvisor, SafariBookings, road trip directories
- Pest control: HomeAdvisor, Angi, Thumbtack, pest control directories
- Dental: Zocdoc, Healthgrades, dental associations
- Rehab/behavioral health: Psychology Today, SAMHSA locator, NAATP member directories
- Landscaping: HomeAdvisor, Angi, Houzz, local garden centres

GBP is always the NAP source of truth — every citation must match it exactly.

### D4 — GBP Optimization (Month 1, refresh quarterly)

Full optimization checklist:
- [ ] Business information 100% complete (all fields)
- [ ] Primary category: most revenue-relevant (competitor-validated)
- [ ] Secondary categories: 3–5 added, all genuine
- [ ] Description: keyword-rich, location-specific, 750 chars, no links
- [ ] Website URL: location/service page (not generic homepage)
- [ ] Services: full list with descriptions
- [ ] Products: added if applicable
- [ ] Appointment/booking link: added if service allows pre-booking
- [ ] Reviews: process active and generating (see D6)
- [ ] Posts: scheduled and publishing (see D5)

### D5 — GBP Posting System (Month 2+, ongoing)

**Frequency target:** 3–7 posts/week (minimum 3 — never 1/month)

**5-type rotation (repeat weekly):**

| Day | Post type | Purpose |
|---|---|---|
| Mon | Offer / promotion | Drive bookings |
| Tue | Educational tip | Build topical relevance |
| Wed | Service update / news | Entity signals |
| Thu | (optional) Bonus or rest | |
| Fri | Social proof / testimonial | Trust + conversion |
| Sat | Local relevance | Geo-targeting signals |
| Sun | Rest | |

**Per-post requirements (from GBP Posting SOP):**
- Keyword: map each post to a primary keyword + geo-modifier
- Image: 1200 x 900px, keyword-rich filename (car-hire-nairobi.jpg)
- Body: hook → value → CTA (100–300 words)
- CTA button: Call Now / Book Today / Learn More
- URL: rotate between homepage, service pages, landing pages — track with UTM
- Never duplicate posts — vary structure every week

**Advanced tactics:**
- Entity building: consistently mention services + locations + brand name
- Topical clusters: group posts by theme for 2–3 week blocks
- Local signals: reference nearby landmarks, local events, area names
- Engagement: ask questions in post body to drive interaction

### D6 — Review Generation Workflow (Month 1 setup, Month 2+ execution)

**Setup (Month 1 — one-time):**
- Generate direct Google review link from GBP dashboard
- Create Bitly short link (branded slug recommended)
- Add CTA to all staff email footers
- Add review link to invoice/receipt template
- Build /review-us page on website
- Record 60-second screen tutorial video
- Set up CRM automation trigger (see below)
- Brief all staff on verbal ask script

**CRM automation sequence:**
- Trigger: job/trip/appointment marked "Completed" in CRM
- Step 1: Wait 2–4 hours → send WhatsApp (or SMS fallback)
- Step 2: Wait 3 days → if no review → send email follow-up
- Step 3: Wait 4 days → if no review → send final WhatsApp
- Step 4: Close sequence at Day 14 regardless. Tag: "Sequence Complete"
- Rule: maximum 3 messages per customer. Hard limit — never exceed.

**Review velocity targets:**
- Month 1–3: 2–4 reviews/month (system just started)
- Month 4–6: 4–8 reviews/month
- Month 7–9: target 50+ total reviews
- Month 10–12: target 100+ total reviews

**Staff scripts:** Run the `review-generation-workflow` skill for the full
script set customised to this client's niche and transaction type.

### D7 — Fake Review Management (as needed)

When a suspicious review appears:
1. Check internal records — is this a real customer?
2. If NO record: post calm professional public response (acknowledge, invite
   direct contact, do NOT argue or accuse)
3. Flag via 3-dot menu → Report Review → correct violation category
4. If not removed in 5–7 days → Google Review Management Tool
5. If still live and harmful → Google Business Profile Support with evidence
6. Continue review generation — volume offsets individual fake negatives

**Signs of fake reviews:** No customer record, bulk timing, empty/new reviewer
profile, false claims, competitor sabotage pattern

### D8 — Daily GBP Management Checklist

Every working day (10 min):
- [ ] Check new reviews → respond within 24 hours
- [ ] Check Q&A section → answer new questions
- [ ] Check messages → respond if messaging enabled
- [ ] Check for suggested edits from users → approve or reject
- [ ] Monitor for spam competitor listings → flag immediately
- [ ] Check for profile suggestions from Google → review and action

### D9 — Monthly GBP Performance Review

Track in GBP Insights each month:
- Searches: branded vs discovery ratio (discovery growth = SEO working)
- Actions: calls, website clicks, direction requests, bookings
- Photo views vs competitor photo views
- Top performing posts (double down on those topics next month)
- Review count + average rating delta

Report these in the monthly client report.

---

## Track E — Monitoring & Reporting

### E1 — Keyword Tracking Setup (Month 1)

- Establish baseline rankings for all target keywords (GSC + Ahrefs/SEMrush)
- Set up rank tracking: primary money pages, pillar pages, top cluster pages
- Document baseline organic traffic, impressions, CTR from GSC
- Record GBP baseline: calls, clicks, directions, searches

### E2 — Monthly Client Report

Produce each month (Month 2+). Include:

**Executive summary:** 3–5 bullet points — wins, concerns, next steps

**Traffic & rankings:**
- Organic sessions (MoM + YoY)
- Top 10 keyword movements (up/down/new)
- New keywords entering top 10/top 3
- Pages gaining/losing traffic

**Link building:**
- New referring domains acquired this month
- Cumulative DR growth
- Links by type (niche edits, guest posts, PR, etc.)
- Any notable wins (high-authority links)

**GBP / Local:**
- GBP calls, clicks, directions (MoM delta)
- New reviews count + star rating
- Top performing GBP posts
- Citation count update

**Content:**
- New pages published
- Top performing new content
- Content updated/upgraded

**Next month priorities:** 3–5 specific action items

### E3 — Quarterly SEO Audit (Months 3, 6, 9, 12)

Full audit covering:
- Technical: crawl errors, CWV, indexation, redirect chains
- Content: thin pages, cannibalization, content gap vs competitors
- Links: lost links, toxic links, anchor distribution, competitor gap update
- GBP: category check, citation drift, review velocity
- Rankings: keyword cluster performance, pillar page traction

Output: audit report + prioritised fix list for next quarter.

### E4 — Annual Link Audit + Year 2 Strategy (Month 12)

Full 10-step backlink audit:
1. Domain overview analysis (DR, total RDs, traffic trend)
2. Referring domains quality audit (% high vs low authority)
3. Anchor text profile analysis (risk assessment)
4. Top linked pages analysis (distribution map)
5. Link type classification (editorial vs guest vs directory vs forum)
6. Toxic link risk assessment (disavow candidates)
7. Link velocity analysis (growth curve vs spikes)
8. Competitor backlink benchmarking (gap vs top 3)
9. Opportunity mapping (what to target in Year 2)
10. Year 2 strategy brief based on findings

---

## Output Modes

### FULL BUILD

Run all five tracks in sequence. Produce:
1. Campaign summary card (niche, targets, budget, timeline)
2. Niche calibration output (transaction language, competition level, tactic order)
3. 12-month Gantt (HTML widget, interactive — with pre-launch amber block above Track A)
4. Pre & post-launch interactive HTML checklist (saved to `outputs/pre-post-launch-checklist.html`)
   - Pre-launch: 29 tasks across 7 categories — site setup & remediation after audit, before campaign go-live
   - Post-launch: 19 tasks across 8 categories — periodic health checks run monthly during active campaign
   - Dark theme, localStorage state, progress bars per phase
5. Content calendar (12 months, by article)
6. Link building plan (phased, with velocity targets)
7. GBP strategy (all 9 SOPs, phased)
8. Reporting templates (monthly + quarterly)

After delivering, offer:
- "Generate any individual deliverable from this campaign"
- "Write content for any article in the calendar"
- "Build the review generation workflow HTML file"
- "Generate the Digital PR pitch for Campaign 1"

### TRACK MODE

Run only the requested track. Ask for client brief inputs relevant to
that track only if they're not already in context.

### DELIVERABLE MODE

Produce the specific output requested. Examples:
- "Write the GBP posts for Month 3" → use D5 + client variables
- "Write the Digital PR pitch for Campaign 1" → use C3 data study format
- "Generate the reverse relevance plan for [money page]" → use B4
- "Build the review workflow" → activate `review-generation-workflow` skill
- "Write the monthly report for [month]" → use E2 template

---

## Niche Adaptation Matrix

| Variable | Car hire | Pest control | Dental | Rehab / behavioral health | Landscaping |
|---|---|---|---|---|---|
| TRANSACTION | trip / booking | job / treatment | appointment | admission / treatment | project / job |
| CUSTOMER | customer / guest | customer / client | patient | patient / resident | client / homeowner |
| COMPLETION | end of trip / return | sign-off | checkout | discharge | final walkthrough |
| REVIEW timing | 2–4 hrs after return | same day, end of job | next morning | on discharge (sensitively) | on project completion |
| CRM trigger | Trip Returned | Job Complete | Appointment Complete | Patient Discharged | Project Signed Off |
| YMYL | No | No | Partial (medical) | Yes — full YMYL | No |
| Competition | Medium (local) | Medium–High | High | Very High | Low–Medium |
| Best Digital PR angle | Cost data, road routes | Infestation reports, season data | Dental cost studies | Treatment search trends, CDC data | Garden trends, lawn care costs |
| Best local asset | Price comparison, route calculator | Infestation map, service checklist | Cost guide by procedure | Treatment resources directory | Lawn care calendar, cost estimator |
| GBP primary category | Car Rental Agency | Pest Control Service | Dentist | Rehabilitation Center | Landscaper |
| Top citation targets | TripAdvisor, local directories | HomeAdvisor, Angi, pest directories | Zocdoc, Healthgrades | SAMHSA, Psychology Today | Houzz, Angi, HomeAdvisor |

---

## Quality Standards

Every deliverable produced by this skill must meet:

**Completeness:** All placeholders replaced with actual client variables.
No [INSERT HERE] left in any client-facing document.

**Niche accuracy:** All language uses the correct TRANSACTION, CUSTOMER,
and COMPLETION terms for this niche.

**YMYL compliance:** If YMYL=TRUE, all content includes E-E-A-T signals,
cited sources, and professional review notes. No unsupported claims.

**Specificity:** All outreach targets, content titles, and link sources
are specific to this niche and location — not generic templates.

**Actionability:** Every deliverable ends with a clear next-step instruction.
The client or team member should know exactly what to do next.

**Format:** Match the output format to the deliverable type:
- Gantt → HTML widget
- Scripts → code blocks with copy formatting
- Calendars → markdown tables
- Checklists → checkbox markdown
- Briefs → structured markdown with H2 headers
- HTML documents → file output via create_file + present_files

---

## Placeholder Reference

| Variable | Source | Used in |
|---|---|---|
| `BUSINESS_NAME` | Client brief | All deliverables |
| `NICHE` | Client brief | All deliverables |
| `LOCATION` | Client brief | All deliverables |
| `WEBSITE` | Client brief | GBP, templates, scripts |
| `PHONE` | Client brief | GBP, scripts, schema |
| `EMAIL` | Client brief | Scripts, templates |
| `BITLY_SLUG` | Generated or provided | Review scripts |
| `TRANSACTION` | Niche calibration | Scripts, posts, emails |
| `CUSTOMER` | Niche calibration | Scripts, posts, emails |
| `COMPLETION_MOMENT` | Niche calibration | CRM automation |
| `CRM_TRIGGER` | Niche calibration | CRM automation |
| `REVIEW_TIMING` | Niche calibration | CRM automation |
| `COMPETITION` | Competitor analysis | Velocity targets |
| `TACTIC_ORDER` | Niche calibration | Track C |
| `YMYL` | Niche calibration | Content + schema |
| `MONTHLY_RD_TARGET` | Competitor gap calc | Track C velocity |
| `PRIMARY_SERVICES` | Client brief | GBP, content, schema |
| `GBP_PRIMARY_CAT` | Competitor audit | GBP setup |
| `COMPETITORS` | Client brief | Competitor analysis |
| `CURRENT_DR` | Client brief | Velocity targets |
| `BUDGET_LEVEL` | Client brief | Gantt scaling |

---

## Sub-Skill Activation Reference

| When to activate | Sub-skill name |
|---|---|
| Building keyword map / content architecture | `keyword-clustering` |
| Writing any article (new or upgrade) | `semantic-content-writer` |
| Building site sitemap or navigation | `sitemap` |
| Building a rank-and-rent landing page | `rank-rent-landing-page` |
| Building the full review generation system | `review-generation-workflow` |
| Engaging on LinkedIn for authority building | `linkedin-comment-generator` |
| Barguts Tours booking documents only | `barguts-confirmation` |
