import csv, json, os, re, shutil, html
from data import *
from industries import IND
OUT = "docs"
CSV = "/home/box/agent-data/agents/69eac39a-da00-4a8c-9e8b-d85f8b78b17f/attachments/af6b516eabc1f4de67c17eea74516255e99e9249acdfbb7b1211979822fae158.csv"
DEAD = set()  # demo URLs that failed the curl check (none on 2026-11-30)
DROP = {"home-repair"}  # Phoenix Delta removed per Reese 2026-12-01 (no runner-up in CSV)
OVR = {  # demo swaps per Reese 2026-12-01 (name/city from each demo's own JSON-LD)
 "dental": ("McAlpin Dental Group","Orange Park, FL","https://rgwebd.github.io/mcalpindental-demo/"),
 "auto-repair": ("Gary's Car Craft","Orange Park, FL","https://rgwebd.github.io/garyscarcraft/"),
 "auto-body-and-paint": ("Mario's Collision Center","Augusta, GA","https://rgwebd.github.io/marios-collision-center/"),
 "restaurant": ("Marker 32","Jacksonville, FL","https://rgwebd.github.io/marker32/"),
}
E = html.escape
rows = []
for r in csv.DictReader(open(CSV)):
    if r["demo_url"] in DEAD: continue
    k = r["mobile_png"].split("/")[-2]
    if k in DROP: continue
    if k in OVR: r["business"], r["city"], r["demo_url"] = OVR[k]
    pg, aud, gi, pitch, needs = IND[k]
    rows.append(dict(k=k, ind=r["industry"], biz=r["business"], city=r["city"], demo=r["demo_url"], page=pg, aud=aud, grp=GROUPS[gi], gi=gi, pitch=pitch, needs=needs))

ICON = {
 "phone":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "msg":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 "spark":'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.2 6.6L21 11l-6.8 2.4L12 20l-2.2-6.6L3 11l6.8-2.4z"/></svg>',
 "mail":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 "search":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
}
SMS = f"sms:{TEL}"
NAV = [("work/","Work"),("pricing/","Pricing"),("free-audit/","Free audit"),("grow/","Grow"),("service-areas/","Areas"),("contact/","Contact")]

def btn_call(cls="gh"): return f'<a class="btn {cls}" href="tel:{TEL}">{ICON["phone"]}Call {PHONE}</a>'
def btn_text(cls="gh", label="Text me"): return f'<a class="btn {cls}" href="{SMS}">{ICON["msg"]}{label}</a>'
def btn_prev(cls="pr", label="Get my free preview"): return f'<a class="btn {cls}" href="@/contact/#preview">{ICON["spark"]}{label}</a>'

def header(active):
    nav = "".join(f'<a href="@/{h}"{" aria-current=page" if active==h else ""}>{t}</a>' for h,t in NAV)
    mnav = "".join(f'<a href="@/{h}">{t}</a>' for h,t in [("","Home")]+NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap"><a class="logo" href="@/" aria-label="RGWebD home"><img src="@/assets/logo-72.png" alt="" width="36" height="36"><span>RG Web<b>D</b></span></a>
<nav class="nav" aria-label="Main">{nav}</nav><div class="ctas"><a class="btn gh sm" href="{SMS}">{ICON["msg"]}Text</a><a class="btn pr sm" href="@/contact/#preview">Free preview</a></div>
<button class="mbtn" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></header>
<nav id="mnav" class="mnav" hidden aria-label="Mobile">{mnav}<div class="ctas">{btn_prev()}{btn_call()}{btn_text()}</div></nav>'''

def footer():
    inds = sorted(rows, key=lambda r: r["aud"])
    return f'''<footer class="foot"><div class="wrap"><div class="g">
<div><a class="logo" href="@/"><img src="@/assets/logo-72.png" alt="" width="36" height="36" loading="lazy"><span>RG Web<b>D</b></span></a><p style="margin-top:16px">Web design and local SEO from Orange Park, FL. Flat-rate websites you own from $300. Free preview, pay when it's live.</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="{SMS}">Text me</a> · <a href="mailto:{EMAIL}">{EMAIL}</a><br>Open 24/7 · Every day<br>{CITY}, {REGION} {ZIP}</p></div>
<div><h4>Build</h4><ul><li><a href="@/pricing/">Website packages $300+</a></li><li><a href="@/pricing/#custom">Custom websites</a></li><li><a href="@/work/">Website examples</a></li><li><a href="@/free-audit/">Free website audit</a></li><li><a href="@/contact/#preview">Free preview</a></li></ul></div>
<div><h4>Grow</h4><ul><li><a href="@/grow/#plans">Monthly plans from $299/mo</a></li><li><a href="@/grow/#ads">Ads management</a></li><li><a href="@/grow/#maps">Google &amp; Apple Maps SEO</a></li><li><a href="@/grow/#leadflow">LeadFlow Automation</a></li><li><a href="@/grow/#concierge">AI Concierge</a></li><li><a href="@/grow/#hub">RG Business Hub</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="@/audit/ai-search-visibility/">Show up in AI search</a></li><li><a href="@/service-areas/">Service areas</a></li><li><a href="@/contact/">Contact</a></li><li><a href="{IG}" rel="noopener" target="_blank">Instagram @rgwebd</a></li><li><a href="{FB}" rel="noopener" target="_blank">Facebook</a></li><li><a href="{YELP}" rel="noopener" target="_blank">Yelp</a></li></ul></div>
<div><h4>Websites for…</h4><ul>{"".join(f'<li><a href="@/{r["page"]}/">{E(r["aud"])}</a></li>' for r in inds[:9])}<li><a href="@/work/">All {len(rows)} industries →</a></li></ul></div>
</div><div class="reg"><span>© 2026 RGWebD · Reese Gets You Ranked · RGWebD operates as {LEGAL}, an active Florida LLC · Document #{DOC} · <a href="{SUNBIZ}" rel="noopener" target="_blank">Verify on Sunbiz</a></span><span class="egg" aria-hidden="true">psst: type “live”</span></div></div></footer>
<div class="mbar" aria-label="Quick contact"><a class="btn gh" href="tel:{TEL}">{ICON["phone"]}Call</a><a class="btn gh" href="{SMS}">{ICON["msg"]}Text</a><a class="btn pr" href="@/contact/#preview">Free preview</a></div>'''

ORG = {"@type":"ProfessionalService","@id":BASE+"#org","name":"RGWebD","alternateName":"RG Web D","legalName":LEGAL,"url":BASE,"logo":BASE+"assets/logo-512.png","image":BASE+"assets/og.png","telephone":"+1-904-539-1244","email":EMAIL,
 "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}],
 "areaServed":[{"@type":"City","name":a+", FL"} for a in AREAS],"sameAs":[IG,FB,YELP],"priceRange":"$300–$1,000",
 "founder":{"@type":"Person","name":"Reese Gibbs"},
 "makesOffer":[{"@type":"Offer","name":p["name"],"price":str(p["price"]),"priceCurrency":"USD","itemOffered":{"@type":"Service","name":p["name"]}} for p in PACKAGES]}

def crumbs_ld(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}

def page(path, title, desc, body, active="", ld=None, boot=False, depth=None):
    url = BASE + path
    graph = [ORG] + (ld or [])
    boot_html = f'<div class="boot" hidden aria-hidden="true"><div class="bx"><img src="@/assets/logo-180.png" alt="" width="64" height="64"><div>&gt; rgwebd preview --build</div><div class="bar"><i></i></div><div>&gt; domain connected</div><div class="lv">● LIVE</div></div></div>' if boot else ""
    doc = f'''<!doctype html><html lang="en" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="RGWebD"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}assets/og.png">
