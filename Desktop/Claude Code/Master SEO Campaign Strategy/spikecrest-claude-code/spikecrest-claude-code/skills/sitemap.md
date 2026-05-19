---
name: sitemap
description: >
  Build production-ready website sitemaps and site navigation menus for any site — as formatted
  Excel (.xlsx) files and/or structured navigation markup. Use this skill whenever the user asks
  to: create a sitemap, plan site structure or architecture, map out pages for a new site, define
  URL slugs, assign nav placements, build a site plan, organise pages into sections, plan a
  rank-and-rent site, decide what pages a website needs, build a navigation menu, define header
  or footer nav structure, or plan dropdown menus. Also trigger when the user shares an existing
  site plan, brief, or list of pages and wants it built, updated, or cleaned up — regardless of
  niche, site type, or client. Works for any site type: local service, rank-and-rent, agency,
  e-commerce, SaaS, B2B, medical, or informational. Outputs either (1) a colour-coded Excel
  sitemap workbook, (2) a structured navigation menu, or (3) both — depending on what the user asks for.
---

# Sitemap & Site Navigation Skill

Two deliverable types — produce one or both depending on the request:

| Deliverable | Format | When to produce |
|---|---|---|
| **Sitemap** | Colour-coded `.xlsx` | "build a sitemap", "site plan", "page map", "site architecture" |
| **Navigation menu** | Markdown tree | "nav menu", "header nav", "dropdown structure", "footer links", "navigation" |

---

## Step 1 — Gather Inputs

Extract from the conversation before writing any code. Infer where possible — do not ask unless a critical input (site name, pages) is completely absent.

| Input | Source |
|---|---|
| Site name & domain | User message, uploaded brief, or prior conversation |
| Site type | rank-and-rent · local service · agency · e-commerce · SaaS · B2B · medical · informational |
| Primary market / location | e.g. Nairobi KE, Kent WA, nationwide |
| Pages already defined | Uploaded site plan, spreadsheet, or prior conversation |
| Brand colour | Used for title row fill — default `FF1B5E20` if not specified |
| EMD flag | Is the domain an exact-match domain? If yes, apply EMD slug rules |
| Deliverable type | Sitemap only · Nav menu only · Both |

---

## Step 2 — Plan the Sections

Every page maps to one standard section. Use only the sections the site genuinely needs — do not include empty sections.

| Section label | Hex colour | Typical contents |
|---|---|---|
| NAVIGATION | `FF2E4FA3` | Home, About, Pricing, Process |
| SERVICES | `FF1565A8` | Core service pages — Root hub + L1 children |
| FLEET / PRODUCTS | `FFC8390A` | Vehicle types, product categories, SKU hubs |
| INDUSTRIES | `FF6A1B9A` | Niche/vertical landing pages |
| TRUST & PROOF | `FF37474F` | Results, case studies, testimonials, accreditations |
| CONTENT & SEO | `FF2E7D32` | Blog index, resource hub, guides, categories |
| LOCATIONS | `FF00695C` | City/area pages — only when site targets multiple geos |
| CONVERSION | `FFC62828` | Contact, booking, quote, discovery call, admissions |

> **CEO rule — applies to all sites:** Do not introduce new pages unless the site type clearly requires them. When in doubt, fold content into an existing page rather than splitting it out.

---

## Step 3 — Assign Page Attributes

### Depth
- `Root` — standalone top-level page, e.g. `/contact/`
- `L1` — child of a Root hub, e.g. `/services/local-seo/`
- `L2` — grandchild, e.g. `/services/google-ads/search/` — use sparingly

### URL slug rules

**EMD sites** (domain already contains the primary keyword):
- ✅ `carhirenairobi.co.ke/self-drive/`
- ❌ `carhirenairobi.co.ke/self-drive-car-hire-nairobi/` — never repeat the domain keyword in the slug

**Non-EMD sites** (branded or generic domain):
- ✅ `guardianpest.com/services/rodent-control/`
- ✅ `youragency.com/services/local-seo/`
- Include the primary keyword in the slug where it reads naturally

**Universal rules:**
- Always lowercase, hyphenated
- Trailing slash on all slugs: `/services/` not `/services`
- No keyword stuffing — one clear concept per URL

### Nav placement

| Value | When to use |
|---|---|
| `Primary nav` | Visible in main header on all pages |
| `Dropdown` | Child page accessible via a header dropdown |
| `Footer` | Footer-only — supporting or low-traffic pages |
| `Hidden` | No nav link — reached via internal links or CTAs only |

### Priority

| Value | Criteria |
|---|---|
| `High` | Primary conversion target or top organic ranking page |
| `Mid` | Important supporting page; secondary traffic value |
| `Low` | Trust/authority builder; minimal direct traffic expected |

---

