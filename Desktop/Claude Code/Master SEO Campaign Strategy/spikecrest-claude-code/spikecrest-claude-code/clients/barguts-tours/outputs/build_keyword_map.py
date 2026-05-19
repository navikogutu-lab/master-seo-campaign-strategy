import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter

OUTPUT_PATH = r"c:\Users\JOHNBACUS\Desktop\Claude Code\Master SEO Campaign Strategy\spikecrest-claude-code\spikecrest-claude-code\clients\barguts-tours\outputs\carhirenairobi_keyword_map.xlsx"

# ── Colour palette ──────────────────────────────────────────────
NAVY        = "1F3864"
TEAL_HDR    = "2E86AB"
WHITE       = "FFFFFF"
LGREY       = "F5F5F5"
DGREY_TXT   = "555555"

# Category fills (background / header accent)
CAT_FILLS = {
    "Destinations":            ("E3F2FD", "2E86AB"),
    "Car Hire Basics":         ("E8F5E9", "1B7A48"),
    "Requirements & Rules":    ("F3E5F5", "6A0572"),
    "Fleet & Car Comparisons": ("FFF9E6", "C47D0E"),
    "Nairobi & Kenya Driving": ("FDE8E8", "B71C1C"),
    "Safari & Road Trips":     ("E8F5F5", "00695C"),
    "Nairobi Travel":          ("FFF3E0", "E65100"),
}

# Page type badge colours
PAGE_TYPE_FILLS = {
    "Transactional":  "FFD700",
    "Commercial":     "FFA500",
    "Informational":  "90CAF9",
}

def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)

def cat_fill(cat, header=False):
    fills = CAT_FILLS.get(cat, ("FFFFFF", "888888"))
    return PatternFill("solid", fgColor=fills[1] if header else fills[0])

def make_hdr_font(color=WHITE, size=11, bold=True):
    return Font(name="Calibri", color=color, size=size, bold=bold)

def make_font(color="000000", size=10, bold=False):
    return Font(name="Calibri", color=color, size=size, bold=bold)

def wrap_align(h="left", v="center"):
    return Alignment(horizontal=h, vertical=v, wrap_text=True)

# ── Data ────────────────────────────────────────────────────────

