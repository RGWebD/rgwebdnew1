import asyncio, sys, json
from playwright.async_api import async_playwright
BASE = sys.argv[1] if len(sys.argv)>1 else "http://localhost:18431/"
TAG = sys.argv[2] if len(sys.argv)>2 else "r1"
PAGES = sys.argv[3].split(",") if len(sys.argv)>3 else ["","work/","pricing/","grow/","service-areas/","contact/","websites-for-roofers/","websites-for-law-firms/","websites-for-coffee-shops/"]
OUTD = sys.argv[4] if len(sys.argv)>4 else "/workspace/rgwebdnew1/qa"
import os; os.makedirs(OUTD, exist_ok=True)
async def run():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w,h,nm in [(1440,900,'d'),(390,844,'m')]:
      c = await b.new_context(viewport={'width':w,'height':h}, is_mobile=(nm=='m'), has_touch=(nm=='m'))
      await c.add_init_script("try{sessionStorage.setItem('rgw-boot','1')}catch(e){}")
      for path in PAGES:
        pg = await c.new_page(); errs=[]
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(BASE+path, wait_until='load', timeout=60000)
        await pg.wait_for_timeout(600)
        await pg.screenshot(path=f"{OUTD}/{TAG}-{nm}-{path.strip('/').replace('/','_') or 'home'}-top.png")
        y=0
        while y < await pg.evaluate('document.body.scrollHeight'):
          y += h*0.7; await pg.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(2500)
        r = await pg.evaluate('''()=>({sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth,
          broken:[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&!i.closest('[hidden]')).map(i=>i.getAttribute('src')),
          ids:(()=>{const s={},d=[];document.querySelectorAll('[id]').forEach(e=>{if(s[e.id])d.push(e.id);s[e.id]=1});return d})(),
          wide:[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>document.documentElement.clientWidth+1&&!e.closest('.strip,.band,.ctab,canvas,.hero')&&getComputedStyle(e).position!=='fixed'}).slice(0,5).map(e=>e.className||e.tagName),
          brace:/\\{[A-Z_]+\\}/.test(document.body.innerText), at:document.body.innerHTML.includes('"@/')})''')
        await pg.screenshot(path=f"{OUTD}/{TAG}-{nm}-{path.strip('/').replace('/','_') or 'home'}-full.png", full_page=True)
        print(nm, path or '/', 'OVERFLOW' if r['sw']>r['cw'] else 'ok', r['sw'], 'broken',r['broken'][:3], 'dupids',r['ids'], 'wide',r['wide'], 'brace',r['brace'],'at',r['at'], 'errs',errs[:3])
        await pg.close()
      await c.close()
    await b.close()
asyncio.run(run())
