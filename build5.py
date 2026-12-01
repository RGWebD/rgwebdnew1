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