PAGES = [
    # (Category, Intent Cluster, Primary Query, Removed Duplicates, Page Type, Notes)

    # ── DESTINATIONS ────────────────────────────────────────────
    ("Destinations", "Nairobi–Mombasa",
     "Nairobi to Mombasa car hire & road trip guide",
     "Mombasa | distance from Nairobi to Mombasa by road | Nairobi to Diani drive | best cars for Nairobi to Mombasa road trip | Road Trip Guide from Nairobi to Mombasa",
     "Informational",
     "Include: distance, drive time, road conditions, stops, best car type. Internal link → /self-drive/, /fleet/4x4/"),

    ("Destinations", "Nairobi–Maasai Mara",
     "Nairobi to Maasai Mara car hire & self-drive guide",
     "Maasai Mara | Road Trip Guide from Nairobi to Maasai Mara | how long from Nairobi to Maasai Mara | how to get to Maasai Mara from Nairobi | road conditions to Maasai Mara | Do I need a 4WD for Maasai Mara? | best cars for Maasai Mara safari",
     "Informational",
     "Highest-value destination page. Answer 4WD question. Link → /fleet/4x4/, /services/safari/"),

    ("Destinations", "Nairobi–Nakuru",
     "Nairobi to Nakuru car hire & road trip guide",
     "Nakuru | how far is Nakuru National Park from Nairobi",
     "Informational",
     "Include: Lake Nakuru NP entry, road time, stops. Link → /fleet/suv/"),

    ("Destinations", "Nairobi–Kisumu",
     "Nairobi to Kisumu car hire & driving guide",
     "nairobi to Kisumu car hire | best route from Nairobi to Kisumu",
     "Informational",
     "Western Kenya. Include: B1 highway route, estimated time, car recommendations."),

    ("Destinations", "Nairobi–Eldoret",
     "Nairobi to Eldoret car hire & driving guide",
     "Eldoret | road trip time from Nairobi to Eldoret",
     "Informational",
     "Include: A104 route, Great Rift Valley viewpoints, distance ~314 km."),

    ("Destinations", "Nairobi–Kisii",
     "Nairobi to Kisii car hire & road trip guide",
     "kisii",
     "Informational",
     "~270 km via B1/A1. Include: scenic route info, road surface notes."),

    ("Destinations", "Nairobi–Nanyuki",
     "Nairobi to Nanyuki car hire & Mount Kenya road trip",
     "Nanyuki | driving distance between Nairobi and Mount Kenya",
     "Informational",
     "Gateway to Mount Kenya. ~200 km. Link → /services/safari/, /fleet/4x4/"),

    ("Destinations", "Nairobi–Meru",
     "Nairobi to Meru car hire & road trip guide",
     "Meru",
     "Informational",
     "~240 km via A2. Meru National Park angle. Link → /fleet/4x4/"),

    # ── CAR HIRE BASICS ─────────────────────────────────────────
    ("Car Hire Basics", "Pricing Guide",
     "How much does car hire cost in Nairobi? (2026 price guide)",
     "how much is it to hire a car in Nairobi | How much does it cost to hire a car in Nairobi? | is car hire cheaper last minute | when is car hire cheapest | why car rentals are so expensive | hidden charges in car rental",
     "Commercial",
     "PRIMARY money-support page. Include: rate table by vehicle type, deposit info, what's included. Link → all fleet pages. Linkable asset candidate."),

    ("Car Hire Basics", "Budget / Cheap Hire",
     "Cheap car hire in Nairobi: Budget options under KES 5,000/day",
     "Cheap Car Rental Nairobi Under KES X Per Day | Top Affordable Car Hire Services in Nairobi | best cars for students to rent",
     "Commercial",
     "Targets price-sensitive visitors. Include: vehicle types at budget rates, tips to save. Link → homepage, /fleet/"),

    ("Car Hire Basics", "No Deposit",
     "Car hire Nairobi without deposit: How it works",
     "Car Hire Nairobi Without Deposit | Do Nairobi car hire companies require a deposit?",
     "Transactional",
     "High buyer intent. Answer whether Barguts requires deposit. Differentiator content."),

    ("Car Hire Basics", "Unlimited Mileage",
     "Car hire Nairobi with unlimited mileage: What to know",
     "Car Hire Nairobi With Unlimited Mileage",
     "Transactional",
     "Distinct buyer intent — long-distance hirers. Explain Barguts mileage policy. Link → /services/self-drive/"),

    ("Car Hire Basics", "Company Comparison",
     "Best car hire companies in Nairobi: 2026 honest comparison",
     "Best car hire companies in Nairobi | Local vs International Car Rental Companies in Kenya",
     "Commercial",
     "Competitive page — position Barguts vs Sixt, Avis, Budget. Local vs franchise angle. Needs creative depth."),

    ("Car Hire Basics", "Car Hire vs Taxi",
     "Car hire vs taxi in Nairobi: Cost and convenience compared",
     "car hire vs taxi | car hire vs taxi cost Kenya",
     "Commercial",
     "High decision-stage intent. Compare cost per day / week. Internal link → homepage."),

    ("Car Hire Basics", "Short vs Long Term",
     "Short-term vs long-term car rental in Nairobi: Which is better?",
     "Short-Term vs Long-Term Car Rental | Daily vs Weekly Car Rental: What Saves More? | how much is long term car hire",
     "Informational",
     "Decision content. Include: cost comparison table, use-case breakdown. Link → /services/corporate/"),

    # ── REQUIREMENTS & RULES ────────────────────────────────────
    ("Requirements & Rules", "How Car Hire Works",
     "How car hire works in Kenya: Step-by-step guide",
     "what is car hire | how do you hire a car | What are the different types of car hire | do you pay for rental car before or after | how quick can you hire a car | can you return a hire car early | how long can you hire a car for | can i get a hire car delivered to my house | how to return a hire car | what is the difference between a car hire and car rental | will car rental bring car to you | are car hire companies regulated | how does car hire work in kenya",
     "Informational",
     "Top-of-funnel page. Step 1: search → 2: book → 3: pickup → 4: use → 5: return. FAQ schema."),

    ("Requirements & Rules", "Documents & Eligibility",
     "Requirements to rent a car in Nairobi: Documents, age & licence",
     "Requirements for Renting a Car in Nairobi | What documents do I need to hire a car in Nairobi? | What is the minimum age to rent a car in Kenya? | can you hire a car without your driving license | can you hire a can when you're 70 | is it bad to rent a car for someone else",
     "Informational",
     "Core requirements page. Include: licence types, age min/max, deposit, ID. FAQPage schema."),

    ("Requirements & Rules", "Foreign Licence / IDP",
     "Can tourists drive in Kenya with a foreign licence?",
     "Can Tourists Drive in Kenya? | International driving permit Kenya: what you need to know | Can I hire a car in Nairobi without a credit card? | can you hire a car without a credit card | can i use a debit card for car hire",
     "Informational",
     "Merge IDP guide here + payment methods section. High traffic from international visitors."),

    ("Requirements & Rules", "Rental Insurance",
     "Insurance for rental cars in Kenya: Complete guide",
     "Insurance Options for Rental Cars in Kenya | is car hire insurance worth it | what is car hire excess insurance | What happens if I get into an accident with a hire car? | what happens if i damage a hire car",
     "Informational",
     "Include: CDW, excess, personal accident cover, what Barguts includes. FAQPage schema."),

    ("Requirements & Rules", "Cross-Border Hire",
     "Can I cross borders with a rental car from Kenya?",
     "Can I cross borders with a rental car from Kenya?",
     "Informational",
     "Distinct intent — Uganda, Tanzania border crossings. Unique page needed. Needs creative depth."),

    ("Requirements & Rules", "Pre-Hire Checklist",
     "Checklist: What to inspect before accepting a rental car in Kenya",
     "Checklist: What to Inspect Before Renting a Car | What to check before accepting a rental car in Kenya | Top Mistakes to Avoid When Renting a Car in Kenya | features to check for car safety",
     "Informational",
     "Listicle format. 15-point checklist. Good for social sharing. Linkable asset potential."),

    # ── FLEET & CAR COMPARISONS ─────────────────────────────────
    ("Fleet & Car Comparisons", "Self-Drive vs Driver",
     "Self-drive vs car hire with driver in Nairobi: Which is better?",
     "Self Drive vs Chauffeur car hire | Car Hire With Driver vs self-drive | car hire vs hiring a driver in Nairobi | can I hire a car without a driver",
     "Informational",
     "Decision page. Support both /services/self-drive/ and /services/with-driver/. Include cost comparison table."),

    ("Fleet & Car Comparisons", "Safari Car Choice",
     "Best car for a Kenya safari: 4WD, SUV or standard car?",
     "best car for a safari | best car to hire for safari in Kenya | 4x4 vs normal car for safari | best offroad cars to rent | best cars for rough roads in Kenya | which cars are good for upcountry travel | best cars for mountain driving | cars suitable for dirt roads | 4x4 vs AWD which is better for rough roads | low ground clearance vs high clearance cars",
     "Informational",
     "Key support page for /services/safari/ and /fleet/4x4/. Answer 4WD question definitively."),

    ("Fleet & Car Comparisons", "Manual vs Automatic",
     "Manual vs automatic car hire in Nairobi: Which should you choose?",
     "Manual vs Automatic Rental Cars: What to Choose? | automatic vs manual car which is better to rent | manual cars vs automatic pros and cons | manual vs automatic fuel consumption | easiest cars to drive for beginners | best automatic cars for city driving | which cars are easy to park | best cars for new drivers | cars with light steering for city use",
     "Informational",
     "Include: Kenya context (right-hand traffic), tourist perspective, Barguts fleet split."),

    ("Fleet & Car Comparisons", "Fuel Efficiency",
     "Most fuel-efficient rental cars in Kenya: Models compared",
     "most fuel efficient cars for rental | which rental cars consume less fuel | best cars for long distance fuel economy | cheapest cars to run for a road trip | sedan vs SUV fuel cost comparison | SUV fuel consumption per km Kenya | best economical cars to hire | is a Prado fuel efficient | manual vs automatic fuel consumption",
     "Informational",
     "Include: KES/km cost table by vehicle class. Link → /fleet/ pages. Linkable asset potential."),

    ("Fleet & Car Comparisons", "Reliability",
     "Most reliable rental cars in Kenya: Brands and models ranked",
     "most reliable cars to rent | cars that rarely break down | best car brands for reliability Kenya | Toyota vs Nissan reliability comparison | cars with low maintenance issues | common problems with rental SUVs | most durable cars for rough roads | best cars for long term use",
     "Informational",
     "Trust-building content. Position Toyota fleet. FAQ schema."),

    ("Fleet & Car Comparisons", "Safety Ratings",
     "Safest rental cars in Kenya: What to look for",
     "safest cars to rent | safest cars to hire | cars with best safety ratings Kenya | SUV vs sedan safety comparison | cars with airbags and ABS | safest cars for family travel | which cars are best in accidents | cars with stability control | best cars for night driving | safest cars for highway driving",
     "Informational",
     "Trust content. Include: safety feature checklist. Link → /fleet/ pages."),

    ("Fleet & Car Comparisons", "Best Road Trip Cars",
     "Best cars for road trips in Kenya: SUV, sedan or 4WD?",
     "Best cars to rent for Kenyan Road Trips | best cars to rent for long distance travel Kenya | which car is best to hire for long distance travel | best cars for long distance comfort | is a hatchback good for long trips | best car type for family travel | best cars for family trips Kenya | best cars for group travel | most comfortable cars to rent | best cars for couples road trip | best cars for camping trips | which cars handle potholes best | which cars are stable at high speed | best cars for rainy conditions | best cars for highway driving Kenya | easiest cars for long distance driving",
     "Informational",
     "Hub page for fleet comparison. Link → all /fleet/ pages. FAQ schema."),

    # ── NAIROBI & KENYA DRIVING ──────────────────────────────────
    ("Nairobi & Kenya Driving", "Nairobi Traffic Guide",
     "Driving in Nairobi: Traffic tips for visitors",
     "Tips for Driving in Nairobi Traffic | How to drive safely in Nairobi (traffic tips for visitors) | is driving in Nairobi difficult | how to avoid traffic in Nairobi | what is traffic like in Nairobi | worst traffic areas in Nairobi | when is traffic highest in Nairobi | is it safe to drive at night in Nairobi | parking availability in Nairobi | road conditions in Nairobi | are Nairobi roads good for small cars | best cars for traffic in Nairobi | how long does it take to cross Nairobi | best car category for city driving Nairobi",
     "Informational",
     "High-traffic bridge page. Linker pool: expat sites, hotels, Nairobi tourism sites. Link → homepage."),

    ("Nairobi & Kenya Driving", "Kenya Road Rules",
     "Kenya road rules: Speed limits, police checks & driving laws",
     "driving rules in Nairobi Kenya | Kenya road conditions: what to expect outside Nairobi | Kenya road rules: speed limits, police checks, and matatus",
     "Informational",
     "Include: speed limits, seatbelt laws, matatu culture, police checks. FAQPage schema."),

    ("Nairobi & Kenya Driving", "Fuel & Costs",
     "Fuel prices in Kenya: How to budget for a road trip",
     "Fuel Costs & Driving Tips in Kenya | Fuel prices in Kenya and budgeting for a road trip",
     "Informational",
     "Include: current petrol/diesel prices, fuel consumption by car type, KES cost per km table. Update monthly."),

    ("Nairobi & Kenya Driving", "Self-Drive Safety",
     "Is it safe to self-drive in Kenya?",
     "Is it safe to self-drive in Kenya? | is it safe to rent a car in Nairobi",
     "Informational",
     "Reassurance content for hesitant visitors. High conversion impact. Link → /services/self-drive/"),

    ("Nairobi & Kenya Driving", "Getting Around Nairobi",
     "How to get around Nairobi: Car hire, Uber or public transport?",
     "how to get around Nairobi | best way to move around Nairobi | transport options in Nairobi for tourists | is it better to drive or use Uber in Nairobi | is public transport safe in Nairobi | can you drive yourself in Nairobi | how to travel within Nairobi comfortably",
     "Informational",
     "Bridge page — linker pool: hotels, embassy sites, Nairobi tourism. Link → homepage."),

    # ── SAFARI & ROAD TRIPS ──────────────────────────────────────
    ("Safari & Road Trips", "Self-Drive Safari Planning",
     "Self-drive safari from Nairobi: Complete planning guide",
     "self drive safari from Nairobi | is self drive safari allowed in Kenya | how to plan a safari from Nairobi | best cars for safari from Nairobi | driving to national parks from Nairobi | cost of safari from Nairobi | best way to travel to Amboseli from Nairobi | can you do a safari from Nairobi | 4x4 vs normal car for safari",
     "Informational",
     "Pillar page for safari content. Link → /services/safari/, /fleet/4x4/, destination pages. High link attraction."),

    ("Safari & Road Trips", "Top Road Trips",
     "Top 10 road trips from Nairobi",
     "Top 10 Road Trips You Can Take from Nairobi | road trip ideas from Nairobi | places near Nairobi for road trips | scenic drives around Nairobi | Best Cars to Rent for Kenyan Road Trips",
     "Informational",
     "Linkable asset. Links to all 8 destination pages. High shareability. Tourism board outreach target."),

    ("Safari & Road Trips", "Weekend Getaways",
     "Best weekend getaways from Nairobi by car",
     "best weekend getaways from Nairobi | romantic places near Nairobi | family outing places near Nairobi | picnic spots near Nairobi | camping sites near Nairobi | best places to relax outside Nairobi | outdoor activities near Nairobi | best day trips from Nairobi",
     "Informational",
     "Lifestyle content. Broad linker pool: travel blogs, lifestyle sites, Nairobi expat sites."),

    ("Safari & Road Trips", "Nairobi National Park Drive",
     "Driving Guide to Nairobi National Park",
     "Driving Guide to Nairobi National Park",
     "Informational",
     "Specific park guide. Include: gate locations, best car, fees, hours. Link → /fleet/suv/, /fleet/4x4/"),

    ("Safari & Road Trips", "Ngong Hills Day Trip",
     "How to Plan a Day Trip to Ngong Hills from Nairobi",
     "How to Plan a Day Trip to Ngong Hills",
     "Informational",
     "Local Nairobi destination. Include: route, drive time, what to bring. Link → /services/self-drive/"),

    # ── NAIROBI TRAVEL ───────────────────────────────────────────
    ("Nairobi Travel", "Nairobi Tourist Guide",
     "Best places to visit in Nairobi: Complete tourist guide",
     "Best Places to Visit in Nairobi | top tourist attractions in Nairobi | Nairobi sightseeing guide | hidden gems in Nairobi | national parks near Nairobi | nature parks near Nairobi | best way to explore Nairobi city",
     "Informational",
     "Bridge page — largest linker pool: embassies, hotels, expat sites, tourist boards. Link → homepage."),

    ("Nairobi Travel", "Nairobi Itinerary",
     "Nairobi 3-day travel itinerary: What to see and do",
     "what to do in Nairobi for 3 days | Nairobi travel itinerary",
     "Informational",
     "Decision-support page for visitors. Include: car hire CTA for each day. Link → homepage, /services/"),

    ("Nairobi Travel", "Best Time to Visit Kenya",
     "Best time to visit Kenya: Travel and car hire guide",
     "Best time to visit Kenya: travel & car hire guide",
     "Informational",
     "Seasonal content. Include: safari season, long/short rains, what to hire per season."),

    ("Nairobi Travel", "Is Nairobi Safe",
     "Is Nairobi safe for tourists? Honest guide for visitors",
     "is Nairobi safe for tourists | safest areas in Nairobi",
     "Informational",
     "Reassurance content. High search volume. Link → homepage. Good for hotel/expat site outreach."),
]