<meta name="theme-color" content="#07060e"><link rel="icon" href="@/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="@/assets/favicon-32.png"><link rel="apple-touch-icon" href="@/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=DM+Sans:opsz,wght@9..40,400..700&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="@/assets/styles.css?v=3"><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script></head>
<body>{boot_html}{header(active)}<main id="main">{body}</main>{footer()}{MODAL}<script src="@/assets/script.js?v=3" defer></script></body></html>'''
    d = path.count("/") if depth is None else depth
    pre = "../"*d
    doc = doc.replace('"@/', '"' + (pre or "./")).replace("'@/", "'" + (pre or "./"))
    fp = os.path.join(OUT, path, "index.html") if not path.endswith(".html") else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(doc)
    PAGES.append((path, title))
PAGES = []

def phone(r, lazy=True, cap=True, live=False):
    img = f"@/assets/work/{'client-' if live else ''}{r['k']}-m.webp"
    href = r["demo"]
    c = f'<div class="cap"><b>{E(r["biz"])}</b><span class="i">{E(r["ind"])}</span></div>' if cap else ""
    return f'<a class="ph" href="{href}" target="_blank" rel="noopener" aria-label="{E(r["biz"])} website, opens in a new tab"><div class="fr"><img src="{img}" alt="Phone screenshot of the {E(r["biz"])} website" width="390" height="844"{" loading=lazy decoding=async" if lazy else ""}></div>{c}</a>'

def card(r, live=False):
    pre = "client-" if live else ""
    tag = '<span class="tag live">Live client site</span>' if live else '<span class="tag cp">Concept preview</span>'
    links = (f'<a href="{r["demo"]}" target="_blank" rel="noopener">Visit live ↗</a>' if live else f'<a href="{r["demo"]}" target="_blank" rel="noopener">Open demo ↗</a><a class="u" href="@/{r["page"]}/">Websites for {E(r["aud"].lower())}</a>')
    s = E(f'{r["ind"]} {r["biz"]} {r["city"]} {r.get("aud","")}'.lower())
    data = "" if live else f' data-grp="{r["gi"]}" data-ind="{r["k"]}" data-s="{s}"'
    return f'''<article class="card"{data}><div class="viz"><div class="dk"><i></i><img src="@/assets/work/{pre}{r["k"]}-d.webp" alt="Desktop screenshot of the {E(r["biz"])} website" width="960" height="600" loading="lazy" decoding="async"></div><div class="mb"><img src="@/assets/work/{pre}{r["k"]}-m.webp" alt="" width="390" height="844" loading="lazy" decoding="async"></div>{tag}</div>
