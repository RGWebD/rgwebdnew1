def work():
    inds = sorted(rows, key=lambda r: r["ind"])
    chips = '<button class="chip" data-g="all" aria-pressed="true">All</button>' + "".join(f'<button class="chip" data-g="{i}" aria-pressed="false">{E(g)}</button>' for i,g in enumerate(GROUPS))
    opts = '<option value="">Every industry</option>' + "".join(f'<option value="{r["k"]}">{E(r["ind"])}</option>' for r in inds)
    body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Work</span></nav>
<span class="kick">Find your industry</span><h1>{len(rows)} industries. <span class="gt">One look at yours.</span></h1><p class="lead">Filter by trade to see a concept preview built for a business like yours, then open the live demo on your phone. Scroll down for live client sites.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap" id="gallery">
<div class="gtools"><div class="chips" role="group" aria-label="Filter by category">{chips}</div>
<div style="display:flex;gap:12px;flex-wrap:wrap;flex:1 1 360px;justify-content:flex-end"><div class="sel" style="flex:1 1 200px;max-width:260px"><label class="sr" for="gi">Industry</label><select id="gi" style="height:48px;font-size:15px;border-radius:999px">{opts}</select></div>
<div class="gsearch"><label class="sr" for="gq">Search</label>{ICON["search"]}<input id="gq" type="search" placeholder="Search a trade or city"></div></div></div>
<p class="gcount" id="gcount" aria-live="polite"></p>
<div class="grid">{"".join(card(r) for r in rows)}</div><p class="empty" id="gempty" hidden>No match yet. Your industry can still get a free preview. <a href="@/contact/#preview">Request yours →</a></p>
<p class="note" style="margin-top:30px">Concept previews are design samples built from public business information to show what a site for each industry can look like. Those businesses are not necessarily RGWebD clients.</p></div></section>
<section class="sec" id="live"><div class="wrap">{sec_h("Live client sites","Up and running <span class=gt>on their own domains.</span>","Websites built for paying clients. Tap any card to open the live site.")}<div class="lgrid">{"".join(ccard(c) for c in CL)}</div></div></section>
{cta_band("Don't see your trade? <span class=gt>Get a free preview anyway.</span>","Every business gets its own custom build. Send your link and see yours.","YOURS")}'''
    ld=[crumbs_ld([("Home",""),("Work","work/")]),{"@type":"CollectionPage","name":"RGWebD work: concept previews and live client sites","url":BASE+"work/","hasPart":[{"@type":"CreativeWork","name":c["biz"]+" website","url":c["demo"]} for c in CL]}]
    page("work/","Website Examples by Industry: 40 Concept Previews + Live Client Sites | RGWebD","Browse website examples for 40 local industries, from roofers and HVAC to restaurants and law firms, plus live client sites built by RGWebD in Orange Park, FL.",body,"work/",ld)

def pricing():
    body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Pricing</span></nav>
<span class="kick">Flat-rate pricing</span><h1>Start at $300. <span class="gt">Own it forever.</span></h1><p class="lead">Know the price before work begins. Start at any rung, upgrade anytime, and only pay once your domain goes live.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">
<div class="bigoffer" data-r><div><span class="kick">Most businesses start here</span><h2>The $300 Starter Website</h2><p class="lead">A clean, professional single-page website that gives your business a credible place online, with your branding, services, tap-to-call and a lead form. Mobile responsive, fast to launch and yours to own.</p><div class="ctas">{btn_prev("pr xl")}{btn_text("gh xl")}</div></div><div class="num gt" aria-hidden="true">$300</div></div>
{pkg_cards()}{promise()}</div></section>
<section class="sec" id="custom" style="padding-top:20px"><div class="wrap"><div class="two">
<div data-r><span class="kick">Custom websites · Call for pricing</span><h2>Booking, payments, portals and integrations.</h2></div>
<div data-r><p class="lead">For customer-facing websites that need features beyond the $300 Get Online and $500 Get Found scopes. Features and integrations are planned around your business after a strategy call, not automatically included.</p><p>Can include online booking, checkout and deposits, e-commerce, customer portals, protected accounts, advanced forms, custom content systems, and CRM, calendar, email, SMS, or third-party integrations.</p><p class="note">Third-party software, processing, messaging, and usage fees are separate when applicable.</p><div class="ctas">{btn_call()}{btn_text()}</div></div></div></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="two">
<div data-r><span class="kick">Authority launch week</span><h2>One week of content activation.</h2><p class="lead">Included with the $1,000 Authority + Content Activation package.</p></div>
<div data-r><ul class="checks"><li><span><b>3 Google Business + 3 Facebook + 3 Instagram posts.</b> Nine total platform placements from three strong core campaigns, such as a service spotlight, trust story or customer FAQ.</span></li><li><span><b>One account per platform.</b> One Google Business Profile, one Facebook Business Page and one Instagram Business Account. Additional brands, locations or accounts are quoted separately.</span></li><li><span><b>Photos and visuals.</b> Client-supplied photos are used when available. RGWebD may create or source appropriate supporting graphics where needed.</span></li><li><span><b>One launch week, not ongoing posting.</b> Continued posting is available through an optional <a href="@/grow/#plans">monthly plan</a>.</span></li></ul></div></div></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap">{sec_h("Questions","Pricing, straight up.","",True)}{faq_html(FAQ)}</div></section>
{cta_band("Pick a rung. <span class=gt>See it before you pay.</span>","Not sure where to start? First conversation is free, and Reese will point you to the right rung without overselling.","$300")}'''
    ld=[crumbs_ld([("Home",""),("Pricing","pricing/")]),faq_ld(FAQ),{"@type":"OfferCatalog","name":"RGWebD website packages","itemListElement":[{"@type":"Offer","name":p["name"],"description":p["blurb"],"price":str(p["price"]),"priceCurrency":"USD"} for p in PACKAGES]}]
    page("pricing/","Website Pricing: $300, $500, $700 & $1,000 Flat Rate | RGWebD","Flat-rate website packages from RGWebD: $300 Starter Website, $500 AI SEO + AEO Website, $700 Online Presence and $1,000 Authority + Content Activation. Free preview, pay when live.",body,"pricing/",ld)

