# RGWebD rebuild data. Facts from https://www.rgwebd.com (fetched 2026-11-30); see notes.md.
BASE = "https://rgwebd.github.io/rgwebdnew1/"
NAME = "RGWebD"
LEGAL = "Reese's Remedies LLC"
DOC = "L26000294880"
SUNBIZ = "https://search.sunbiz.org/Inquiry/corporationsearch/SearchResultDetail?aggregateId=flal-l26000294880-48977c3a-25ea-407b-9676-68fea6f63b11&directionType=Initial&inquirytype=EntityName&listNameOrder=REESESPIECES+P230000806560&searchNameOrder=REESESREMEDIES+L260002948800&searchTerm=REESE%27S+PIECES+"
PHONE = "(904) 539-1244"
TEL = "+19045391244"
EMAIL = "rgwebd@gmail.com"
STREET = "601 Custer Cir"
CITY = "Orange Park"
REGION = "FL"
ZIP = "32073"
IG = "https://www.instagram.com/rgwebd/"
FB = "https://www.facebook.com/profile.php?id=61590092295724"
YELP = "https://www.yelp.com/biz/rgwebd-orange-park"

PACKAGES = [
  dict(rung="Get Online", price=300, name="Starter Website",
       blurb="A clean, professional single-page website that gives your business a credible place online.",
       items=["Single-page professional website","Mobile responsive","Company branding, services and tap-to-call","Contact / lead form","Hosting and domain setup assistance","Fast launch","Client owns the website"]),
  dict(rung="Get Found", price=500, name="AI SEO + AEO Website",
       blurb="The words and structure that make your business more visible to Google, Siri, Alexa and ChatGPT.",
       items=["Everything in Get Online","AI-assisted competitor and keyword research","Optimized service copy and on-page SEO","Titles, meta descriptions and heading structure","Internal linking and appropriate schema","FAQ / question-based AEO content","Voice-search-friendly content","AI-search-friendly content structure"]),
  dict(rung="Get Visible", price=700, name="Online Presence",
       blurb="A complete local presence across the five profiles customers and search platforms expect to find.",
       items=["Everything in Get Found","Google Business Profile creation or audit / optimization","Apple Business Connect creation or audit / optimization","NAP, hours and business information cleanup","Google, Apple, Bing, Yelp and Facebook listings","Existing profiles corrected and optimized, never duplicated"]),
  dict(rung="Build Authority", price=1000, name="Authority + Content Activation",
       blurb="Deeper authority plus one week of AI-optimized content activation.",
       items=["Everything in the $700 Online Presence package","10 total core + authority listings / citations","5 additional placements selected for your city, trade and industry","Google Business, Apple Business, Facebook and Instagram audit / review","SEO + AEO + voice-search + Maps foundation","3 core campaigns adapted across three platforms","9 total platform placements in one launch week (3 Google + 3 Facebook + 3 Instagram)"]),
]

PLANS = [
  dict(name="Presence Care", price=299, tag="Organic foundation. No ad spend needed.",
       items=["Google Business Profile monitoring + optimization","2 Google Business posts per month","2 content campaigns adapted for Facebook + Instagram","Review monitoring / reply assistance","Citation and NAP monitoring","Minor website SEO updates","Monthly report"]),
  dict(name="Local Inbound Ads", price=599, tag="More calls from people already searching.", pop=True,
       items=["Everything in Presence Care","Google Search Ads management up to $2,500/mo ad spend","High-intent phrase and exact match keywords","Search Partners and Display Network turned off","Weekly search-term review and negative keywords","Google Business Profile optimization","Monthly report: spend, clicks, cost per lead, calls and forms"]),
  dict(name="Authority Growth", price=999, tag="Own your local market.",
       items=["Everything in Local Inbound Ads","Google Search Ads management up to $5,000/mo ad spend","Ongoing landing page testing and improvements","Deeper content strategy","One substantial new or expanded service, location, or resource page monthly","Stronger backlink / outreach effort","Competitor backlink-gap work","AI / AEO visibility checks","Conversion optimization","Monthly strategy call","Priority updates"]),
]