<div class="bd"><span class="ind">{E(r["ind"])}</span><h3>{E(r["biz"])}</h3><span class="loc">{E(r["city"])}</span><div class="lk">{links}</div></div></article>'''

CL = [dict(k=k,biz=n,city=c,ind=c,blurb=b,demo=u,dom=dm,embed=(k not in NOEMBED)) for k,n,c,b,u,dm in CLIENTS]
def ccard(c):
    return f'''<article class="card"><div class="viz"><div class="dk"><i></i><img src="@/assets/work/client-{c["k"]}-d.webp" alt="Desktop screenshot of {E(c["biz"])}" width="960" height="600" loading="lazy" decoding="async"></div><div class="mb"><img src="@/assets/work/client-{c["k"]}-m.webp" alt="" width="390" height="844" loading="lazy" decoding="async"></div><span class="tag live">Live client site</span></div>
<div class="bd"><span class="ind">{E(c["city"])}</span><h3>{E(c["biz"])}</h3><span class="loc">{E(c["blurb"])}</span><div class="lk"><a href="{c["demo"]}" target="_blank" rel="noopener">{E(c["dom"])} ↗</a></div></div></article>'''

def sec_h(kick, title, lead="", c=False):
    return f'<div class="sh{" c" if c else ""}" data-r><span class="kick">{kick}</span><h2>{title}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'

def cta_band(title, sub, ghost="LIVE"):
    return f'<section class="sec" style="padding-top:20px"><div class="wrap"><div class="ctab" data-r><span class="ghost" aria-hidden="true">{ghost}</span><span class="kick">Free preview · Pay when it\'s live</span><h2>{title}</h2><p class="lead">{sub}</p><div class="ctas">{btn_prev("pr xl")}{btn_call("gh xl")}{btn_text("gh xl")}</div></div></div></section>'

def pkg_cards(lite=False):
    out=[]
    for i,p in enumerate(PACKAGES):
        hl = i==0
        lis = "".join(f"<li>{E(x)}</li>" for x in p["items"])
        out.append(f'''<div class="pc{" hl" if hl else ""}" data-r style="--dl:{i*.08}s">{'<span class="fl">Start here</span>' if hl else ''}<span class="rg">{p["rung"]}</span><div class="amt">${p["price"]:,}<small>flat rate</small></div><h3>{p["name"]}</h3><p>{E(p["blurb"])}</p><ul>{lis}</ul><a class="btn {"pr" if hl else "gh"}" href="@/contact/#preview">{"Get my free preview" if hl else "Start with " + p["rung"]}</a></div>''')
    return f'<div class="pk{" lite" if lite else ""}">{"".join(out)}</div>'

def preview_form(fid="preview", audit=False):
    L = ("Website or Google link <span>(your site, or your Google profile if you don't have one)</span>","Paste your website or Google Maps link","Text my audit request","Free website audit request") if audit else ("Google or Facebook link <span>(your business profile or page)</span>","Paste your Google Maps or Facebook link","Text my request to Reese","Free website preview request")
    return f'''<form class="fin pvf" id="{fid}-form" novalidate aria-describedby="{fid}-note" data-subj="{L[3]}">
<div class="f"><label for="{fid}-biz">Business name</label><input id="{fid}-biz" name="biz" autocomplete="organization" required placeholder="e.g. Joe's Roofing"></div>
<div class="f"><label for="{fid}-link">{L[0]}</label><input id="{fid}-link" name="link" type="text" inputmode="url" required placeholder="{L[1]}"></div>
<div class="row2"><div class="f"><label for="{fid}-name">Your name</label><input id="{fid}-name" name="name" autocomplete="name" required></div>
<div class="f"><label for="{fid}-phone">Your phone</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" required placeholder="(904) 555-0123"></div></div>
<p class="err" role="alert" aria-live="assertive"></p>
<div class="acts"><button class="btn pr" type="submit">{ICON["msg"]}{L[2]}</button><button class="btn gh" type="button" data-mail>{ICON["mail"]}Email it instead</button></div>
<small id="{fid}-note">Tapping a button opens your phone's texting app or your email with everything filled in. Just hit send. Nothing is stored on this site. Rather talk? Call <a href="tel:{TEL}">{PHONE}</a>, open 24/7.</small></form>'''

def host(u): return re.sub(r'^https?://','',u).rstrip('/')
def lw(src, k, title, mode="desktop", mini=False, client=False, cls=""):
    pre = "client-" if client else ""
    bar = "" if mini else f'''<div class="lw-bar"><span class="lw-dots" aria-hidden="true"></span><span class="lw-url" title="{E(src)}">{E(host(src))}</span><div class="lw-tog" role="group" aria-label="Preview size"><button type="button" data-m="desktop" aria-pressed="{str(mode=="desktop").lower()}">Desktop</button><button type="button" data-m="phone" aria-pressed="{str(mode=="phone").lower()}">Phone</button></div><a class="lw-open" href="{src}" target="_blank" rel="noopener">Open full site ↗</a></div>'''
    return f'''<div class="lw {cls}" data-src="{src}" data-title="{E(title)}" data-mode="{mode}"{" data-mini" if mini else ""}>{bar}<div class="lw-stage"><div class="lw-box"><div class="lw-vp"><img class="lw-pd" src="@/assets/work/{pre}{k}-d.webp" alt="" width="960" height="600" loading="lazy" decoding="async"><img class="lw-pm" src="@/assets/work/{pre}{k}-m.webp" alt="" width="390" height="844" loading="lazy" decoding="async">{"" if mini else '<button class="lw-try" type="button">▶ Try it live</button>'}<span class="lw-load" aria-hidden="true">Loading live site…</span></div></div></div></div>'''

