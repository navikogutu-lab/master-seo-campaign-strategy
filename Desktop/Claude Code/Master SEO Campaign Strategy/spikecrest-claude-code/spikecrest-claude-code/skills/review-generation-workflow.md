---
name: review-generation-workflow
description: >
  Generate a complete, niche-specific Google review generation workflow for any
  local business. Produces all staff scripts (verbal, WhatsApp, SMS, email, final
  reminder, positive/negative review responses), a full CRM automation sequence
  with branching logic and tag structure, email footer CTA, invoice snippet,
  /review-us page copy, and an interactive HTML team reference document — all
  fully customised to the business name, niche, location, and transaction type.

  USE THIS SKILL whenever the user asks to: build a review system, generate review
  scripts, set up GBP review generation, create review automation, write review
  request templates, produce a review workflow for a client, or help a business
  get more Google reviews consistently. Trigger on phrases like "review generation",
  "review workflow", "review scripts", "get more Google reviews", "review system",
  "CRM review automation", "review request", "review sequence", "star rating
  strategy", or any request to help a local business collect authentic Google reviews.
  Also trigger when `spikecrest-full-seo-campaign` activates Track D Step D6.
---

# Review Generation Workflow Skill

Generates a complete, production-ready Google review generation system for any
local business or niche. All scripts, CRM automation, templates, and an HTML
team deliverable — customised to the specific client.

---

## Step 0 — Collect Inputs

Check if client variables are in context from the master skill or prior
conversation. If any are missing, ask for all at once — never one at a time:

```
To build your review generation workflow:

1. Business name
2. Niche / service type (car hire, pest control, dental, rehab, landscaping…)
3. Location / city
4. Phone number
5. Website URL
6. Client-facing email address
7. Review link or Bitly slug (or I will suggest one)
8. Transaction type — what do you call a completed job?
   e.g. trip / appointment / job / booking / session / treatment / project
9. What do you call your customers?
   customer / client / patient / guest / resident / member
10. CRM platform (optional — for automation implementation notes)
```

---

## Step 1 — Niche Language Calibration

Before writing any script, resolve these variables and store them:

| Variable | Examples |
|---|---|
| `TRANSACTION` | trip / appointment / job / treatment / project / booking |
| `CUSTOMER` | customer / client / patient / guest / resident |
| `COMPLETION_MOMENT` | end of trip / checkout / sign-off / discharge / handover |
| `REVIEW_TIMING` | 2–4 hrs (trades/hire) / next morning (dental) / same day (pest) / on discharge (rehab) |
| `CRM_TRIGGER` | Trip Returned / Job Complete / Appointment Finished / Patient Discharged |
| `SERVICE_EXAMPLES` | 3 most common services the business provides |

Use these throughout ALL scripts — never use "our service" when a niche-specific
term is available.

**YMYL adjustment:** If niche is rehab, mental health, addiction treatment, or
medical — set YMYL=TRUE. Remove emoji from all scripts. Use formal but warm tone.
Review timing = on discharge, sensitively framed.

---

## Step 2 — Generate All 6 Scripts

Output each in a clearly labelled code block with copy formatting.
Replace ALL placeholders before outputting — zero `[PLACEHOLDER]` in final output.

### Script 1 — Verbal Ask

Context: Deliver after COMPLETION_MOMENT. Face-to-face or phone.
Sound natural — not scripted. Ask once only. Never pressure.

```
"[CUSTOMER_NAME], really glad we could help with your [TRANSACTION] today.
Would you mind leaving us a quick Google review? It genuinely helps our
business and takes less than two minutes. I can send you the link now
if that's easier."

→ If yes: send [BITLY_LINK] via WhatsApp/SMS immediately.
          Never say "I'll send it later" — send it while you're with them.
→ If hesitant: "No worries at all — only if it's convenient."
               Do not push further.
```

### Script 2 — WhatsApp Day 0

Context: Sent by CRM [REVIEW_TIMING] after [CRM_TRIGGER]. Warm tone.

```
Hi [NAME],

Hope you [enjoyed / are happy with] your [TRANSACTION] with us today!

We'd really appreciate it if you could take 2 minutes to share your
experience on Google — it means a lot to a small business like ours.

Here's your direct link:
👉 [BITLY_LINK]

Thank you so much — it genuinely makes a difference.

– The [BUSINESS_NAME] Team
```

Niche opening line variations:
- Car hire: "Hope the journey went smoothly!"
- Dental: "Hope you're feeling comfortable after your appointment."
- Pest control: "Hope your [TRANSACTION] went well and your home is sorted!"
- Rehab/medical: Remove emoji. Use: "We hope your [TRANSACTION] was helpful.
  Your feedback is important to us if you feel ready to share it."

### Script 3 — SMS Fallback

Context: For customers without WhatsApp. Same timing as Script 2.
Must be under 160 characters — count before delivering.

```
Hi [NAME], thanks for choosing [BUSINESS_NAME] today! Mind leaving
us a quick Google review? 👉 [BITLY_LINK] – means a lot. Thank you!
```

