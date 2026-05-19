---
name: barguts-confirmation
description: >
  Generate a professional PDF booking confirmation receipt for Barguts Tours (carhirenairobi.co.ke).
  Use this skill whenever the user says "send a confirmation", "booking confirmed", "generate a receipt",
  "order confirmation", "confirm the booking", "deposit received", or "client has paid" — even if they
  don't mention Barguts explicitly.
  Also trigger when a deposit has been received and the user needs to issue a confirmation document,
  or when following up after an invoice has been paid.
  Outputs a branded PDF confirmation receipt showing: booking reference, trip details, payment received,
  balance due on arrival, driver/vehicle info (if known), and a clear "BOOKING CONFIRMED" status stamp —
  ready to send directly to the client via WhatsApp or email.
---

# Barguts Tours — Booking Confirmation Receipt Skill

Generates a branded PDF confirmation receipt issued after deposit payment is received.
This is the third document in the Barguts workflow: **Quotation → Invoice → Confirmation Receipt**.

---

## Business Defaults

| Field | Value |
|---|---|
| Company | Barguts Tours |
| Website | www.carhirenairobi.co.ke |
| Email | info@carhirenairobi.co.ke |
| Location | Nairobi, Kenya |
| Primary Color | `#1B5E20` (dark green) |
| Accent Color | `#F9A825` (gold) |
| M-Pesa Number | 0707 116 220 |
| Account Name | Navick Ogutu |
| FX Rate | KSH 130 = $1 USD (ask user if different) |
| Confirmation Prefix | BGT-CONF-YYYY-XXXX |

---

## Step 1 — Extract Fields

Pull from context (prior invoice/quotation in conversation) + any new info the user provides:

| Field | Notes |
|---|---|
| `conf_no` | Auto-generate: `BGT-CONF-YYYY-0001` |
| `conf_date` | Today's date |
| `inv_ref` | Linked invoice number e.g. `INV-2026-0001` |
| `quote_ref` | Linked quote ref e.g. `BGT-20260406-001` |
| `client_name` | Primary client |
| `client_contact` | Phone or email |
| `client_team` | Additional client-side contacts: `"Name\|Phone\|Role"` list |
| `nationality` | Client nationality |
| `travel_date` | Full date e.g. "Friday, April 10, 2026" |
| `departure_time` | e.g. "10:30 AM" |
| `origin` | Default: "Nairobi" |
| `pickup` | Specific pick-up address |
| `destination` | City/area |
| `dropoff` | Specific drop-off detail |
| `adults` | Count |
| `infants` | Description string e.g. "1 (14 months)" |
| `total_pax` | adults + infants |
| `suitcases` | Count |
| `hand_luggage` | Count |
| `stroller` | Boolean |
| `vehicle` | e.g. "14-Seater Van" |
| `driver_name` | Driver's name if assigned (optional) |
| `driver_phone` | Driver's phone if known (optional) |
| `price_usd` | Total trip price |
| `deposit_paid_usd` | Amount paid (default: 20% of price) |
| `deposit_pct` | Default: 20 |
| `fx_rate` | KSH per USD (default: 130) |
| `payment_method` | Default: "M-Pesa" |
| `mpesa_ref` | M-Pesa transaction code if provided (optional) |
| `notes` | Any special instructions or notes for the client |

---

## Step 2 — Run the Script

```bash
python /tmp/barguts-confirmation/scripts/generate_confirmation.py \
  --conf_no "BGT-CONF-2026-0001" \
  --inv_ref "INV-2026-0001" \
  --client_name "Heidi" \
  --client_contact "+32 472 98 77 03" \
  --nationality "Belgian" \
  --client_team "Basil|0746 262 393|Trip Coordinator" \
  --travel_date "Friday, April 10, 2026" \
  --departure_time "10:30 AM" \
  --origin "Nairobi" \
  --pickup "Kango Estate, Kileleshwa" \
  --destination "Nakuru" \
  --dropoff "Nakuru National Park Area" \
  --adults 7 \
  --infants "1 (14 months)" \
  --total_pax 8 \
  --suitcases 7 \
  --hand_luggage 4 \
  --stroller \
  --vehicle "14-Seater Van" \
  --price_usd 139 \
  --deposit_pct 20 \
  --fx_rate 130 \
  --payment_method "M-Pesa" \
  --output "/mnt/user-data/outputs/Barguts_Confirmation_Heidi_BGT-CONF-2026-0001.pdf"
```

Optional args: `--driver_name`, `--driver_phone`, `--mpesa_ref`, `--notes`, `--quote_ref`

---

## Step 3 — Present & Summarise

Call `present_files` with the output path. Tell the user:

- Confirmation number
- Client name + travel date
- Deposit received (USD + KSH)
- Balance remaining on arrival (USD + KSH)
- Driver assigned (if provided)

---

## Document Sections

The confirmation receipt contains these sections in order:

1. **Header** — Barguts branding + "BOOKING CONFIRMED" stamp
2. **Reference block** — Conf no, date, linked invoice/quote refs
3. **Client details + Trip details** — Two-column layout
4. **Passenger & Luggage summary**
5. **Payment Summary** — Deposit received ✓, balance on arrival
6. **Vehicle & Driver** — Vehicle type, driver name/phone if assigned
7. **Trip Instructions** — Pick-up time reminder, luggage note, what to bring
8. **Contacts block** — Barguts + client team
9. **Footer** — FX rate disclosure, confirmation number

---

## Edge Cases

| Situation | Action |
|---|---|
| Driver not yet assigned | Omit driver row; add note "Driver details will be shared 24hrs before travel" |
| M-Pesa ref provided | Display in payment summary as proof of payment reference |
| Full payment received (no balance) | Change balance row to "FULLY PAID ✓"; remove balance warning |
| KSH-only booking | Set `price_usd` to KSH amount ÷ fx_rate, or ask user |
| No invoice ref | Leave blank; don't show the row |
| Additional special notes | Append to Trip Instructions section |
| Converting from prior invoice in context | Pull all fields automatically — do not ask user to repeat |