def _viz(k, biz):
    return f'<div class="dk"><i></i><img src="@/assets/work/{k}-d.webp" alt="Desktop screenshot of the {E(biz)} website" width="960" height="600" loading="lazy" decoding="async"></div><div class="mb"><img src="@/assets/work/{k}-m.webp" alt="" width="390" height="844" loading="lazy" decoding="async"></div>'
def _mattrs(src, k, biz, tag, page="", aud=""):
    return f'data-modal="{src}" data-k="{k}" data-title="{E(biz)}" data-tag="{tag}"' + (f' data-page="@/{page}/" data-aud="{E(aud)}"' if page else "")

def card(r, live=False):
    s = E(f'{r["ind"]} {r["biz"]} {r["city"]} {r.get("aud","")}'.lower())
    m = _mattrs(r["demo"], r["k"], r["biz"], "cp", r["page"], r["aud"])
    return f'''<article class="card" data-grp="{r["gi"]}" data-ind="{r["k"]}" data-s="{s}"><div class="viz">{_viz(r["k"], r["biz"])}<button class="viz-open" type="button" {m} aria-label="Open the {E(r["biz"])} website live"><span>▶ Try it live</span></button></div>
<div class="bd"><span class="ind">{E(r["ind"])}</span><h3>{E(r["biz"])}</h3><span class="loc">{E(r["city"])}</span><div class="lk"><button class="lkb" type="button" {m}>Open demo ⤢</button><a class="u" href="@/{r["page"]}/">Websites for {E(r["aud"].lower())}</a></div></div></article>'''

def ccard(c):
    k = "client-" + c["k"]
    if c.get("embed"):
        m = _mattrs(c["demo"], k, c["biz"], "live")
        ov = f'<button class="viz-open" type="button" {m} aria-label="Open the {E(c["biz"])} site live"><span>▶ Try it live</span></button>'
        lk = f'<button class="lkb" type="button" {m}>Open site ⤢</button><a class="u" href="{c["demo"]}" target="_blank" rel="noopener">{E(c["dom"])} ↗</a>'
    else:
        ov = ""; lk = f'<a href="{c["demo"]}" target="_blank" rel="noopener">{E(c["dom"])} ↗</a>'
    return f'''<article class="card"><div class="viz">{_viz(k, c["biz"])}{ov}<span class="tag live">Live client site</span></div>
<div class="bd"><span class="ind">{E(c["city"])}</span><h3>{E(c["biz"])}</h3><span class="loc">{E(c["blurb"])}</span><div class="lk">{lk}</div></div></article>'''

MODAL = '''<div class="lwm" id="lwm" role="dialog" aria-modal="true" aria-labelledby="lwm-t" hidden><div class="lwm-in"><div class="lwm-hd"><div><h2 id="lwm-t"></h2></div><div class="lwm-acts"><a class="btn gh sm lwm-page" href="#">See the industry page</a><button class="lwm-x" type="button" aria-label="Close live preview">✕</button></div></div><div class="lwm-body"></div></div></div>'''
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
<div class="strip" role="region" aria-label="Real websites built by RGWebD, scrolling"><div class="tilt"><div class="row" style="--d:110s">{strip_row(r1, True)}</div><div class="row rev" style="--d:130s">{strip_row(r2)}</div></div></div><div class="hstats" aria-label="At a glance"><span><b>{len(rows)}</b>industries previewed</span><span><b>$300</b>flat-rate start</span><span><b>$0</b>until it's live</span><span><b>24/7</b>call or text</span></div></section>
<div class="band" aria-hidden="true"><div class="row">{band}{band}</div></div>

<section class="sec" id="find"><div class="wrap"><div class="finder">
<div data-r><span class="kick">Find your industry</span><h2>Try a site built for a business <span class="gt">like yours.</span></h2><p class="lead">Pick your trade and the real demo loads right here. Scroll it, tap it, click around. It's a live website, not a picture.</p>
<div class="fbox"><label for="finder">What kind of business do you run?</label><div class="sel"><select id="finder">{opts}</select></div>
<div class="chips" style="margin-top:16px">{"".join(f'<button type="button" class="chip" data-pick="{r["k"]}" aria-pressed="{str(r["k"]=="roofing").lower()}">{E(r["ind"])}</button>' for r in featured)}<a class="chip" href="@/work/">All {len(rows)} →</a></div>
<div class="fres" id="fres" aria-live="polite"><h3 id="fres-h">Websites for {E(first["aud"])}</h3><p id="fres-p">{E(first["pitch"])}</p><p class="fres-b" id="fres-b">Demo: <b>{E(first["biz"])}</b>, {E(first["city"])}</p>
<div class="ctas"><a class="btn pr sm" id="fres-page" href="@/{first["page"]}/">See the {E(first["ind"].lower())} page</a><button class="btn gh sm" type="button" id="fres-expand">⤢ Open live demo</button></div></div></div></div>
<div class="fwin" data-r>{lw(first["demo"], first["k"], first["biz"], mode="phone", cls="lw-fin")}</div>
<script type="application/json" id="inddata">{inddata}</script></div></div></section>

