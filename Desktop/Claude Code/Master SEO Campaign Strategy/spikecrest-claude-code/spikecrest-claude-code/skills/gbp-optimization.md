---
name: gbp-optimization
description: >
  Generate a complete Google Business Profile (GBP) optimization plan, monthly
  posting calendar, and performance review for any local business or niche.
  Covers GBP setup checklist, competitor category audit, full profile optimization,
  3–7 posts/week content calendar (5-type rotation, keyword-mapped, geo-targeted),
  and monthly GBP performance review template — all customised to business name,
  niche, location, and target services.

  USE THIS SKILL whenever the user asks to: optimize a GBP, build a GBP posting
  calendar, set up a Google Business Profile, check GBP categories, generate GBP
  posts, write a GBP description, create a local SEO posting plan, or review GBP
  performance. Trigger on phrases like "GBP optimization", "Google Business Profile",
  "GMB", "GBP posts", "GBP calendar", "local SEO optimization", "GBP description",
  "GBP categories", "Map Pack strategy", "optimize Google listing", or any request
  involving a client's Google Business Profile. Also trigger when
  `spikecrest-full-seo-campaign` activates Track D Steps D1–D5 or D9.
---

# GBP Optimization Skill

Generates a complete GBP optimization plan and posting system for any local business.
Covers initial setup through ongoing posting cadence and monthly performance review.

---

## Step 0 — Collect Inputs

Check context first. If missing, ask all at once:

```
To build your GBP optimization plan:

1. Business name
2. Niche / service type
3. Location (primary city + suburbs / service areas)
4. Phone number
5. Website URL (or specific service/location page URL)
6. Business type: Physical location customers visit / Service area business (SAB)
7. GBP status: Not set up / Set up, needs optimization / Optimised
8. Primary services (3–5 core offerings)
9. Top 3 local competitors (Google Maps business names)
10. Target keywords (or I will generate from niche + location)
```

---

## Step 1 — Competitor GBP Category Audit

For each of the 3 listed competitors:

1. Search competitor business name in Google Maps
2. Record visible primary category from listing
3. Instruct user: Right-click Maps page → View Page Source → Ctrl+F →
   paste primary category → identify additional secondary categories in source
4. Document findings in competitor category table

Output a table:

| Competitor | Primary category | Secondary categories found |
|---|---|---|
| [Competitor 1] | | |
| [Competitor 2] | | |
| [Competitor 3] | | |
| **Recommendation** | **[Best primary for client]** | **[3–5 secondary for client]** |

Category recommendation rules:
- Primary: most revenue-relevant, competitor-validated, genuine match to services
- Secondary: add only categories that accurately reflect real services offered
- Never add categories for services the business does not offer
- If multiple competitors share same primary → strongly recommend it

---

## Step 2 — GBP Setup / Optimization Checklist

Generate a customised checklist for this client:

**Pre-setup:**
- [ ] Search "[BUSINESS_NAME] [LOCATION]" on Google Maps — does listing exist?
- [ ] If YES: claim ownership, never create duplicate
- [ ] If NO: create new profile at business.google.com

**Profile fields (complete all):**
- [ ] Business name: legal name only — zero keywords, zero city names
- [ ] Primary category: [RECOMMENDED_PRIMARY_CATEGORY]
- [ ] Secondary categories: [LIST_3-5_SECONDARIES]
- [ ] Address: full physical address (if location-based)
      OR service areas: [LIST_SERVICE_AREAS] (if SAB)
- [ ] Phone: [PHONE] — must match website and all citations exactly
- [ ] Website: [WEBSITE_URL] — use service/location page, not generic homepage
- [ ] Hours: accurate opening hours including holiday hours
- [ ] Business description: see Step 3
- [ ] Services: full list with individual descriptions
- [ ] Products: add if applicable (e.g. vehicle types, treatment packages)
- [ ] Appointment/booking link: add if bookings can be taken online
- [ ] Q&A: seed with 5 common customer questions (see Step 4)
- [ ] Photos: logo, cover, team, fleet/products, location (real photos only)

**Post-verification immediate actions:**
- [ ] Add all secondary categories
- [ ] Add full services list
- [ ] Start review generation (activate `review-generation-workflow` skill)
- [ ] Publish first GBP post within 24 hours of verification
- [ ] Confirm NAP matches website and all citation directories

---

## Step 3 — GBP Business Description

Write the optimised business description for this client.

Rules:
- 750 characters maximum
- Include: what / who / where / USP
- Natural keyword integration (not stuffed)
- No links, phone numbers, or promotional claims ("best", "#1")
- No ALL CAPS
- Location + services mentioned naturally

Template structure:
```
[BUSINESS_NAME] provides [PRIMARY_SERVICE] in [LOCATION], serving
[SERVICE_AREAS]. [2–3 sentences on core services and what makes them
reliable/trustworthy]. [Optional: years in business, team size, certifications].
Contact us at [WEBSITE] to [CTA: book/enquire/get a quote].
```

Output the complete description, character count included.

---

## Step 4 — Q&A Seeding (5 entries)

Generate 5 FAQs to proactively add to the GBP Q&A section.
Base on the most common customer questions for this niche and location.

Format each as:
```
Q: [Common customer question — what they would type into Google Maps]
A: [Clear, helpful answer — include a natural mention of business name and location]
```

