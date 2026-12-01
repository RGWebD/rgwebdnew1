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