<section class="sec" style="padding-top:20px"><div class="wrap"><div class="launch">
<div>{sec_h("How it works","Preview. Approve. <span class=gt>Go live.</span>","You never pay blind. Reese builds a free preview first, and you only pay once your domain is live.")}{steps_html()}</div>
{deploy_term()}</div></div></section>

<section class="sec" id="pricing"><div class="wrap">{sec_h("Pricing","Start at $300. <span class=gt>Upgrade anytime.</span>","Four flat-rate packages. Every higher rung includes the work below it. Monthly growth is optional.",True)}
{pkg_cards(lite=True)}{promise()}
<div class="ctas" style="justify-content:center;margin-top:34px"><a class="btn gh" href="@/pricing/">Compare everything in each package</a><a class="btn gh" href="@/grow/">Monthly plans &amp; add-ons →</a></div></div></section>


{audit_home()}
<section class="sec" id="preview"><div class="wrap"><div class="fwrap">
<div data-r><span class="kick">Free website preview</span><h2>Two things and <span class="gt">you're on the list.</span></h2><p class="lead">Your business name and your Google or Facebook link. That's all Reese needs to start building your preview.</p>
<ul class="checks"><li><span><b>No deposit.</b> Payment is due only when your domain goes live.</span></li><li><span><b>Built from your real info.</b> Your services, photos and details from your profile.</span></li><li><span><b>Yours to keep.</b> Once it's live, the website is yours.</span></li></ul></div>
<div data-r>{preview_form("home")}</div></div></div></section>