Niche Q&A patterns:
- Car hire: "Do you offer self-drive rentals?", "What documents do I need to hire a car?"
- Pest control: "How long does a treatment take?", "Is the treatment safe for children and pets?"
- Dental: "Do you accept walk-in patients?", "Do you offer payment plans?"
- Landscaping: "Do you offer free quotes?", "What areas do you cover?"
- Rehab: "Is treatment covered by insurance?", "Do you offer outpatient programmes?"

---

## Step 5 — Monthly GBP Posting Calendar

Generate a full 30-day posting calendar using the 5-type rotation system.

**Frequency:** Minimum 3 posts/week. Target: 5–7/week.

**5-type rotation:**
| Type | Purpose | Frequency |
|---|---|---|
| Offer / promotion | Drive direct bookings | 1×/week |
| Educational tip | Build topical relevance | 1×/week |
| Service update / news | Entity authority signals | 1×/week |
| Social proof / testimonial | Trust + conversion | 1×/week |
| Local relevance | Geo-targeting signals | 1×/week |

**Per-post requirements:**
- Primary keyword: map to one keyword from the target list
- Geo-modifier: include city name, suburb, or local landmark naturally
- Image: specify filename (keyword-rich: `[keyword]-[location].jpg`)
- Body: hook (first 1–2 lines) → value → CTA (100–300 words)
- CTA button: Call Now / Book Today / Learn More / Get Quote
- URL: rotate between homepage, service pages, landing pages (use UTMs)

**Output format — produce all 20 posts (5/week × 4 weeks):**

For each post:
```
POST [N] — [TYPE] — Week [W], Day [D]
Keyword: [primary keyword]
Image: [filename].jpg
─────────────────────────────────────────
[Post body — 100–300 words]
─────────────────────────────────────────
CTA: [button text] → [URL with UTM]
```

**Content themes by niche (use to inform post topics):**

Car hire:
- Offers: weekend rate, airport transfer special, monthly hire deal
- Educational: driving tips, what documents needed, route guides
- Local: Nairobi traffic tips, route to Masai Mara, JKIA parking
- Social proof: customer testimonials, fleet photos, booking confirmation

Pest control:
- Offers: seasonal treatment package, free inspection offer
- Educational: signs of infestation, prevention tips by pest type
- Local: seasonal pest trends in [LOCATION], local infestation alerts
- Social proof: before/after, customer reviews, treatment completion photos

Dental:
- Offers: new patient special, whitening promotion, free consultation
- Educational: brushing tips, flossing guide, what to expect at your appointment
- Local: dental health statistics in [LOCATION], school programmes
- Social proof: smile transformation photos, patient testimonials

Landscaping:
- Offers: spring clean-up special, free quote offer, seasonal planting
- Educational: lawn care by season, plant guides, pest/weed prevention
- Local: [LOCATION] weather gardening tips, local plant varieties
- Social proof: before/after transformations, project completion photos

---

## Step 6 — Monthly GBP Performance Review Template

Generate a monthly review template the client completes in GBP Insights:

```
[BUSINESS_NAME] — GBP PERFORMANCE REVIEW
Month: __________ | Completed by: __________

SEARCH VISIBILITY
Total searches this month: _________
  Direct (branded): _________ | Discovery (non-branded): _________
  Discovery % of total: _________% (target: growing month-over-month)

CUSTOMER ACTIONS
Calls from GBP: _________
Website clicks: _________
Direction requests: _________
Messages received: _________
Bookings (if enabled): _________

REVIEWS
New reviews this month: _________ (target: 4–8)
Current average star rating: _________
Total reviews to date: _________
Reviews responded to within 24hrs: _________% (target: 100%)

POSTS
Posts published this month: _________ (target: 12–20)
Top performing post topic: _________________________
Post type with highest engagement: _________________

PHOTOS
New photos added: _________
Photo views this month: _________
Competitor photo view comparison (if available): _________

DECISIONS FOR NEXT MONTH
[ ] Double down on post type: _____________________
[ ] Update/add services: _________________________
[ ] Category adjustment needed: Y / N
[ ] Review generation issue to fix: _______________
[ ] Photos to add: ______________________________
```

---

## Quality Standards

- [ ] All placeholders replaced with client-specific values
- [ ] Category recommendation based on competitor audit — not assumed
- [ ] Business description under 750 characters — count confirmed
- [ ] Post calendar has 20 posts with correct keyword/geo mapping
- [ ] Q&A entries sound like real customer questions — not marketing copy
- [ ] NAP matches website and citations in all outputs

---

## Niche Adaptation Quick Reference

| Niche | Primary GBP category | Top secondary categories |
|---|---|---|
| Car hire | Car Rental Agency | Airport Shuttle Service, Tour Agency, Chauffeur Service |
| Pest control | Pest Control Service | Exterminator, Home Services, Wildlife Control |
| Dental | Dentist | Cosmetic Dentist, Orthodontist, Dental Clinic |
| Landscaping | Landscaper | Lawn Care Service, Garden Centre, Tree Service |
| Rehab / behavioral health | Rehabilitation Center | Mental Health Clinic, Addiction Treatment, Counseling Agency |
| Home cleaning | House Cleaning Service | Maid Service, Cleaning Company, Commercial Cleaning |
| Plumbing | Plumber | Emergency Plumber, Drain Service, Bathroom Remodeler |
