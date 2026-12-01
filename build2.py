FAQ = [
 ("How much does a website cost?","Our Starter Website is $300 flat rate and provides a professional single-page website. Our AI SEO + AEO Website is $500 flat rate and adds words and structure designed to help search engines and answer engines understand your business. Websites are yours to own, and ongoing growth services are optional."),
 ("Can I see a website preview before paying?","Yes. RGWebD offers a free website preview, with payment due only when your domain goes live."),
 ("What's included in the free website preview?","You see a live preview before you pay. You only pay when you approve the work and are ready for your domain to go live."),
 ("Do I own the website forever?","Yes. Once your domain goes live, the website is yours. There is no lease-back model, code lock-in, or required monthly management plan."),
 ("Do I have to buy a monthly plan?","No. Monthly plans are optional and separate from the flat-rate foundation package: Presence Care $299/mo, Local Inbound Ads $599/mo, or Authority Growth $999/mo."),
 ("What is the best package to start with?","Start at the rung that matches your current foundation. Get Online is a professional website. Get Found adds SEO and AEO. Get Visible adds five core business profiles. Build Authority adds deeper citations and one week of content activation. Every higher rung includes the work below it."),
 ("Does the $1,000 package include ongoing social media management?","No. It includes one launch week: three Google Business posts, three Facebook posts, and three Instagram posts, nine total platform placements. Continued posting is optional through a monthly plan."),
 ("Can SEO or AEO guarantee an AI recommendation?","No. Search engines and AI assistants choose their own results and sources. SEO and answer-engine optimization help make your business information clearer and easier to discover, but cannot guarantee rankings, citations or recommendations."),
 ("Which areas do you serve?","RGWebD works remotely with businesses nationwide. Dedicated local service-area coverage is focused on Orange Park, Jacksonville, Clay County, Duval County, St. Johns County, and Northeast Florida."),
]
def faq_html(items): return '<div class="faq">'+"".join(f'<details data-r><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in items)+'</div>'
def faq_ld(items): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

def deploy_term():
    return '''<div class="term" data-r><div class="tb"><i></i><span class="url">rgwebd.github.io/your-business-preview</span></div><pre><span class="m"># your website, start to finish</span>
<span class="c">$</span> rgwebd preview --business "Your Business"
  reading your Google / Facebook profile…
<span class="ok" data-s="1">✓ free preview built · $0 so far</span>

<span class="c">$</span> rgwebd review
  you click around on your phone, ask for changes…
<span class="ok" data-s="2">✓ approved by you</span>

<span class="c">$</span> rgwebd launch --domain yourbusiness.com
  connecting domain · tap-to-call · lead form…
<span class="ok" data-s="3">✓ LIVE · you pay now · you own it</span></pre></div>'''

def steps_html():
    S=[("1","Free preview","Send your business name and your Google or Facebook link. Reese builds a real preview of your site, free."),("2","You approve","Look it over on your phone, ask for changes and decide. No deposit, no pressure."),("3","Go live, then pay","Your domain goes live, you pay the flat rate and the site is yours. No monthly fees required.")]
    return '<ol class="steps">'+"".join(f'<li data-r style="--dl:{i*.1}s"><span class="n">{n}</span><div><h3>{t}</h3><p>{p}</p></div></li>' for i,(n,t,p) in enumerate(S))+'</ol>'

def promise():
    return '<div class="promise"><div data-r><b>Free preview</b>See your site before you spend a dollar.</div><div data-r style="--dl:.06s"><b>Pay when it\'s live</b>Payment is due only when your domain goes live.</div><div data-r style="--dl:.12s"><b>You own it</b>No lease-back, no code lock-in.</div><div data-r style="--dl:.18s"><b>No monthly fees required</b>Growth plans are optional, always.</div></div>'

def home():
    import random
    random.seed(7)
    a = rows[:]; random.shuffle(a)
    r1 = a[:20]; r2 = a[20:]
    cl = CL[:]
    # weave live client phones into the strip
    for i,c in enumerate(cl[:5]): r1.insert(2+i*4, dict(c, live=True))
    for i,c in enumerate(cl[5:]): r2.insert(1+i*5, dict(c, live=True))
    def strip_row(lst, first=False):
        items = "".join(phone(x, lazy=not(first and j<6), live=x.get("live",False)) for j,x in enumerate(lst))
        dup = "".join(phone(x, live=x.get("live",False)) for x in lst).replace('<a class="ph"','<a class="ph" tabindex="-1" aria-hidden="true"')
        return items + dup
    inds = sorted(rows, key=lambda r: r["ind"])
    opts = "".join(f'<option value="{r["k"]}"{" selected" if r["k"]=="roofing" else ""}>{E(r["ind"])}</option>' for r in inds)
    inddata = json.dumps({r["k"]:{"ind":r["ind"],"aud":r["aud"],"biz":r["biz"],"city":r["city"],"pitch":r["pitch"],"page":"@/"+r["page"]+"/","demo":r["demo"],"m":"@/assets/work/"+r["k"]+"-m.webp","d":"@/assets/work/"+r["k"]+"-d.webp"} for r in rows})
    first = [r for r in rows if r["k"]=="roofing"][0]
    featured = [r for r in rows if r["k"] in ("roofing","hvac","mobile-mechanic","barbershop","wedding-venue","law-firm")]
    band = "".join(f'<span class="it">{t}</span>' for t in ["Free website preview","Pay only when it's live","Websites you own","No monthly fees required","Flat rate from $300","Google & Apple Maps SEO","Open 24/7","Orange Park, FL"])
    body = f'''<section class="hero"><canvas class="stars" aria-hidden="true"></canvas><div class="wrap">
<span class="pill"><span class="dot"></span>Web design &amp; local SEO<span class="pl2">&nbsp;·&nbsp;Orange Park, FL</span></span>
<h1><span class="ln">$300 website <span class="gt">you own.</span></span><span class="ln ln2">Free preview. <span class="nw">Pay when <em class="gt2">it's live.</em></span></span></h1>
<p class="lead">RGWebD builds fast, custom websites for local businesses.<span class="l2"> Send your Google or Facebook link and see your new site before you pay a cent.</span></p>
<div class="ctas">{btn_prev("pr xl")}<a class="btn gh xl" href="@/work/">Find your industry</a></div>
</div>
<div class="strip" role="region" aria-label="Real websites built by RGWebD, scrolling"><div class="tilt"><div class="row" style="--d:110s">{strip_row(r1, True)}</div><div class="row rev" style="--d:130s">{strip_row(r2)}</div></div></div><div class="hstats" aria-label="At a glance"><span><b>{len(rows)}</b>industries previewed</span><span><b>{len(CL)}</b>live client sites</span><span><b>$0</b>until it's live</span><span><b>24/7</b>call or text</span></div></section>
<div class="band" aria-hidden="true"><div class="row">{band}{band}</div></div>

<section class="sec" id="find"><div class="wrap"><div class="finder">
<div data-r><span class="kick">Find your industry</span><h2>Try a site built for a business <span class="gt">like yours.</span></h2><p class="lead">Pick your trade and the real demo loads right here. Scroll it, tap it, click around. It's a live website, not a picture.</p>
<div class="fbox"><label for="finder">What kind of business do you run?</label><div class="sel"><select id="finder">{opts}</select></div>
<div class="chips" style="margin-top:16px">{"".join(f'<button type="button" class="chip" data-pick="{r["k"]}" aria-pressed="{str(r["k"]=="roofing").lower()}">{E(r["ind"])}</button>' for r in featured)}<a class="chip" href="@/work/">All {len(rows)} →</a></div>
<div class="fres" id="fres" aria-live="polite"><span class="tag cp">Concept preview</span><h3 id="fres-h">Websites for {E(first["aud"])}</h3><p id="fres-p">{E(first["pitch"])}</p><p class="fres-b" id="fres-b">Demo: <b>{E(first["biz"])}</b>, {E(first["city"])}</p>
<div class="ctas"><a class="btn pr sm" id="fres-page" href="@/{first["page"]}/">See the {E(first["ind"].lower())} page</a><button class="btn gh sm" type="button" id="fres-expand">⤢ Open live demo</button></div></div></div></div>
<div class="fwin" data-r>{lw(first["demo"], first["k"], first["biz"], mode="phone", cls="lw-fin")}</div>
<script type="application/json" id="inddata">{inddata}</script></div></div></section>

<section class="sec" style="padding-top:20px"><div class="wrap"><div class="launch">
<div>{sec_h("How it works","Preview. Approve. <span class=gt>Go live.</span>","You never pay blind. Reese builds a free preview first, and you only pay once your domain is live.")}{steps_html()}</div>
{deploy_term()}</div></div></section>

<section class="sec" id="pricing"><div class="wrap">{sec_h("Pricing","Start at $300. <span class=gt>Upgrade anytime.</span>","Four flat-rate packages. Every higher rung includes the work below it. Monthly growth is optional.",True)}
{pkg_cards(lite=True)}{promise()}
<div class="ctas" style="justify-content:center;margin-top:34px"><a class="btn gh" href="@/pricing/">Compare everything in each package</a><a class="btn gh" href="@/grow/">Monthly plans &amp; add-ons →</a></div></div></section>

<section class="sec" id="live" style="padding-top:30px"><div class="wrap">{sec_h("Live client sites","Real businesses. <span class=gt>Live domains.</span>","Paying clients whose sites are up and running today. Tap any card to open the site.")}
<div class="lgrid">{"".join(ccard(c) for c in CL[:6])}</div><div class="ctas" style="margin-top:30px"><a class="btn gh" href="@/work/">See all work</a></div></div></section>

<section class="sec" id="preview"><div class="wrap"><div class="fwrap">
<div data-r><span class="kick">Free website preview</span><h2>Two things and <span class="gt">you're on the list.</span></h2><p class="lead">Your business name and your Google or Facebook link. That's all Reese needs to start building your preview.</p>
<ul class="checks"><li><span><b>No deposit.</b> Payment is due only when your domain goes live.</span></li><li><span><b>Built from your real info.</b> Your services, photos and details from your profile.</span></li><li><span><b>Yours to keep.</b> Once it's live, the website is yours.</span></li></ul></div>
<div data-r>{preview_form("home")}</div></div></div></section>

<section class="sec" style="padding-top:20px"><div class="wrap">{sec_h("FAQ","Straight answers.","",True)}{faq_html(FAQ[:6])}</div></section>
{cta_band("Ready to see yours <span class=gt>go live?</span>","First conversation is free. Call, text or send your link, any time of day.")}'''
    page("", "Web Design & Local SEO in Orange Park, FL | $300 Websites You Own | RGWebD",
         "RGWebD builds $300 flat-rate websites you own for local businesses in Orange Park, Jacksonville and Northeast Florida. Free preview, pay only when your domain goes live.",
         body, "", [faq_ld(FAQ[:6])], boot=True, depth=0)
