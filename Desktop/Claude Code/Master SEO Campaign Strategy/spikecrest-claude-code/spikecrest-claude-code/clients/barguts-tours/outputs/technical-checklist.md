# Barguts Tours — Track A: Technical & On-Page SEO Checklist
# carhirenairobi.co.ke | May 2026 | SpikeCrest SEO

---

## A1 — Pre-Launch Technical Audit Checklist

### Foundational — Action in Month 1

- [ ] **HTTPS + SSL** — Confirm SSL is active, no mixed content warnings (check Chrome padlock + browser console)
- [ ] **Canonical version enforced** — Decide: https://carhirenairobi.co.ke (non-www). Enforce 301 redirect from www → non-www and from http → https. Only one version live.
- [ ] **robots.txt** — Check https://carhirenairobi.co.ke/robots.txt. Confirm no `Disallow: /` blocking key pages. Only admin/staging sections blocked.
- [ ] **XML sitemap** — Generate at /sitemap.xml. Include: homepage, /airport-transfers/, /self-drive/, /corporate-car-hire/, /chauffeur-service/, /safari-road-trip/, /blog/, all blog posts. Submit to GSC.
- [ ] **Key pages not noindexed** — Crawl with Screaming Frog or GSC. Verify `<meta name="robots" content="index, follow">` on all money pages.
- [ ] **Status codes** — Homepage, /airport-transfers/, /self-drive/ all return HTTP 200. Fix any 301 chains (should be max 1 redirect hop).
- [ ] **Self-referencing canonical tags** — Every page has `<link rel="canonical" href="[page-url]">` in `<head>`. Confirm on homepage, service pages, blog posts.
- [ ] **URL structure** — All URLs: lowercase, hyphens (not underscores), no query strings on indexable pages. Example: /self-drive-nairobi/ not /Self_Drive?id=12

### Site Architecture — Action in Month 1

- [ ] **Hierarchy** — Confirm: Home → Service category → Individual service (max 3 clicks to any money page)
  - Home → /airport-transfers/
  - Home → /self-drive/
  - Home → /corporate-car-hire/
  - Home → /blog/ → /blog/[post-slug]/
- [ ] **Internal linking** — Verify contextual internal links exist from blog posts → money pages with keyword-rich anchors (e.g. "car hire Nairobi" not "click here")
- [ ] **No orphan pages** — Every page reachable via navigation or internal link. Crawl with Screaming Frog to verify.
- [ ] **Breadcrumb navigation** — Add breadcrumb trail to all service pages and blog posts. Example: Home > Airport Transfers > JKIA Airport Transfer
- [ ] **Click depth** — All target pages reachable within 3 clicks from homepage. Use Screaming Frog crawl depth report.

### Performance — Action in Months 1–2

- [ ] **LCP < 2.5 seconds** — Test via PageSpeed Insights (https://pagespeed.web.dev/). Target: LCP < 2.5s on mobile. If Blocksy theme: enable caching plugin (LiteSpeed Cache or WP Rocket).
- [ ] **Mobile responsiveness** — Test on Google's Mobile-Friendly Test. Check on iPhone SE, Samsung Galaxy S, and iPad breakpoints.
- [ ] **Images** — All images: compressed to <100KB (use TinyPNG or Imagify), WebP format preferred, lazy-loading enabled (`loading="lazy"`). Filename convention: `car-hire-nairobi.webp`, `jkia-airport-transfer.webp`.
- [ ] **CSS/JS minification** — Minify CSS and JS via plugin (Autoptimize or WP Rocket). Defer non-critical JS.
- [ ] **Core Web Vitals** — Measure CLS, FID/INP, LCP. Fix: layout shifts from images (add width/height attributes), slow server response (upgrade hosting if needed).

### Schema Markup — Action in Month 1 (NON-NEGOTIABLE)

- [ ] **LocalBusiness schema** — Add to homepage `<head>`. See JSON-LD below.
- [ ] **BreadcrumbList schema** — Add to all inner pages.
- [ ] **FAQPage schema** — Add to all content/blog pages using H2 Q&A pairs.
- [ ] **Service schema** — One block per primary service page.

### Tracking Setup — Action in Month 1

- [ ] **GA4** — Install via Google Tag Manager or direct code. Verify data flowing in GA4 dashboard.
- [ ] **GSC** — Verify both https://carhirenairobi.co.ke and https://www.carhirenairobi.co.ke. Submit sitemap to both properties.
- [ ] **Conversion tracking** — Set up GA4 events for: Contact form submissions, WhatsApp link clicks (`+254707116220`), Phone number clicks, Email clicks.
- [ ] **GBP connected** — Link Google Business Profile to GA4 via Google Ads or direct GBP settings.

---

## A2 — Competitor Analysis Framework

### Competitors to Audit (Month 1)

| Competitor | Target Analysis |
|---|---|
| Budget Car Rental Kenya | Ahrefs DR, top pages by traffic, top linked pages, GBP categories |
| Sixt Kenya | Same |
| Avis Kenya | Same |
| Local Map Pack #4 | Identify via Maps search "car hire Nairobi" |
| Local Map Pack #5 | Identify via Maps search "airport transfers Nairobi JKIA" |

### Competitor Gap Table Template

| Metric | Budget | Sixt | Avis | Local #4 | Local #5 | Barguts Target |
|---|---|---|---|---|---|---|
| Domain Rating | — | — | — | — | — | 25–35 (Month 12) |
| Referring Domains | — | — | — | — | — | 150–200 (Month 12) |
| Monthly Organic Traffic | — | — | — | — | — | 4,000–6,000 |
| Keywords in Top 10 | — | — | — | — | — | 70–100 |
| GBP Reviews | — | — | — | — | — | 100+ |

**Monthly RD Target Calculation:**
> (Average competitor RDs − current Barguts RDs) ÷ 12 = monthly RD velocity needed
> Estimated: (50 avg competitor RDs − 5) ÷ 12 ≈ 4 RDs/month minimum
> SpikeCrest target: 10–20 RDs/month (outpace competitors)

### Content Gap Analysis — Priority Topics

Topics competitors rank for that Barguts Tours should target:

| Topic | Competitor Ranking | Priority | Content Type |
|---|---|---|---|
| car hire Nairobi | All | P1 | Homepage + pillar page |
| airport transfers JKIA | Budget, Sixt | P1 | Service page |
| self drive Kenya | All | P1 | Service page + pillar |
| car rental Nairobi prices | Budget | P1 | Local content asset |
| chauffeur service Nairobi | Sixt, Avis | P2 | Service page |
| safari car hire Kenya | All | P2 | Service page + blog |
| Kenya road trip guide | Travel sites | P2 | Bridge page |
| car hire Westlands Nairobi | Local operators | P3 | Location page |
| car hire Karen Nairobi | Local operators | P3 | Location page |

---

## A3 — Schema Markup Templates

### 1. LocalBusiness Schema — Homepage

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Barguts Tours",
  "description": "Nairobi's trusted local car hire and airport transfer service. Self-drive, chauffeur, corporate hire, and safari road trips across Kenya.",
  "url": "https://carhirenairobi.co.ke",
  "telephone": "+254707116220",
  "email": "info@carhirenairobi.co.ke",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Buruburu Business Shopping Complex, Suite UF21",
    "addressLocality": "Nairobi",
    "addressCountry": "KE"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": "-1.2921",
    "longitude": "36.8219"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],
      "opens": "07:00",
      "closes": "19:00"
    }
  ],
  "sameAs": [
    "https://www.google.com/maps/place/Barguts+Tours",
    "https://www.facebook.com/BargutsTours"
  ],
  "priceRange": "$$",
  "image": "https://carhirenairobi.co.ke/images/barguts-tours-nairobi-car-hire.jpg",
  "areaServed": ["Nairobi", "Westlands", "Karen", "Kilimani", "JKIA", "Kenya"]
}
```

### 2. BreadcrumbList Schema — Service Pages

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://carhirenairobi.co.ke/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Airport Transfers Nairobi",
      "item": "https://carhirenairobi.co.ke/airport-transfers/"
    }
  ]
}
```