def tier_cards(T):
    o=[]
    for i,(n,setup,mo,tag,items) in enumerate(T):
        o.append(f'<div class="pc{" hl" if i==1 else ""}" data-r style="--dl:{i*.08}s">{"<span class=fl>Most popular</span>" if i==1 and "LeadFlow" in n else ""}<span class="rg">{E(n)}</span><div class="amt" style="font-size:clamp(34px,3.4vw,44px)">{E(setup)}</div><p style="margin:0 0 10px;color:var(--tx);font-weight:700">{E(mo)}</p><p>{E(tag)}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></div>')
    return '<div class="tier">'+"".join(o)+'</div>'

def grow():
    plans=[]
    for i,p in enumerate(PLANS):
        plans.append(f'<div class="pc{" hl" if p.get("pop") else ""}" data-r style="--dl:{i*.08}s">{"<span class=fl>Most popular</span>" if p.get("pop") else ""}<span class="rg">{p["name"]}</span><div class="amt">${p["price"]}<small>/month</small></div><p>{E(p["tag"])}</p><ul>{"".join(f"<li>{E(x)}</li>" for x in p["items"])}</ul><a class="btn {"pr" if p.get("pop") else "gh"}" href="tel:{TEL}">Talk about {p["name"]}</a></div>')
    sub = "".join(f'<a class="chip" href="#{a}">{t}</a>' for a,t in [("plans","Monthly plans"),("ads","Ads management"),("maps","Maps SEO"),("leadflow","LeadFlow"),("concierge","AI Concierge"),("hub","Business Hub")])
    body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Grow</span></nav>