LEADFLOW = [
  ("LeadFlow Starter","$500 setup","+ $149/month","A simple, powerful way to make sure no lead gets missed.",["Web form to instant text/email response","Lead notification (to you or your team)","Simple pipeline (see where each lead is)","Missed-call text-back","Basic review request (after job or estimate)"]),
  ("LeadFlow Pro","$750–$1,000 setup","+ $299/month","More tools. More follow-up. More customers.",["Everything in Starter","Multi-step SMS / email follow-up","Estimate reminders","Appointment reminders","Pipeline automation (move leads automatically)","Customer follow-up (after the job)","Old lead reactivation (bring past leads back)"]),
  ("LeadFlow Advanced","$1,500+ setup","+ $499+/month","A fully customized system built for scale.",["Everything in Pro","Advanced workflows (custom sequences)","Multiple departments or teams","Custom triggers (based on behavior or source)","Deeper reporting & insights","Advanced routing and 24/7 AI text response","Business Hub integration (website, CRM, payments + more)"]),
]
CONCIERGE = [
  ("AI Website Concierge","$500 setup","+ $149/month","A friendly AI assistant on your website that answers questions and captures real leads.",["Answers common questions","Captures name, phone, email and job details","Hands the lead to the business","Ideal for after-hours website traffic"]),
  ("AI Lead Agent","$1,000+ setup","+ $299/month","A more advanced AI agent that qualifies, books and keeps your pipeline moving.",["Qualifies leads","Books appointments or requests","Updates the CRM","Triggers text/email automation","Routes inquiries to the right person or location","Integrates with LeadFlow"]),
  ("Custom AI Workflows","Quoted separately","","Custom AI and voice solutions tailored to your business, industry and goals.",["Advanced routing and logic","AI text conversations (inbound and outbound)","Custom scripts and training","Deeper integrations with your existing systems","Multi-step workflows"]),
]
HUB_CORE = [("Customers / CRM","Keep customer details and history organized in one place."),("Estimates","Create and track estimates without scattered documents."),("Invoices","Keep customer billing records connected to the work."),("Job Tracking","See active work and its current status."),("Payment Tracking","See what's paid, what's due and what still needs attention.")]
HUB_UP = ["Employee accounts","Permissions","Scheduling","Dispatching","SMS / email automation","Online payments","QuickBooks integration","Payment integrations","Custom workflows","Dashboards","Reporting","Portals","E-signatures","Other custom features"]

AREAS = ["Orange Park","Jacksonville","Jacksonville Beach","St. Augustine","Fleming Island","Middleburg","Green Cove Springs","Ponte Vedra Beach","Atlantic Beach","Neptune Beach","Mandarin","Oakleaf Plantation","Julington Creek","Nocatee"]

CLIENTS = [
  ("shishu-matcha","Shishu Matcha","Online store","Premium Japanese matcha collection sourced from Yame, Fukuoka.","https://www.shishumatcha.com","www.shishumatcha.com"),
  ("get-gutters-jax","Get Gutters Jax","Northeast Florida","Seamless gutters, repairs, guards, cleaning, and fascia services across Northeast Florida.","https://www.getguttersjax.com","www.getguttersjax.com"),
  ("pirates-bay-st-aug","Pirates Bay St Aug","St. Augustine, FL","St. Augustine smoke shop site featuring products, store details, hours, and directions.","https://thepiratesbaystaug.com","thepiratesbaystaug.com"),
  ("pirates-bay-jax","Pirates Bay Smoke Shop","Orange Park, FL","Orange Park storefront site featuring products, drive-thru details, hours, and directions.","https://thepiratesbayjax.com","thepiratesbayjax.com"),
  ("legacy-premier-painting","Legacy Premier Painting","Maricopa County, AZ","Residential, commercial, and HOA painting services across Maricopa County, Arizona.","https://legacypremierpainting.com","legacypremierpainting.com"),
  ("god-fearing-sisters","God Fearing Sisters Services","North Central Florida","Cleaning and home-improvement services serving North Central Florida.","https://godfearingsisters.com","godfearingsisters.com"),
  ("perfection-in-paint","Perfection in Paint","Jacksonville, FL","Residential interior and exterior painting services in Jacksonville.","https://www.perfectioninpaint.com","www.perfectioninpaint.com"),
  ("boardman-lawn-care","Boardman Lawn Care Hub","Jacksonville, FL","Lawn care, landscaping, and land-clearing services around Jacksonville.","https://boardmanlawncare.com","boardmanlawncare.com"),
  ("grasshopper-earth","Grasshopper Earth Services","Central Florida","Crane tree removal, storm relief, and custom construction across Central Florida.","https://grasshopperearthservice.com","grasshopperearthservice.com"),
]

GROUPS = ["Legal & professional","Home services","Outdoor & build","Auto & transport","Food, venues & retail"]
NOEMBED = set()  # client sites that refuse framing (checked 2026-12-01: none send X-Frame-Options/CSP frame-ancestors)