### 3. FAQPage Schema — Blog / Content Pages

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How much does car hire cost in Nairobi?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Car hire in Nairobi starts from KES 3,500–5,000 per day for a basic sedan. 4WD vehicles suitable for safari range from KES 8,000–15,000 per day. Barguts Tours offers competitive rates with no hidden fees."
      }
    },
    {
      "@type": "Question",
      "name": "Do I need a driver's licence to hire a car in Kenya?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. You need a valid driver's licence. If you hold a foreign licence, it must be accompanied by an International Driving Permit (IDP). Kenyan residents need a local Kenyan driver's licence."
      }
    },
    {
      "@type": "Question",
      "name": "Can I get an airport transfer from JKIA to Nairobi CBD?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. Barguts Tours offers airport transfers from JKIA (Jomo Kenyatta International Airport) to all areas of Nairobi including the CBD, Westlands, Karen, and Kilimani. Book via WhatsApp: +254707116220."
      }
    }
  ]
}
```

### 4. Service Schema — /self-drive/ Page

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Self-Drive Car Hire",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Barguts Tours",
    "url": "https://carhirenairobi.co.ke"
  },
  "areaServed": {
    "@type": "City",
    "name": "Nairobi"
  },
  "description": "Self-drive car hire in Nairobi with a fleet of saloons, SUVs, and 4WD vehicles. Ideal for business travel, road trips, and safari routes across Kenya.",
  "url": "https://carhirenairobi.co.ke/self-drive/"
}
```

### 5. Service Schema — /airport-transfers/ Page

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Airport Transfer",
  "provider": {
    "@type": "LocalBusiness",
    "name": "Barguts Tours",
    "url": "https://carhirenairobi.co.ke"
  },
  "areaServed": "Nairobi, Kenya",
  "description": "Professional airport transfer service from JKIA to all Nairobi locations. Available 24/7. Book via WhatsApp.",
  "url": "https://carhirenairobi.co.ke/airport-transfers/"
}
```

---

## A4 — Quarterly Technical Audit Schedule

| Quarter | Month | Audit Focus |
|---|---|---|
| Q1 | Month 3 | Full crawl: errors, CWV scores, indexation, redirect chains, schema validation |
| Q2 | Month 6 | Thin pages, content cannibalization, internal link audit, page speed retest |
| Q3 | Month 9 | Competitor gap refresh, new keyword opportunities, Core Web Vitals retest |
| Q4 | Month 12 | Annual audit: full technical, link, content, and GBP audit. Year 2 strategy. |

---

## Priority Fix Order (Month 1 Must-Do)

1. Schema (LocalBusiness on homepage) — DAY 1
2. GSC + GA4 setup and conversion tracking — DAY 1
3. Canonical version enforcement — WEEK 1
4. Sitemap creation + GSC submission — WEEK 1
5. robots.txt audit — WEEK 1
6. Image optimization (WebP, compression, lazy-load) — WEEK 2
7. Core Web Vitals baseline measurement — WEEK 2
8. Internal linking audit (no orphan pages) — WEEK 2
9. Breadcrumb navigation — WEEK 3
10. LCP fix (caching plugin, image optimization) — WEEK 3–4

*Next step: Run Screaming Frog crawl on carhirenairobi.co.ke and export crawl report.*