SUPPLEMENTARY = [
    # (Category, Query, Reason, Parent Page)
    ("Destinations", "distance from Nairobi to Naivasha", "Data point / section", "Top 10 road trips from Nairobi"),
    ("Destinations", "Nairobi day trip distances", "Data point / section", "Top 10 road trips from Nairobi"),
    ("Car Hire Basics", "is car hire cheaper last minute", "FAQ — Single-fact", "How much does car hire cost in Nairobi? (2026 price guide)"),
    ("Car Hire Basics", "when is car hire cheapest", "FAQ — Single-fact", "How much does car hire cost in Nairobi? (2026 price guide)"),
    ("Car Hire Basics", "why car rentals are so expensive", "Sub-topic / section", "How much does car hire cost in Nairobi? (2026 price guide)"),
    ("Car Hire Basics", "hidden charges in car rental", "Sub-topic / section", "How much does car hire cost in Nairobi? (2026 price guide)"),
    ("Car Hire Basics", "how much is wedding car hire", "FAQ — Single-fact", "Wedding Car Hire Nairobi [money page]"),
    ("Car Hire Basics", "how much is it to hire a 7 seater car", "FAQ — Single-fact", "7 Seater Car Hire Nairobi [money page]"),
    ("Car Hire Basics", "best cars for students to rent", "Sub-topic / section", "Cheap car hire in Nairobi: Budget options under KES 5,000/day"),
    ("Car Hire Basics", "best cars for long stays", "Sub-topic / section", "Short-term vs long-term car rental in Nairobi: Which is better?"),
    ("Requirements & Rules", "can you return a hire car early", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "how long can you hire a car for", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "can i get a hire car delivered to my house", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "how to return a hire car", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "what is the difference between a car hire and car rental", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "will car rental bring car to you", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "are car hire companies regulated", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "do you pay for rental car before or after", "FAQ — Single-fact", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "is it bad to rent a car for someone else", "FAQ — Single-fact", "Requirements to rent a car in Nairobi: Documents, age & licence"),
    ("Requirements & Rules", "can you hire a can when you're 70", "FAQ — Single-fact", "Requirements to rent a car in Nairobi: Documents, age & licence"),
    ("Requirements & Rules", "car hire agreement form", "Sub-topic / section", "How car hire works in Kenya: Step-by-step guide"),
    ("Requirements & Rules", "can you hire a car with a baby seat", "FAQ — Single-fact", "7 Seater Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "hybrid cars for rent Kenya", "FAQ — Single-fact", "Most fuel-efficient rental cars in Kenya: Models compared"),
    ("Fleet & Car Comparisons", "best 7 seater cars to hire", "FAQ — Single-fact", "7 Seater Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "how many people can fit in a Prado", "FAQ — Single-fact", "Toyota Prado Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "is a Prado fuel efficient", "FAQ — Single-fact", "Toyota Prado Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "van vs SUV passenger capacity", "FAQ — Single-fact", "Minivan & Bus Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "how much luggage fits in a sedan", "FAQ — Single-fact", "Best cars for road trips in Kenya: SUV, sedan or 4WD?"),
    ("Fleet & Car Comparisons", "minibus vs van which is better", "FAQ — Single-fact", "Minivan & Bus Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "4x4 vs AWD which is better for rough roads", "Sub-topic / section", "4x4 Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "cars with large boot space for travel", "FAQ — Single-fact", "Best cars for road trips in Kenya: SUV, sedan or 4WD?"),
    ("Fleet & Car Comparisons", "luxury cars for hire experience", "Sub-topic / section", "Luxury Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "premium SUV vs luxury sedan comparison", "Sub-topic / section", "Luxury Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "best cars for executive travel", "FAQ — Single-fact", "Corporate Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "cars with leather seats rental", "FAQ — Single-fact", "Luxury Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "best suspension cars for comfort", "FAQ — Single-fact", "Best cars for road trips in Kenya: SUV, sedan or 4WD?"),
    ("Fleet & Car Comparisons", "cars with airbags and ABS", "FAQ — Single-fact", "Safest rental cars in Kenya: What to look for"),
    ("Fleet & Car Comparisons", "cars with stability control", "FAQ — Single-fact", "Safest rental cars in Kenya: What to look for"),
    ("Fleet & Car Comparisons", "cars with sunroof for hire", "FAQ — Single-fact", "Fleet & car pages [relevant fleet money page]"),
    ("Fleet & Car Comparisons", "cars with GPS navigation", "FAQ — Single-fact", "Fleet & car pages [relevant fleet money page]"),
    ("Fleet & Car Comparisons", "cars with reverse camera", "FAQ — Single-fact", "Fleet & car pages [relevant fleet money page]"),
    ("Fleet & Car Comparisons", "cars with Android Auto / Apple CarPlay", "FAQ — Single-fact", "Fleet & car pages [relevant fleet money page]"),
    ("Fleet & Car Comparisons", "cars with cruise control", "FAQ — Single-fact", "Fleet & car pages [relevant fleet money page]"),
    ("Fleet & Car Comparisons", "cars with good AC for hot weather", "FAQ — Single-fact", "Fleet & car pages [relevant fleet money page]"),
    ("Fleet & Car Comparisons", "cars with charging ports for road trips", "FAQ — Single-fact", "Best cars for road trips in Kenya: SUV, sedan or 4WD?"),
    ("Fleet & Car Comparisons", "cars with foldable seats", "FAQ — Single-fact", "7 Seater Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "best cars for airport pickup luggage", "FAQ — Single-fact", "Airport Transfer Nairobi [money page]"),
    ("Fleet & Car Comparisons", "best cars for weddings", "FAQ — Single-fact", "Wedding Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "best cars for business travel", "FAQ — Single-fact", "Corporate Car Hire Nairobi [money page]"),
    ("Fleet & Car Comparisons", "best cars for camping trips", "FAQ — Single-fact", "Best weekend getaways from Nairobi by car"),
    ("Fleet & Car Comparisons", "best cars for couples road trip", "Sub-topic / section", "Best cars for road trips in Kenya: SUV, sedan or 4WD?"),
    ("Nairobi & Kenya Driving", "traffic situation in Nairobi today", "REMOVE — Real-time/dynamic", "REMOVE — no page"),
    ("Nairobi & Kenya Driving", "road conditions in Nairobi", "Sub-topic / section", "Driving in Nairobi: Traffic tips for visitors"),
    ("Nairobi & Kenya Driving", "are Nairobi roads good for small cars", "FAQ — Single-fact", "Driving in Nairobi: Traffic tips for visitors"),
    ("Nairobi & Kenya Driving", "how long does it take to cross Nairobi", "FAQ — Single-fact", "Driving in Nairobi: Traffic tips for visitors"),
    ("Nairobi & Kenya Driving", "is it safe to drive at night in Nairobi", "Sub-topic / section", "Driving in Nairobi: Traffic tips for visitors"),
    ("Nairobi & Kenya Driving", "parking availability in Nairobi", "Sub-topic / section", "Driving in Nairobi: Traffic tips for visitors"),
    ("Nairobi & Kenya Driving", "driving rules in Nairobi Kenya", "Same intent as primary", "Kenya road rules: Speed limits, police checks & driving laws"),
    ("Safari & Road Trips", "how to get to Maasai Mara National Reserve from Nairobi", "Same intent as primary", "Nairobi to Maasai Mara car hire & self-drive guide"),
    ("Safari & Road Trips", "road conditions to Maasai Mara", "Sub-topic / section", "Nairobi to Maasai Mara car hire & self-drive guide"),
    ("Safari & Road Trips", "how long from Nairobi to Maasai Mara National Reserve", "Data point / section", "Nairobi to Maasai Mara car hire & self-drive guide"),
    ("Safari & Road Trips", "best way to travel to Amboseli from Nairobi", "Sub-topic / section", "Self-drive safari from Nairobi: Complete planning guide"),
    ("Safari & Road Trips", "cost of safari from Nairobi", "Sub-topic / section", "Self-drive safari from Nairobi: Complete planning guide"),
    ("Safari & Road Trips", "is self drive safari allowed in Kenya", "FAQ — Single-fact", "Self-drive safari from Nairobi: Complete planning guide"),
    ("Safari & Road Trips", "can you do a safari from Nairobi", "FAQ — Single-fact", "Self-drive safari from Nairobi: Complete planning guide"),
    ("Safari & Road Trips", "scenic drives around Nairobi", "Sub-topic / section", "Top 10 road trips from Nairobi"),
    ("Safari & Road Trips", "places near Nairobi for road trips", "Same intent as primary", "Top 10 road trips from Nairobi"),
    ("Safari & Road Trips", "road trip ideas from Nairobi", "Same intent as primary", "Top 10 road trips from Nairobi"),
    ("Safari & Road Trips", "family outing places near Nairobi", "Sub-topic / section", "Best weekend getaways from Nairobi by car"),
    ("Safari & Road Trips", "picnic spots near Nairobi", "Sub-topic / section", "Best weekend getaways from Nairobi by car"),
    ("Safari & Road Trips", "camping sites near Nairobi", "Sub-topic / section", "Best weekend getaways from Nairobi by car"),
    ("Safari & Road Trips", "romantic places near Nairobi", "Sub-topic / section", "Best weekend getaways from Nairobi by car"),
    ("Safari & Road Trips", "best places to relax outside Nairobi", "Sub-topic / section", "Best weekend getaways from Nairobi by car"),
    ("Safari & Road Trips", "outdoor activities near Nairobi", "Sub-topic / section", "Best weekend getaways from Nairobi by car"),
    ("Nairobi Travel", "top tourist attractions in Nairobi", "Same intent as primary", "Best places to visit in Nairobi: Complete tourist guide"),
    ("Nairobi Travel", "Nairobi sightseeing guide", "Same intent as primary", "Best places to visit in Nairobi: Complete tourist guide"),
    ("Nairobi Travel", "hidden gems in Nairobi", "Sub-topic / section", "Best places to visit in Nairobi: Complete tourist guide"),
    ("Nairobi Travel", "national parks near Nairobi", "Sub-topic / section", "Best places to visit in Nairobi: Complete tourist guide"),
    ("Nairobi Travel", "nature parks near Nairobi", "Sub-topic / section", "Best places to visit in Nairobi: Complete tourist guide"),
    ("Nairobi Travel", "best way to explore Nairobi city", "Sub-topic / section", "Best places to visit in Nairobi: Complete tourist guide"),
    ("Nairobi Travel", "what to do in Nairobi for 3 days", "Same intent as primary", "Nairobi 3-day travel itinerary: What to see and do"),
    ("Nairobi Travel", "Nairobi travel itinerary", "Same intent as primary", "Nairobi 3-day travel itinerary: What to see and do"),
    ("Nairobi Travel", "safest areas in Nairobi", "Sub-topic / section", "Is Nairobi safe for tourists? Honest guide for visitors"),

    # REMOVES
    ("Requirements & Rules", "can i hire a car after a driving ban", "REMOVE — UK-specific, not relevant", "REMOVE — no page"),
    ("Requirements & Rules", "when can you hire a car abroad", "REMOVE — UK-specific, not relevant", "REMOVE — no page"),
    ("Requirements & Rules", "can you claim vat on car hire", "REMOVE — UK tax law, not Kenya", "REMOVE — no page"),
    ("Requirements & Rules", "can you hire a car with a tow bar", "REMOVE — not a Barguts service", "REMOVE — no page"),
    ("Requirements & Rules", "can i use my car for private hire", "REMOVE — different business model", "REMOVE — no page"),
    ("Requirements & Rules", "what is turo car hire", "REMOVE — competitor product", "REMOVE — no page"),
    ("Requirements & Rules", "what is pco car hire", "REMOVE — UK-specific", "REMOVE — no page"),
    ("Requirements & Rules", "what is uber car hire", "REMOVE — competitor product", "REMOVE — no page"),
    ("Fleet & Car Comparisons", "best cars for Uber driving Kenya", "REMOVE — competitor use case", "REMOVE — no page"),
    ("Car Hire Basics", "how much to hire a rally car", "REMOVE — not a Barguts service", "REMOVE — no page"),
    ("Nairobi & Kenya Driving", "can i hire a car while my license is being renewed", "REMOVE — UK-specific scenario", "REMOVE — no page"),
]

# ── Build workbook ───────────────────────────────────────────────
wb = openpyxl.Workbook()

# ── SHEET 1: Pages to Create ─────────────────────────────────────
ws1 = wb.active
ws1.title = "Pages to Create"

col_widths_s1 = [22, 26, 48, 62, 16, 44]
for i, w in enumerate(col_widths_s1, 1):
    ws1.column_dimensions[get_column_letter(i)].width = w

# Row 1 — banner
ws1.merge_cells("A1:F1")
c = ws1["A1"]
c.value = "carhirenairobi.co.ke — Keyword Map: Pages to Create   |   43 pages across 7 categories   |   SpikeCrest SEO"
c.fill = PatternFill("solid", fgColor=NAVY)
c.font = make_hdr_font(WHITE, 12)
c.alignment = wrap_align("center")
ws1.row_dimensions[1].height = 28

# Row 2 — sub
ws1.merge_cells("A2:F2")
c = ws1["A2"]
c.value = "Each row = one URL. Use 'Primary Query' as H1/page title. Removed duplicates belong on that page as FAQs, H2s, or inline mentions."
c.fill = PatternFill("solid", fgColor="E8ECF0")
c.font = make_font("555555", 9)
c.alignment = wrap_align("center")
ws1.row_dimensions[2].height = 18

# Row 3 — headers
headers_s1 = ["Category", "Intent Cluster", "✅ Primary Query (Page Title / H1)", "🗑 Removed Duplicates (Same Intent)", "Page Type", "Notes"]
for col, h in enumerate(headers_s1, 1):
    c = ws1.cell(row=3, column=col, value=h)
    c.fill = PatternFill("solid", fgColor=TEAL_HDR)
    c.font = make_hdr_font(WHITE, 10)
    c.alignment = wrap_align("center")
    c.border = thin_border()
ws1.row_dimensions[3].height = 22
ws1.freeze_panes = "A4"

# Data rows
for row_i, (cat, cluster, primary, dupes, ptype, notes) in enumerate(PAGES, 4):
    bg = CAT_FILLS.get(cat, ("EEEEEE", "888888"))[0]
    row_fill = PatternFill("solid", fgColor=bg)
    pt_fill  = PatternFill("solid", fgColor=PAGE_TYPE_FILLS.get(ptype, "FFFFFF"))

    cells = [cat, cluster, primary, dupes, ptype, notes]
    for col_i, val in enumerate(cells, 1):
        c = ws1.cell(row=row_i, column=col_i, value=val)
        c.border = thin_border()
        c.alignment = wrap_align()
        if col_i == 5:
            c.fill = pt_fill
            c.font = make_font("333333", 9, True)
            c.alignment = wrap_align("center")
        elif col_i == 3:
            c.fill = row_fill
            c.font = make_font("000000", 10, True)
        elif col_i == 4:
            c.fill = PatternFill("solid", fgColor="F5F5F5")
            c.font = make_font(DGREY_TXT, 9)
        else:
            c.fill = row_fill
            c.font = make_font("333333", 10)
    ws1.row_dimensions[row_i].height = 52

# ── SHEET 2: Supplementary Map ────────────────────────────────────
ws2 = wb.create_sheet("Supplementary Map")

col_widths_s2 = [24, 50, 38, 56]
for i, w in enumerate(col_widths_s2, 1):
    ws2.column_dimensions[get_column_letter(i)].width = w

# Banner
ws2.merge_cells("A1:D1")
c = ws2["A1"]
c.value = "Supplementary Map — Queries that do NOT get their own page   |   SpikeCrest SEO"
c.fill = PatternFill("solid", fgColor=NAVY)
c.font = make_hdr_font(WHITE, 12)
c.alignment = wrap_align("center")
ws2.row_dimensions[1].height = 28

# Sub
ws2.merge_cells("A2:D2")
c = ws2["A2"]
c.value = "Each query belongs on the parent page as a FAQ block, H2 section, table row, or inline mention. Red rows = remove entirely (no page on any site)."
c.fill = PatternFill("solid", fgColor="E8ECF0")
c.font = make_font("555555", 9)
c.alignment = wrap_align("center")
ws2.row_dimensions[2].height = 18

# Headers
headers_s2 = ["Category", "Query (No Standalone Page)", "Reason", "Recommended Parent Page"]
for col, h in enumerate(headers_s2, 1):
    c = ws2.cell(row=3, column=col, value=h)
    c.fill = PatternFill("solid", fgColor=TEAL_HDR)
    c.font = make_hdr_font(WHITE, 10)
    c.alignment = wrap_align("center")
    c.border = thin_border()
ws2.row_dimensions[3].height = 22
ws2.freeze_panes = "A4"

REMOVE_FILL = PatternFill("solid", fgColor="FFE0E0")
REMOVE_FONT = Font(name="Calibri", color="CC0000", size=10)
PARENT_FILL = PatternFill("solid", fgColor="FFF9E6")

for row_i, (cat, query, reason, parent) in enumerate(SUPPLEMENTARY, 4):
    is_remove = "REMOVE" in parent
    bg = CAT_FILLS.get(cat, ("EEEEEE", "888888"))[0]
    row_fill = REMOVE_FILL if is_remove else PatternFill("solid", fgColor=bg)

    for col_i, val in enumerate([cat, query, reason, parent], 1):
        c = ws2.cell(row=row_i, column=col_i, value=val)
        c.border = thin_border()
        c.alignment = wrap_align()
        if is_remove:
            c.fill = REMOVE_FILL
            c.font = REMOVE_FONT
        elif col_i == 4:
            c.fill = PARENT_FILL
            c.font = make_font("333333", 10, True)
        else:
            c.fill = row_fill
            c.font = make_font("333333", 10)
    ws2.row_dimensions[row_i].height = 42

# Footer note on Sheet 2
last = len(SUPPLEMENTARY) + 4
ws2.merge_cells(f"A{last}:D{last}")
c = ws2.cell(row=last, column=1,
             value="🔴 Red rows = REMOVE. These queries have no matching page intent for this site. Do not create pages for them.")
c.fill = PatternFill("solid", fgColor="FFE0E0")
c.font = Font(name="Calibri", color="CC0000", size=9, bold=True)
c.alignment = wrap_align("center")

wb.save(OUTPUT_PATH)
print(f"Saved: {OUTPUT_PATH}")
print(f"Sheet 1: {len(PAGES)} pages to create")
print(f"Sheet 2: {len(SUPPLEMENTARY)} supplementary / remove entries")
