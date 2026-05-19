---
name: rank-rent-landing-page
description: Build high-converting lead gen landing pages for rank-and-rent and local SEO sites. Use this skill whenever the user asks to build, write, or create a landing page for a rank-and-rent property, lead gen site, local service page, or any page designed to generate phone calls or form fills from local search traffic. Trigger on phrases like "build a landing page", "rank and rent page", "lead gen page", "local service landing page", "create a page for [niche] in [location]", "I need a landing page", "write a landing page", "R&R page", or any request to produce a conversion-focused page for a local service niche. Always use this skill even if the user just says "make me a page for [niche]" or "I need something to rank for [keyword]".
---

# Rank-and-Rent Lead Gen Landing Page Builder

Builds complete, CRO-optimized HTML landing pages for rank-and-rent lead gen properties. Every page is built to rank and convert — phone calls and form fills are the only metrics that matter.

Before writing any HTML, read the CRO checklist:
→ `references/cro-checklist.md`

For the base HTML template:
→ `references/html-template.html`

---

## Step 1: Collect Page Details

Ask the user for the following if not already provided. Ask everything in one message — never drip questions one at a time.

```
To build your landing page, I need a few quick details:

**The basics:**
1. Service niche (e.g. pest control, roof repair, car hire, plumber)
2. Primary city/location (e.g. Nairobi, Kent WA, Fort Worth TX)
3. State/county/country (for full location context)
4. Primary phone number to display (use a placeholder like [PHONE] if not set yet)
5. Business name or placeholder (e.g. "Nairobi Pest Control Pros" — can be generic)

**Service details:**
6. Main service offered (be specific: e.g. "residential and commercial pest control")
7. Up to 3 additional services you want listed (optional)
8. Service area — which cities/areas does this page cover? (besides the primary city)

**Conversion preference:**
9. Primary CTA: Phone calls only, form fills only, or both?
10. Any urgency angle? (e.g. "Same-day service", "24/7 availability", "Free quotes")

**Trust signals (use placeholders if unknown):**
11. Years in business or "X+ years experience" (use 10+ as default if unknown)
12. Number of jobs/customers served (e.g. "500+ jobs" — use 200+ as default)
13. Any certifications or license info? (e.g. "Licensed & Insured", "EPA Certified")

**Design preference:**
14. Color scheme? (e.g. "blue and white", "green", "professional dark") — defaults to blue
```

Once all details are collected (or enough to proceed), move to Step 2.

---

## Step 2: Plan the Page Architecture

Before writing HTML, silently map out the page structure using the section order below. Confirm any ambiguous decisions with the user if needed.

### Required Sections (in order)

| # | Section | CRO Purpose |
|---|---------|-------------|
| 1 | Sticky Header | Click-to-call always visible |
| 2 | Hero | Above-fold conversion — H1 + CTA + trust badges |
| 3 | Services | What you offer — establishes relevance |
| 4 | Why Choose Us | Overcome hesitation — differentiators |
| 5 | Social Proof | Reviews / star ratings — reduce risk |
| 6 | Lead Form | Capture leads who won't call |
| 7 | Service Area | Local signal + covers nearby city variants |
| 8 | FAQ | Handle remaining objections + SEO |
| 9 | Footer CTA | Final push before exit |

Skip the lead form section only if the user selected "phone calls only."

---

## Step 3: Write the Page

Use the template in `references/html-template.html` as your base. Apply all rules from `references/cro-checklist.md`.

### Critical CRO Rules — Non-Negotiable

**Above the fold (hero section):**
- H1 must contain: [Primary Service] + "in" + [City] — e.g. "Pest Control in Nairobi"
- Phone number must appear above the fold as a `<a href="tel:...">` click-to-call link
- At minimum 2 trust badges must appear in the hero (Licensed & Insured, Years in Business, Response Time, etc.)
- One primary CTA button — not two competing CTAs
- Subheadline must include the urgency angle if provided

**CTA rules:**
- Phone CTA text: Use action language — "Call Now", "Get a Free Quote", "Book Today" — not "Contact Us"
- Button color must contrast sharply with background (never blend in)
- CTA button must appear: in the hero, after Social Proof, and in the footer
- On mobile: sticky bottom bar with click-to-call button