<section class="sec" style="padding-top:20px"><div class="wrap">{sec_h("FAQ","Straight answers.","",True)}{faq_html(FAQ[:6])}</div></section>
{cta_band("Ready to see yours <span class=gt>go live?</span>","First conversation is free. Call, text or send your link, any time of day.")}'''
    page("", "Web Design & Local SEO in Orange Park, FL | $300 Websites You Own | RGWebD",
         "RGWebD builds $300 flat-rate websites you own for local businesses in Orange Park, Jacksonville and Northeast Florida. Free preview, pay only when your domain goes live.",
         body, "", [faq_ld(FAQ[:6])], boot=True, depth=0)
def work():
    inds = sorted(rows, key=lambda r: r["ind"])
    chips = '<button class="chip" data-g="all" aria-pressed="true">All</button>' + "".join(f'<button class="chip" data-g="{i}" aria-pressed="false">{E(g)}</button>' for i,g in enumerate(GROUPS))
    opts = '<option value="">Every industry</option>' + "".join(f'<option value="{r["k"]}">{E(r["ind"])}</option>' for r in inds)
    body = f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Work</span></nav>
<span class="kick">Find your industry</span><h1>{len(rows)} industries. <span class="gt">One look at yours.</span></h1><p class="lead">Filter by trade to see a site built for a business like yours, then tap any card to try the real website right here.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap" id="gallery">
<div class="gtools"><div class="chips" role="group" aria-label="Filter by category">{chips}</div>
<div style="display:flex;gap:12px;flex-wrap:wrap;flex:1 1 360px;justify-content:flex-end"><div class="sel" style="flex:1 1 200px;max-width:260px"><label class="sr" for="gi">Industry</label><select id="gi" style="height:48px;font-size:15px;border-radius:999px">{opts}</select></div>
<div class="gsearch"><label class="sr" for="gq">Search</label>{ICON["search"]}<input id="gq" type="search" placeholder="Search a trade or city"></div></div></div>
<p class="gcount" id="gcount" aria-live="polite"></p>
<div class="grid">{"".join(card(r) for r in rows)}</div><p class="empty" id="gempty" hidden>No match yet. Your industry can still get a free preview. <a href="@/contact/#preview">Request yours →</a></p></div></section>
{cta_band("Don't see your trade? <span class=gt>Get a free preview anyway.</span>","Every business gets its own custom build. Send your link and see yours.","YOURS")}'''
    ld=[crumbs_ld([("Home",""),("Work","work/")]),{"@type":"CollectionPage","name":"RGWebD website examples by industry","url":BASE+"work/"}]
    page("work/",f"Website Examples by Industry: {len(rows)} Local Business Websites | RGWebD","Browse website examples for local industries, from roofers and HVAC to restaurants and law firms, built by RGWebD in Orange Park, FL. Try each site live.",body,"work/",ld)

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
<p class="callout" style="margin-top:34px">Outside Northeast Florida? RGWebD works remotely with businesses nationwide.</p></div></section>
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
def industry(r):
    aud=r["aud"]; low=aud.lower()
    sib=[x for x in rows if x["gi"]==r["gi"] and x["k"]!=r["k"]]
    ifaq=[(f"How much does a website for {low} cost?",f"RGWebD's Starter Website is $300 flat rate. The $500 AI SEO + AEO Website adds search-focused copy, schema and FAQ content. You see a free preview first and only pay when your domain goes live."),
          ("Do I own the website?","Yes. Once your domain goes live, the website is yours. There is no lease-back model, code lock-in, or required monthly management plan."),
          ("What do you need to start my free preview?","Your business name and your Google Business Profile or Facebook page link. Reese builds the preview from your real information."),
          ("Do you work outside Orange Park and Jacksonville?","Yes. RGWebD is based in Orange Park, FL, focuses locally on Northeast Florida and works remotely with businesses nationwide.")]
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><a href="@/work/">Work</a><span>/</span><span>{E(aud)}</span></nav>
<div class="iherox"><div class="ihero1"><span class="kick">Websites for {E(low)}</span><h1>Websites for {E(aud)} in <span class="gt">Jacksonville &amp; Orange Park</span></h1><p class="lead">{E(r["pitch"])}</p>
<div class="offer"><span><b>$300</b> flat-rate website</span><span><b>Free</b> preview first</span><span>Pay when it's <b>live</b></span><span><b>You</b> own it</span></div>
<div class="ctas">{btn_prev("pr xl")}{btn_text("gh xl")}</div></div>
<div class="ilive" data-r><div class="ilive-h"><span>Scroll and click: this is the real {E(r["ind"].lower())} demo running right here.</span></div>{lw(r["demo"], r["k"], r["biz"], cls="lw-ind")}</div></div></div></section>
<section class="sec" style="padding-top:30px"><div class="wrap"><div class="two">
<div data-r><span class="kick">The {E(r["ind"].lower())} example</span><h2>{E(r["biz"])}</h2><p class="lead">{E(r["city"])}. A site Reese built to show what a modern {E(r["ind"].lower())} website can look like: custom design, real business info, tap-to-call and a layout that works on any phone.</p>
<div class="ctas"><a class="btn gh" href="{r["demo"]}" target="_blank" rel="noopener">Open full site in a new tab ↗</a></div></div>
<div data-r><h3>What a site for {E(low)} needs</h3><div class="needs n2">{"".join(f'<div><span class="i">0{i+1}</span><p>{E(n)}</p></div>' for i,n in enumerate(r["needs"]))}</div></div></div></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="launch"><div>{sec_h("How it works","Your preview first. <span class=gt>Payment last.</span>")}{steps_html()}</div>
<div data-r><span class="kick">Pick your rung</span>{pkg_cards(lite=True).replace('class="pk lite"','class="pk lite p2"')}<p style="margin-top:18px"><a href="@/pricing/" style="color:var(--co);font-weight:700">Compare everything in each package →</a></p></div></div></div></section>
<section class="sec" id="preview" style="padding-top:20px"><div class="wrap"><div class="fwrap"><div data-r><span class="kick">Free preview for {E(low)}</span><h2>See your site <span class="gt">before you pay.</span></h2><p class="lead">Send your business name and your Google or Facebook link. Reese builds a free preview of your new site, and you only pay when it goes live.</p></div><div data-r>{preview_form("ind")}</div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("FAQ",f"Websites for {E(low)}: quick answers","",True)}{faq_html(ifaq)}</div></section>
{f'<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("Related industries","More in "+E(r["grp"].lower()))}<div class="more">'+"".join(f'<a href="@/{x["page"]}/">{E(x["aud"])}</a>' for x in sib)+'<a href="@/work/">All industries</a></div></div></section>' if sib else ''}
{cta_band(f"Ready for a site that <span class=gt>wins the call?</span>",f"Free preview for {E(low)} in Jacksonville, Orange Park and beyond. Call or text any time.","$300")}'''
    ld=[crumbs_ld([("Home",""),("Work","work/"),(f"Websites for {aud}",r["page"]+"/")]),
        {"@type":"Service","name":f"Website design for {low}","serviceType":"Web design","description":r["pitch"],"provider":{"@id":BASE+"#org"},"areaServed":[{"@type":"City","name":"Jacksonville, FL"},{"@type":"City","name":"Orange Park, FL"}],"audience":{"@type":"BusinessAudience","name":aud},
         "offers":{"@type":"Offer","name":"Starter Website","price":"300","priceCurrency":"USD"}},faq_ld(ifaq)]
    page(r["page"]+"/",f"Websites for {aud} in Jacksonville & Orange Park, FL | $300 | RGWebD",f"Website design for {low} in Jacksonville and Orange Park, FL. $300 flat-rate websites you own, a free preview first, and payment only when your domain goes live.",body,"",ld)

def notfound():
    body=f'''<section class="phero" style="min-height:60vh;display:grid;place-items:center;text-align:center"><div class="wrap"><span class="kick">404</span><h1>This page never <span class="gt">went live.</span></h1><p class="lead" style="margin:0 auto 28px">The link may be old or mistyped. Here's the way back.</p><div class="ctas" style="justify-content:center"><a class="btn pr xl" href="@/">Back to home</a><a class="btn gh xl" href="@/work/">Find your industry</a></div></div></section>'''
    page("404.html","Page not found | RGWebD","This page isn't live. Head back to RGWebD.",body,"",[],depth=0)
    p=os.path.join(OUT,"404.html"); s=open(p).read()
    s=re.sub(r'(href|src)="\./', r'\1="/rgwebdnew1/', s)
    s=re.sub(r'<link rel="canonical"[^>]*>', '<meta name="robots" content="noindex">', s); open(p,"w").write(s)
    PAGES.pop()

