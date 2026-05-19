---
name: free-leads-call-script
description: Generate a personalized free leads cold call script for rank-and-rent or lead gen outreach. Use this skill whenever the user wants to call a local business to offer free trial leads, pitch their lead gen service, reach out to a prospect for their rank-and-rent site, or generate a cold call script for any niche or location. Trigger on phrases like "call script", "cold call", "pitch a business", "free leads script", "rank and rent outreach", "lead gen pitch", "call this business", or any mention of pitching leads to a local business owner. Always use this skill even if the user just says "generate a script" or "help me call someone".
---

# Free Leads Call Script Generator

A reusable cold call script for lead gen / rank-and-rent outreach. Generates a personalized, niche-specific script based on caller and target business details.

---

## Step 1: Collect Caller Details

Ask the user for the following if not already provided. Ask all in one message — do not ask one at a time.

```
To personalise your call script, I need a few quick details:

**About you (the caller):**
1. Your first name (the name you'll give on the call)
2. Your lead gen site or niche (e.g. "landscaping leads site", "pest control rank-and-rent")
3. How long you're offering the free trial (e.g. 1 week, 2 weeks)

**About the business you're calling:**
4. Business owner's name (or leave blank if unknown)
5. Business name (e.g. "John's Landscapes")
6. Service niche (e.g. landscaping, pest control, plumbing)
7. Location/city the leads are in (e.g. Cambridge, Kent, Nairobi)
```

Once all details are collected, proceed to Step 2.

---

## Step 2: Generate the Script

Use the collected details to fill every `[PLACEHOLDER]` below. Replace generics with niche-specific language (e.g. "pest control jobs" not just "customers").

Output the full script in a clean, readable format with clear section labels.

---

## Script Template

```
=====================================================
FREE LEADS CALL SCRIPT
Caller: [CALLER_NAME] | Niche: [NICHE] | Location: [LOCATION]
=====================================================

--- OPENING ---

"Hi, my name is [CALLER_NAME] — is this [BUSINESS_NAME]?"

[Wait for confirmation]

"I just wanted to reach out because I have a number of [NICHE] customers in [LOCATION] 
looking for a reliable [NICHE] company, and I was wondering if you'd be interested 
in taking their calls?"

---

--- OPTION 1: They say YES / "Tell me more" / "How does it work?" ---

"Great! So how it works is — I'll send you a completely free trial of [NICHE] leads 
for [TRIAL_DURATION]. You'll receive customer calls directed straight to your phone 
at no charge to you whatsoever.

After [TRIAL_DURATION], I'll follow up with you to see how it's going.

Does that sound good to you?"

  → OPTION 1.1: Yes / Sounds good
  ---
  "Excellent! I'll get started sending you customers right away, and I'll check in 
  with you in [TRIAL_DURATION] — I'll be calling under the name [CALLER_NAME].

  Best of luck — speak soon!"

  [END CALL]

  → OPTION 1.2: No / Not interested
  ---
  "No problem at all — I'll reach out to other [NICHE] businesses in [LOCATION] 
  who are looking to grow.

  Thanks for your time."

  [Hang up — OR if they change their mind, go to Option 1.1]

---

--- OPTION 2: They say "I don't need more customers" ---

"I completely understand — I'll pass these [LOCATION] [NICHE] leads on to another 
company in the area then.

Thanks for your time."

[Hang up — OR if they change their mind, go to Option 1]

---

--- OPTION 3: They hang up immediately ---

[ ] Send a follow-up email if you have their address (see email template below)
[ ] Move to the next business on your list

---

--- FOLLOW-UP EMAIL TEMPLATE (if they hang up) ---

Subject: Free [NICHE] Leads for [LOCATION] — No Catch

Hi [OWNER_NAME or "there"],

I tried reaching you earlier today. I run a lead generation service for [NICHE] 
businesses in [LOCATION] and I have customers actively looking for help right now.

I'm offering a completely free [TRIAL_DURATION] trial — no contracts, no fees. 
You receive the customer calls directly.

If you'd like to give it a shot, just reply to this email or call me back.

Best,
[CALLER_NAME]

=====================================================
END OF SCRIPT
=====================================================
```

---

## Step 3: Delivery Notes

After outputting the script, add a short section titled **Tips for This Call** with 3–5 niche-specific pointers. Examples:

- Best time to call for [NICHE] businesses (e.g. landscapers: early morning before jobs start)
- What objections are common in [NICHE] and how to handle them
- How to find the owner's name before calling (Google Maps, website About page)
- Whether to call mobile or landline for this niche
- A note on follow-up timing

---

## Placeholders Reference

| Placeholder       | Source              |
|-------------------|---------------------|
| CALLER_NAME       | User input (Step 1) |
| BUSINESS_NAME     | User input (Step 1) |
| OWNER_NAME        | User input (Step 1) |
| NICHE             | User input (Step 1) |
| LOCATION          | User input (Step 1) |
| TRIAL_DURATION    | User input (Step 1) |

---

## Output Format

- Output the full script inside a code block for easy copying
- Add the **Tips for This Call** section below the code block in normal markdown
- Keep tone conversational and natural — not salesy
- Adjust niche terminology throughout (e.g. "landscaping jobs" not "customers" where it sounds more natural)