<span class="kick">After launch · Always optional</span><h1>Launched? <span class="gt">Keep growing.</span></h1><p class="lead">Monthly Google Maps, reviews, search ads and content, plus automation tools that follow up with leads and run the back office. None of it is required to own your website.</p><div class="subnav">{sub}</div></div></section>
<div class="wrap">
<section class="svc" id="plans">{sec_h("Monthly growth plans","Ongoing local growth.","Monthly Google Maps, reviews, search ads and content that keep your business moving.")}<div class="tier">{"".join(plans)}</div>
<p class="callout"><b>Larger accounts:</b> Custom Portfolio Growth. Multiple companies and larger accounts are quoted separately, with consolidated reporting and management. Your billing schedule, scope and cancellation terms are reviewed clearly with you before work begins.</p></section>
<section class="svc" id="ads">{sec_h("Paid growth · Ads management","Turn clicks into calls.","Fast landing pages, real tracking and Google Search ads built to turn clicks into calls.")}
<div class="tier"><div class="pc" data-r><span class="rg">Ad Landing Page &amp; Tracking</span><div class="amt">$750<small>one time</small></div><ul><li>Fast, mobile-first landing page for your ads</li><li>Tap-to-call button and short quote form</li><li>Google Tag Manager, Google Ads and Meta Pixel conversion setup</li><li>Call and form tracking so you see which clicks become leads</li><li>Works with your current ad campaigns</li></ul></div>
<div class="pc hl" data-r style="--dl:.08s"><span class="fl">Best value</span><span class="rg">Local Inbound Ads</span><div class="amt">$599<small>/month</small></div><ul><li>Google Search Ads management up to $2,500/mo ad spend</li><li>High-intent phrase and exact match keywords</li><li>Search Partners and Display Network turned off</li><li>Weekly search-term review and negative keywords</li><li>Monthly report: spend, clicks, cost per lead, calls and forms</li></ul></div>
<div class="pc" data-r style="--dl:.16s"><span class="rg">Multi-Location &amp; Scale</span><div class="amt" style="font-size:44px">Call for pricing</div><ul><li>For higher ad budgets or multiple locations</li><li>Strategy built around your account</li><li>Same transparent reporting</li></ul></div></div>
<p class="callout"><b>Ad spend is separate.</b> Ad spend is paid separately to Google and is not included in management fees.</p></section>
<section class="svc" id="maps">{sec_h("Google Maps SEO · Apple Maps SEO · Local SEO","Get found on the map.","Your Google Business Profile and Apple Business Connect listing, created or audited and optimized, with accurate name, address, phone and hours across Google, Apple, Bing, Yelp and Facebook. Existing profiles are corrected and optimized, never duplicated.")}
<div class="two"><div data-r><ul class="checks"><li><span><b>Google Business Profile</b> creation or audit / optimization</span></li><li><span><b>Apple Business Connect</b> creation or audit / optimization</span></li><li><span><b>NAP, hours and business info cleanup</b> so every listing matches</span></li><li><span><b>Local SEO + AEO</b>: titles, schema, FAQ and voice-search-friendly content</span></li></ul></div>
<div data-r><p class="lead">Maps work is built into the <a href="@/pricing/">$700 Online Presence</a> and <a href="@/pricing/">$1,000 Authority</a> packages, and kept up month to month with <a href="#plans">Presence Care</a>.</p><p class="note">Search engines and AI assistants choose their own results. SEO helps make your business clearer and easier to discover, but can't guarantee rankings.</p><div class="ctas">{btn_call()}{btn_text()}</div></div></div></section>
<section class="svc" id="leadflow">{sec_h("RG LeadFlow Automation","Follow up faster. Keep leads from going cold.","Turn more inquiries into real customers with automated follow-up, reminders and tracking. Capture. Respond. Nurture. Book. Grow.")}{tier_cards(LEADFLOW)}<p class="callout">Messaging and usage fees may apply depending on volume.</p></section>
<section class="svc" id="concierge">{sec_h("RG AI Concierge","Leads answered all day, all night.","Website chatbots and AI lead handling that keep talking after hours. Capture. Qualify. Book. Best paired with LeadFlow Automation, RG Business Hub, paid ads and strong landing pages.")}{tier_cards(CONCIERGE)}</section>
<section class="svc" id="hub">{sec_h("RG Business Hub","Custom tools that run the business, not just the website.","Customers. Estimates. Invoices. Jobs. Payment tracking. One simple dashboard, built around how your company actually works.")}
<div class="promise" style="margin:0 0 26px;grid-template-columns:repeat(2,minmax(0,1fr));max-width:640px"><div data-r><b>$750+</b>With a website package</div><div data-r><b>$1,500+</b>Standalone system</div></div>
<div class="hub">{"".join(f'<div data-r><b>{E(a)}</b><p>{E(b)}</p></div>' for a,b in HUB_CORE)}</div>
<p style="margin-top:26px;font-weight:700">Custom upgrades, quoted separately:</p><div class="tags2">{"".join(f"<span>{E(x)}</span>" for x in HUB_UP)}</div>
<p class="callout">Already using QuickBooks or another system? We design around what you have. Integrations are quoted separately. Multi-company systems are custom portfolio proposals.</p></section>
</div>
{cta_band("Build it once. <span class=gt>Grow it continuously.</span>","First conversation is free. Call or text Reese about any plan or tool.","GROW")}'''
    svcs=[("Monthly local growth plans","Presence Care $299/mo, Local Inbound Ads $599/mo, Authority Growth $999/mo"),("Google Ads management","Ad landing page & tracking $750 one time; ads management from $599/mo"),("Google Maps SEO",""),("Apple Maps SEO",""),("RG LeadFlow Automation","From $500 setup + $149/month"),("RG AI Concierge","From $500 setup + $149/month"),("RG Business Hub","$750+ with a website package, $1,500+ standalone")]
    ld=[crumbs_ld([("Home",""),("Grow","grow/")])]+[{"@type":"Service","name":n,"description":d or n,"provider":{"@id":BASE+"#org"},"areaServed":"Northeast Florida"} for n,d in svcs]
    page("grow/","Monthly SEO Plans, Ads, LeadFlow, AI Concierge & Business Hub | RGWebD","Optional growth after launch: Presence Care $299/mo, Local Inbound Ads $599/mo, Authority Growth $999/mo, Google & Apple Maps SEO, LeadFlow Automation, AI Concierge and RG Business Hub.",body,"grow/",ld)

def areas():
    body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Service areas</span></nav>
<span class="kick">Where we work</span><h1>Remote nationwide. <span class="gt">Locally focused.</span></h1><p class="lead">Based in Orange Park, with dedicated local coverage across Clay, Duval and St. Johns counties and Northeast Florida.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="areas">{"".join(f'<div data-r style="--dl:{(i%6)*.05}s">{E(a)}<span>FL</span></div>' for i,a in enumerate(AREAS))}</div>
<p class="callout" style="margin-top:34px">Outside Northeast Florida? RGWebD works remotely with businesses nationwide, including live client sites in Arizona and Central Florida.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("Websites by industry","Local sites for every trade.")}<div class="more">{"".join(f'<a href="@/{r["page"]}/">{E(r["aud"])}</a>' for r in sorted(rows,key=lambda r:r["aud"]))}</div></div></section>
{cta_band("Local business in <span class=gt>Northeast Florida?</span>","Reese is in Orange Park and answers 24/7. Send your link for a free preview.","904")}'''
    page("service-areas/","Web Design Service Areas: Orange Park, Jacksonville & Northeast Florida | RGWebD","RGWebD builds websites and does local SEO for businesses in Orange Park, Jacksonville, Jacksonville Beach, St. Augustine, Fleming Island, Middleburg, Ponte Vedra and more.",body,"service-areas/",[crumbs_ld([("Home",""),("Service areas","service-areas/")])])