## Step 4 — Build the Sitemap (Excel)

Use **openpyxl**. Always build from scratch — never patch with `insert_rows()` (causes silent empty rows on partial failures).

Read `scripts/build_template.py` for the full helper function set: `hf()`, `write()`, `pri()`, `section()`, `page_row()`. Copy it as your base script and replace `SITE_NAME`, `DOMAIN`, `BRAND_COLOUR`, and the DATA SECTION with the client's details.

### Fixed column widths — use on every site

| Col | Header | Width |
|---|---|---|
| A | Section | 22 |
| B | Page | 32 |
| C | Depth | 8 |
| D | URL | 40 |
| E | Nav placement | 26 |
| F | Priority | 11 |
| G | Purpose / Notes | 52 |

### Row heights
- Title row (row 1): `36`
- Header row (row 2): `24`
- Section rows: `19.5`
- Data rows: `54`

### Visual rules
- **Title row:** white text `FFFFFFFF`, brand colour fill, font size 14, merged A1:G1
- **Header row:** white text `FFFFFFFF`, fill `FF3A3A3A`, bold, size 10
- **Section rows:** white text, section colour fill, bold size 9, merged A:G
- **Root page rows (B col):** bold, colour `FF1A1A1A`, fill `FFFFFFFF`
- **L1 page rows (B col):** not bold, colour `FF1A1A1A`, 4-space prefix `"    Page Name"`, fill `FFF7F7F7`
- **URL col (D):** colour `FF185FA5`, size 9
- **Depth / Nav cols:** colour `FF555555`

### Priority cell colours
| Level | Font colour | Fill colour |
|---|---|---|
| High | `FF2E6B14` | `FFD6EFC7` |
| Mid | `FF1A4F80` | `FFD3E8F8` |
| Low | `FF7B3F00` | `FFFDE8C8` |

### Purpose / Notes field format
```
One-line page summary — primary SEO angle or conversion function

» Internal linking instruction or cross-link target
```

### Save and verify
```bash
python /mnt/skills/public/xlsx/scripts/recalc.py /home/claude/[filename].xlsx
cp /home/claude/[filename].xlsx /mnt/user-data/outputs/[filename].xlsx
```

---

## Step 5 — Build the Navigation Menu (if requested)

When the user asks for a nav menu, header structure, or dropdown plan — produce this in addition to or instead of the sitemap.

Draw nav placement assignments directly from the sitemap if one was built in the same session. Otherwise, derive from the page list using the placement rules in Step 3.

### Output format — markdown tree

```
PRIMARY NAV
├── Home                          /
├── Services ▾
│   ├── Service One               /services/service-one/
│   ├── Service Two               /services/service-two/
│   └── Service Three             /services/service-three/
├── Fleet ▾
│   ├── Type A                    /fleet/type-a/
│   └── Type B                    /fleet/type-b/
├── Results                       /results/
├── Blog                          /blog/
└── [Contact / Book]              /contact/          ← CTA button

FOOTER NAV
├── About                         /about/
├── Testimonials                  /testimonials/
├── Privacy Policy                /privacy/
└── Terms & Conditions            /terms/
```

### Navigation rules — apply to every site

- Primary nav: **max 6–7 top-level items** — anything beyond 7 collapses usability
- Dropdown: only use when a parent has **3 or more child pages** — fewer children should be standalone Root pages
- Conversion CTA (Contact / Book / Quote / Call): always the **last** primary nav item — mark as button in notes
- Footer: utility and trust pages that don't earn a header slot (About, Privacy, Terms)
- Hidden pages: **omit entirely** from nav output
- Mobile: note any items that should collapse to hamburger at mobile breakpoint (typically all dropdowns)

---

## Step 6 — Site Type Blueprints

Read `references/site-types.md` for page-level scaffolds per site type. Use as a starting point — trim or extend based on the actual brief.

Covered:
- Rank-and-rent local service (car hire, pest control, cleaning, locksmith)
- SEO / digital marketing agency
- Behavioural health / medical
- E-commerce product catalogue
- B2B / industrial

---

## Quality Checklist

Before delivering any output:

- [ ] No duplicate slugs
- [ ] No new pages added without clear justification from the brief
- [ ] All L1 pages have a Root parent in the same section
- [ ] EMD sites: slugs never repeat the domain keyword
- [ ] Every section uses the correct colour from the Step 2 table
- [ ] Conversion pages = High priority; Blog index = Mid
- [ ] Nav tree has ≤ 7 primary nav items
- [ ] Dropdown only used when parent has 3+ children
- [ ] Conversion CTA is last in primary nav
- [ ] recalc.py returns `"status": "success"` (sitemap only)
- [ ] Sitemap file saved to `/mnt/user-data/outputs/` and presented with `present_files`
