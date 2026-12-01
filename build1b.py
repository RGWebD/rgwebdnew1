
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
    return f'''<article class="card" data-grp="{r["gi"]}" data-ind="{r["k"]}" data-s="{s}"><div class="viz">{_viz(r["k"], r["biz"])}<button class="viz-open" type="button" {m} aria-label="Open the {E(r["biz"])} concept preview live"><span>▶ Try it live</span></button><span class="tag cp">Concept preview</span></div>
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

MODAL = '''<div class="lwm" id="lwm" role="dialog" aria-modal="true" aria-labelledby="lwm-t" hidden><div class="lwm-in"><div class="lwm-hd"><div><span class="lwm-tag"></span><h2 id="lwm-t"></h2></div><div class="lwm-acts"><a class="btn gh sm lwm-page" href="#">See the industry page</a><button class="lwm-x" type="button" aria-label="Close live preview">✕</button></div></div><div class="lwm-body"></div></div></div>'''