**Copy rules:**
- Use city name naturally throughout — minimum 5 times across the page
- Use niche-specific terminology (e.g. "infestation" for pest control, not just "problem")
- Every section subheading must be benefit-led, not feature-led
- No generic filler ("We are a leading company...") — every sentence must earn its place
- Social proof numbers must feel earned — use realistic rounded figures

**Form rules (if applicable):**
- Maximum 3 fields: Name, Phone, Service Needed (dropdown)
- No email field unless user requests it — every extra field kills conversions
- Form headline: "Get a Free [Service] Quote in [City]" or "Request Your Free Estimate"
- Submit button: "Get My Free Quote" not "Submit"
- Add microcopy under button: "No obligation. We'll call you within [X] minutes."

**Trust section rules:**
- Lead with the #1 differentiator — not a generic list
- Include a "response time" signal if applicable (e.g. "We respond within 30 minutes")
- Use icons or emoji sparingly to break up bullets visually

**FAQ rules:**
- Minimum 5 questions — minimum 8 is better
- Use `<details>` / `<summary>` accordion for clean UX
- First FAQ should address the most common objection (usually price or availability)
- Include 2 location-specific FAQs (e.g. "Do you serve [Nearby City]?")
- Include FAQPage schema markup for each FAQ

**Schema markup (required):**
- LocalBusiness schema in `<head>` with: name, telephone, areaServed, priceRange, openingHours
- FAQPage schema for all FAQ items

---

## Step 4: Output the Page

Output the complete HTML file. Apply these finishing rules before delivering:

### Pre-delivery Checklist

- [ ] H1 contains service + city
- [ ] Phone number is `<a href="tel:...">` — not plain text
- [ ] Trust badges appear in hero section above the fold
- [ ] CTA button appears in hero, after reviews, and in footer
- [ ] Mobile sticky bar with click-to-call is present
- [ ] No more than 3 form fields
- [ ] City name appears at least 5 times in body copy
- [ ] FAQPage schema is valid and matches visible FAQ content
- [ ] LocalBusiness schema is in `<head>`
- [ ] Color contrast passes readability (dark text on light, or light text on dark — no grey-on-grey)
- [ ] Page has a compelling `<title>` tag: "[Service] in [City] | Get a Free Quote"
- [ ] Meta description is written and under 160 characters

### Output Format

1. Deliver the full HTML as a downloadable `.html` file
2. After the file, provide a short **Page Summary** in this format:

```
PAGE SUMMARY
============
Niche:           [niche]
Location:        [city, state/country]
Primary CTA:     [phone / form / both]
H1:              [exact H1 text]
Meta Title:      [exact title tag]
Meta Description:[exact meta description]
Trust Badges:    [list]
FAQ Count:       [n]
Schema:          LocalBusiness ✓ | FAQPage ✓
```

---

## Customisation Notes

**For car hire / tours niches:** Replace "Get a Free Quote" with "Get a Free Price" or "Check Availability." Lead form should include: Name, Phone, Travel Date (instead of service dropdown).

**For behavioral health / addiction treatment:** Remove urgency language ("Same-day"). Replace with empathy-led copy. Form should be Name + Phone only — no service dropdown.

**For industrial B2B:** Remove star ratings section if it feels retail. Replace with "Clients We've Served" logos (placeholder divs). CTA should be "Request a Quote" not "Call Now."

**For pest control:** Hero should mention the specific pest if known (e.g. "Bed Bug Treatment in Kent"). Urgency is strong — "Same-day available" works well.

---

## Placeholders to Flag

If any of these are missing, use placeholders and flag them clearly in comments:

| Missing Info | Placeholder Used |
|---|---|
| Phone number | `[PHONE NUMBER]` |
| Business name | `[BUSINESS NAME]` |
| Review count | `4.9★ (47 reviews)` |
| License number | `Licensed & Insured` (no number) |
| Response time | `within the hour` |
| Exact pricing | `Competitive rates — free quotes` |