def extras():
    urls=[BASE+p for p,_ in PAGES]
    open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc><lastmod>2026-11-30</lastmod></url>" for u in urls)+"</urlset>\n")
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    L=[f"# RGWebD","",f"> RGWebD (RG Web D, \"Reese Gets You Ranked\") is a web design and local SEO business in {CITY}, {REGION} {ZIP}, operated by {LEGAL} (Florida LLC, Document #{DOC}). Founder: Reese Gibbs. Phone/text {PHONE}, email {EMAIL}, open 24/7. Instagram @rgwebd.","",
       "## Offer","- Free website preview; payment due only when the domain goes live.","- Client owns the website. No monthly fees required.",""]
    L+=["## Website packages (flat rate)"]+[f"- {p['rung']}: {p['name']}, ${p['price']:,}. {p['blurb']}" for p in PACKAGES]+["- Custom websites (booking, payments, portals, integrations): call for pricing.",""]
    L+=["## Optional monthly plans"]+[f"- {p['name']}: ${p['price']}/month. {p['tag']}" for p in PLANS]
    L+=["","## Other services","- Ads: Ad Landing Page & Tracking $750 one time; ad spend separate.","- Google Maps SEO, Apple Maps SEO, Local SEO + AEO."]+[f"- {n}: {s} {m}".strip() for n,s,m,_,_ in LEADFLOW+CONCIERGE]+["- RG Business Hub: $750+ with a website package, $1,500+ standalone.",""]
    L+=["## Free website audit",f"- Free, read-only audit with a scored, client-ready report: {BASE}free-audit/"]+[f"- {v[1]}: {BASE}audit/{s}/" for s,v in AUDIT_PAGES.items()]+[""]
    L+=["## Service areas",", ".join(AREAS)+" (FL). Works remotely nationwide.",""]
    L+=["## Pages"]+[f"- [{t}]({BASE+p})" for p,t in PAGES]
    L+=["","## Website examples by industry"]+[f"- {r['ind']}: {r['biz']} — {r['demo']}" for r in rows]
    open(os.path.join(OUT,"llms.txt"),"w").write("\n".join(L)+"\n")
    open(os.path.join(OUT,".nojekyll"),"w").write("")

def assets():
    from PIL import Image
    os.makedirs(os.path.join(OUT,"assets"),exist_ok=True)
    shutil.copy("src/styles.css",os.path.join(OUT,"assets/styles.css")); shutil.copy("src/script.js",os.path.join(OUT,"assets/script.js"))
    shutil.copy("src_old/favicon.ico",os.path.join(OUT,"favicon.ico")); shutil.copy("src_old/apple-touch-icon.png",os.path.join(OUT,"apple-touch-icon.png"))
    im=Image.open("src_old/apple-touch-icon.png").convert("RGBA")
    for s in (72,180,32): im.resize((s,s),Image.LANCZOS).save(os.path.join(OUT,f"assets/logo-{s}.png" if s!=32 else "assets/favicon-32.png"))
    im.resize((512,512),Image.LANCZOS).save(os.path.join(OUT,"assets/logo-512.png"))
    shutil.copy("src/og.png",os.path.join(OUT,"assets/og.png"))

from audit_data import SAMPLE, AUDIT_CATS, AUDIT_PAGES

def score_cls(v): return "bad" if v<50 else ("mid" if v<80 else "good")
def report_card():
    S=SAMPLE
    bars="".join(f'<li><span class="rc-n">{E(n)}</span><span class="rc-bar {score_cls(v)}" style="--v:{v}"><i></i></span><b class="rc-v">{v}</b></li>' for n,v in S["cats"])
    top="".join(f"<li>{E(t)}</li>" for t in S["top"])
    return f'''<div class="rc" data-r><div class="rc-hd"><span class="rc-lab">Sample report (business name hidden)</span><span class="rc-biz" aria-hidden="true">████████ ███████</span></div>
<div class="rc-top"><div class="rc-ring" style="--v:{S["overall"]}" role="img" aria-label="Overall score {S["overall"]} out of 100"><b>{S["overall"]}</b><span>/100</span></div>
<div class="rc-counts"><div class="c-bad"><b>{S["critical"]}</b>critical</div><div class="c-mid"><b>{S["improve"]}</b>to improve</div><div class="c-good"><b>{S["passing"]}</b>passing</div></div></div>
<ul class="rc-cats">{bars}</ul><div class="rc-pri"><h4>Top priorities</h4><ol>{top}</ol></div>
<p class="rc-note">AI chatbot visibility is based on a small sample of AI answers at the time of the audit. Results vary and can't be guaranteed.</p></div>'''

def cat_grid(link=True):
    out=[]
    for i,(n,d,slug) in enumerate(AUDIT_CATS):
        inner=f'<span class="ac-i">{i+1:02d}</span><h3>{E(n)}</h3><p>{E(d)}</p>'
        out.append(f'<a class="ac" href="@/audit/{slug}/" data-r style="--dl:{(i%4)*.05}s">{inner}<span class="ac-more">What we check →</span></a>' if slug and link else f'<div class="ac" data-r style="--dl:{(i%4)*.05}s">{inner}</div>')
    return '<div class="acg">'+"".join(out)+'</div>'

def audit_home():
    return f'''<section class="sec" id="audit"><div class="wrap"><div class="aud-h">{sec_h("Free website audit","What our free website audit <span class=gt>checks.</span>","Already have a site? Find out what's holding it back in Google, maps and AI search, with every fix written out in plain English.")}<div class="ctas" data-r>{f'<a class="btn pr xl" href="@/free-audit/">Get your free audit</a>'}</div></div>
<div class="aud-g"><div>{cat_grid()}</div>{report_card()}</div></div></section>'''