### Script 4 — Email Day 3

Context: Sent 3 days after WhatsApp if no review received. Switch channel
— do not send WhatsApp again at this point.

Subject: `Quick favour — 2 minutes of your time?`

```
Hi [NAME],

Following up from your recent [TRANSACTION] with [BUSINESS_NAME] —
I hope everything went well.

We're a small team and every Google review genuinely helps more
[CUSTOMER]s in [LOCATION] find us. If you had a good experience,
we'd be grateful if you could share it:

👉 Leave a review: [BITLY_LINK]

It takes less than 2 minutes — write as much or as little as you like.

If anything about your [TRANSACTION] could have been better, please
reply to this email directly — we'd love to hear it.

Warm regards,
[STAFF_NAME]
[BUSINESS_NAME]
[PHONE] | [WEBSITE]
```

Note: The final paragraph is deliberate — it intercepts unhappy customers
before they post publicly and routes them to a private conversation.

### Script 5 — Final WhatsApp Day 7

Context: 7 days after email, if still no review. This is the final message.
Never send a 4th message. Hard limit.

```
Hi [NAME], last message from us — promise!

We noticed you haven't had a chance to leave a review yet. Totally fine
if it's not for you — but if you did enjoy your [TRANSACTION], here's
the link one last time:

👉 [BITLY_LINK]

Either way, we really appreciated having you as a [CUSTOMER] and hope
to see you again.

– [BUSINESS_NAME] Team
```

After sending: close sequence regardless of outcome. No 4th message under
any circumstances.

### Script 6 — Positive Review Response

Context: Reply in GBP within 24 hours of any review coming in.
Vary every response — never copy-paste identical replies.

```
Thank you so much, [NAME]! We're really glad the [TRANSACTION / specific
service mentioned] went smoothly and that you had a great experience with
[BUSINESS_NAME]. Reviews like yours genuinely help more [CUSTOMER]s in
[LOCATION] find reliable [NICHE SERVICE]. We hope to see you again — 
[niche closing]!
```

Niche closing lines:
- Car hire: "safe travels!"
- Dental: "take care of that smile!"
- Pest control: "enjoy a pest-free home!"
- Landscaping: "enjoy the garden!"
- Rehab: "wishing you continued strength."

---

## Step 3 — CRM Automation Sequence

Output as a specification document the client can implement in their CRM.

```
══════════════════════════════════════════════
[BUSINESS_NAME] — REVIEW GENERATION SEQUENCE
Transaction: [TRANSACTION] | Trigger: [CRM_TRIGGER]
══════════════════════════════════════════════

TRIGGER: Status changes to "[CRM_TRIGGER]"
START TAG: review_sequence_active

──────────────────────────────────────────────
STEP 1 — Wait [REVIEW_TIMING] after trigger
ACTION: Send WhatsApp (Script 2)
        If no WhatsApp → send SMS (Script 3)
TAG: review_wa_sent
──────────────────────────────────────────────

STEP 2 — Wait 3 days
CHECK: tag = review_received?

  YES → Add: review_received
        Remove: review_sequence_active
        CLOSE SEQUENCE

  NO  → Continue to Step 3

──────────────────────────────────────────────
STEP 3 — Send email immediately (Script 4)
TAG: review_email_sent
──────────────────────────────────────────────

STEP 4 — Wait 4 days
CHECK: tag = review_received?

  YES → Add: review_received
        Remove: review_sequence_active
        CLOSE SEQUENCE

  NO  → Continue to Step 5

──────────────────────────────────────────────
STEP 5 — Send final WhatsApp (Script 5)
TAG: review_final_sent
──────────────────────────────────────────────

STEP 6 — Wait 7 days
CLOSE SEQUENCE — Day 14
Add: sequence_complete, do_not_request_90d
Remove: review_sequence_active
Log outcome: review_received / no_review

══════════════════════════════════════════════
MAX MESSAGES: 3 — hard limit, never exceed
RE-REQUEST LOCKOUT: 90 days after sequence_complete
══════════════════════════════════════════════

TAG GLOSSARY:
  review_sequence_active  currently in sequence
  review_wa_sent          WhatsApp sent Day 0
  review_email_sent       Email sent Day 3
  review_final_sent       Final WhatsApp sent Day 7
  review_received         Review confirmed in GBP
  sequence_complete       All steps run
  do_not_request_90d      Cooling-off active
  unhappy_customer        Never re-enter sequence
```

---

## Step 4 — Generate Templates

### T1 — Email Footer

```
─────────────────────────────────────────────
⭐ Enjoyed your [TRANSACTION] with [BUSINESS_NAME]?
Leave us a quick Google review: [BITLY_LINK]
─────────────────────────────────────────────
[BUSINESS_NAME] | [WEBSITE] | [PHONE]
```

Add to every client-facing email signature — sales, ops, accounts, support.

### T2 — Invoice / Receipt Block

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Thank you for choosing [BUSINESS_NAME]!

