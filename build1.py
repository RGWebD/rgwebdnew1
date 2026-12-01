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