def free_audit():
    faq=[(q,a) for p in ("ai-search-visibility","technical-seo","google-business-profile-local-seo") for q,a in AUDIT_PAGES[p][7][:2]]
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><span>Free audit</span></nav>
<span class="kick">Free website audit · No obligation</span><h1>See what's holding <span class="gt">your site back.</span></h1><p class="lead">Technical SEO, AI search, speed, structured data, local SEO, lead capture and tracking, checked and scored, with every fix written out. Free, and no passwords needed.</p></div></section>
<section class="sec" id="request" style="padding-top:10px"><div class="wrap"><div class="fwrap">
<div data-r><span class="kick">Request your audit</span><h2 style="font-size:clamp(30px,3.4vw,46px)">Send your link. <span class="gt">Get the report.</span></h2><ul class="checks"><li><span><b>Free.</b> No obligation and no payment details.</span></li><li><span><b>No passwords.</b> The audit checks what's publicly visible.</span></li><li><span><b>Plain English.</b> A client-ready report with a share link, a PDF and the fixes in order.</span></li><li><span><b>No website yet?</b> Send your Google or Facebook link and get a <a href="@/contact/#preview">free preview</a> instead.</span></li></ul></div>
<div data-r>{preview_form("audit", audit=True)}</div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="aud-g rev"><div>{sec_h("What you get","A scored report, <span class=gt>fixes first.</span>","Every audit scores each category out of 100, counts critical issues, things to improve and checks you pass, and lists the top priorities to fix first.")}<p class="note">Below is a real report with the business name hidden.</p></div>{report_card()}</div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("What we check","Eight areas, <span class=gt>one report.</span>")}{cat_grid()}</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("FAQ","Audit questions, answered.","",True)}{faq_html(faq)}</div></section>
{cta_band("Find the fixes <span class=gt>before your competitors do.</span>","Send your website or Google link. Reese will text or call with your free audit.","AUDIT").replace("Free preview · Pay when it's live","Free website audit").replace('href="@/contact/#preview">'+ICON["spark"]+'Get my free preview','href="#request">'+ICON["spark"]+'Get your free audit')}'''
    ld=[crumbs_ld([("Home",""),("Free audit","free-audit/")]),faq_ld(faq),{"@type":"Service","name":"Free website audit","serviceType":"Website SEO audit","provider":{"@id":BASE+"#org"},"areaServed":"United States","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":"Free audit of technical SEO, AI search readiness, speed, structured data, local SEO, lead capture and ads tracking, with a client-ready report."}]
    page("free-audit/","Free Website Audit: SEO, AI Search, Speed & Local SEO | RGWebD","Get a free website audit from RGWebD in Orange Park, FL: technical SEO, AI search readiness, speed, structured data, local SEO, lead capture and tracking, scored with fixes.",body,"free-audit/",ld)

def audit_page(slug):
    h1,short,title,desc,intro,checks,why,faqs=AUDIT_PAGES[slug]
    others="".join(f'<a href="@/audit/{s}/">{E(v[1])}</a>' for s,v in AUDIT_PAGES.items() if s!=slug)
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="@/">Home</a><span>/</span><a href="@/free-audit/">Free audit</a><span>/</span><span>{E(short)}</span></nav>
<span class="kick">Free audit · {E(short)}</span><h1>{E(h1)}</h1><p class="lead">{E(intro)}</p><div class="ctas" style="margin-top:26px"><a class="btn pr xl" href="@/free-audit/#request">Get your free audit</a>{btn_text("gh xl")}</div></div></section>
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="two">
<div data-r><span class="kick">What we check</span><h2>{E(short)}: the checklist</h2><ul class="checks">{"".join(f"<li><span>{E(c)}</span></li>" for c in checks)}</ul></div>
<div data-r><span class="kick">Why it matters</span><h2>Why it matters</h2><p class="lead">{E(why)}</p><p class="note">The audit is free and read-only. It checks what's publicly visible and doesn't need any passwords.</p></div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("FAQ",E(short)+": quick answers","",True)}{faq_html(faqs)}</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">{sec_h("The full audit","Everything else we check")}<div class="more">{others}<a href="@/free-audit/">The full free audit</a></div></div></section>
{cta_band("Get your <span class=gt>free audit.</span>","Send your website or Google link and Reese will follow up with a scored report and the fixes in order.","AUDIT").replace("Free preview · Pay when it's live","Free website audit").replace('href="@/contact/#preview">'+ICON["spark"]+'Get my free preview','href="@/free-audit/#request">'+ICON["spark"]+'Get your free audit')}'''
    ld=[crumbs_ld([("Home",""),("Free audit","free-audit/"),(short,f"audit/{slug}/")]),faq_ld(faqs),{"@type":"Service","name":f"{short} audit","serviceType":"Website audit","description":desc,"provider":{"@id":BASE+"#org"},"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}]
    page(f"audit/{slug}/",title,desc,body,"",ld)

if __name__=="__main__":
    for f in os.listdir(OUT):
        p=os.path.join(OUT,f)
        if f=="assets": continue
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    assets(); home(); work(); pricing(); grow(); areas(); contact()
    for r in rows: industry(r)
    free_audit()
    for s in AUDIT_PAGES: audit_page(s)
    notfound(); extras()
    print(len(PAGES),"pages")