A quick Google review takes 2 minutes and helps other [CUSTOMER]s
in [LOCATION] find reliable [NICHE SERVICE].

👉 [BITLY_LINK]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### T3 — /review-us Page Copy

```
HEADLINE:
Leave Us a Google Review

SUBHEADING:
Your feedback helps other [CUSTOMER]s in [LOCATION] find
reliable [NICHE SERVICE].

BODY:
We're a small, locally owned team and every review genuinely
makes a difference. It helps us grow, helps other [CUSTOMER]s
make informed decisions, and takes less than 2 minutes.

HOW TO LEAVE A REVIEW:
1. Click the button below
2. Sign in to your Google account
3. Choose a star rating
4. Write a few words about your [TRANSACTION]
5. Click Post — done!

[BUTTON → [BITLY_LINK]]

Not sure how? Watch our 60-second walkthrough: [VIDEO_LINK]

If anything could have been better, contact us at [EMAIL] first
— we'd love to make it right.
```

### T4 — Negative Review Response

```
Hi [NAME],

Thank you for sharing your feedback. We're sorry your [TRANSACTION]
didn't meet the standard we aim for — this isn't what we want for
any [CUSTOMER].

We'd genuinely like to understand what happened and make it right.
Please reach out at [EMAIL] or [PHONE] so we can discuss it directly.

We appreciate your relationship with [BUSINESS_NAME] and hope to
earn back your trust.

– [BUSINESS_NAME] Team
```

After responding publicly: check internal records. No customer record exists
→ proceed to Fake Reviews Management SOP.

---

## Step 5 — Setup Checklist

```
ONE-TIME SETUP
[ ] Generate Google review link (GBP → Ask for Reviews → copy)
[ ] Create Bitly short link: [BITLY_LINK]
[ ] Add email footer T1 to all client-facing staff signatures
[ ] Add invoice block T2 to billing / receipt template
[ ] Build /review-us page ([WEBSITE]/review-us) using T3 copy
[ ] Record 60-second screen tutorial video — add to review page
[ ] Configure CRM trigger on [CRM_TRIGGER] status

CRM AUTOMATION
[ ] Build WhatsApp template (Script 2)
[ ] Build 3-day email automation (Script 4)
[ ] Build 7-day final WhatsApp (Script 5)
[ ] Create all 8 CRM tags (see tag glossary)
[ ] Set 90-day lockout after sequence_complete
[ ] Build review tracking spreadsheet:
    Columns: Name | Date | Channel | Outcome | Stars | Response sent

STAFF TRAINING
[ ] Train all [TRANSACTION]-facing staff on verbal Script 1
[ ] Drill: send Bitly link immediately on verbal yes — not later
[ ] Brief on when NOT to ask (unhappy [CUSTOMER] → email only)
[ ] Add unhappy_customer tag to staff CRM guide

ONGOING
[ ] Check GBP reviews daily → respond within 24 hours
[ ] Monthly: count new reviews, track star rating, note themes
[ ] Monitor for fake reviews → Fake Reviews Management SOP
```

---

## Step 6 — Build HTML Deliverable

Generate the complete HTML team reference document using create_file.

**Required sections:**
1. Header: business name + niche + 3 stats (scripts, automation steps, checklist items)
2. Tab 1 — Overview: 8-step system with tags (one-time / daily / ongoing)
3. Tab 2 — Scripts: all 6 scripts with copy buttons and context notes
4. Tab 3 — CRM: visual automation flow with branch logic
5. Tab 4 — Templates: T1–T4 all copyable
6. Tab 5 — Checklist: interactive checkboxes with progress bar

**Design:** Dark header (#0f1117), white content, DM Sans font, DM Mono for
scripts, professional tab navigation, copy-to-clipboard on all script blocks.

**File naming:** `/mnt/user-data/outputs/[business-slug]-review-workflow.html`
**Present with:** `present_files`

---

## Quality Gates

Before delivering — check all of these:

- [ ] Zero `[PLACEHOLDER]` remaining in any script or template
- [ ] All 6 scripts use correct TRANSACTION and CUSTOMER terms for niche
- [ ] CRM sequence explicitly states "3 messages maximum — hard limit"
- [ ] YMYL niche: no emoji in scripts, timing set to on discharge, tone adjusted
- [ ] Script 3 (SMS) is under 160 characters — count confirmed
- [ ] Script 4 email includes the "if anything could be better, reply here" paragraph
- [ ] HTML file built and presented — not just described in conversation
- [ ] Setup checklist contains all 18 items with client-specific details

---

## Review Velocity Targets

| Month | Target | Milestone |
|---|---|---|
| 1–3 | 2–4/month | System launched, early traction |
| 4–6 | 4–8/month | Consistent acquisition active |
| 7–9 | — | 50+ total reviews |
| 10–12 | — | 100+ total reviews |

Consistent velocity beats volume spikes. 6 reviews/month for 12 months
outperforms 40 in January and zero for the rest of the year.