def contact():
    body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Contact</span></nav>
<span class="kick">Let's get you ranked</span><h1>Get your <span class="gt">free preview.</span></h1><p class="lead">First conversation is free. Call, text or send your link. Reese gets back to everyone the same day.</p></div></section>
<section class="sec" id="preview" style="padding-top:10px"><div class="wrap"><div class="fwrap">
<div class="cinfo" data-r><a href="tel:{TEL}"><small>Call · open 24/7</small><b>{PHONE}</b></a><a href="{SMS}"><small>Text</small><b>Text Reese</b></a><a href="mailto:{EMAIL}"><small>Email</small><b>{EMAIL}</b></a>
<div><small>Location</small><b>{LEGAL}</b><br><span style="color:var(--mu)">{STREET}, {CITY}, {REGION} {ZIP}<br>Serving Clay, Duval &amp; St. Johns counties</span></div>
<a href="{IG}" target="_blank" rel="noopener"><small>Instagram</small><b>@rgwebd</b></a></div>
<div data-r><h2 style="font-size:clamp(28px,3vw,40px)">Request a free website preview</h2><p style="color:var(--mu)">Business name and your Google or Facebook link, plus how to reach you.</p>{preview_form("contact")}</div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{faq_html(FAQ[1:4])}</div></section>'''
    page("contact/","Contact RGWebD: Free Website Preview | (904) 539-1244 | Orange Park, FL","Request a free website preview from RGWebD. Call or text (904) 539-1244, open 24/7, or email rgwebd@gmail.com. Orange Park, FL 32073.",body,"contact/",[crumbs_ld([("Home",""),("Contact","contact/")]),faq_ld(FAQ[1:4])])
