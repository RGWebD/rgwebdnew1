import asyncio
from playwright.async_api import async_playwright
B="https://rgwebd.github.io/rgwebdnew1/"; O="/workspace/rgwebdnew1-shots"
P=[("websites-for-dentists/","mcalpindental"),("websites-for-auto-repair-shops/","garyscarcraft"),("websites-for-auto-body-shops/","marios-collision"),("websites-for-restaurants/","marker32")]
async def txt(pg,part):
  for f in pg.frames:
    if part in f.url: return await f.evaluate("document.body.innerText.length")
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw,vh,nm in [(1440,900,'desktop'),(390,844,'mobile')]:
      c=await b.new_context(viewport={'width':vw,'height':vh},is_mobile=nm=='mobile',has_touch=nm=='mobile'); await c.add_init_script("try{sessionStorage.setItem('rgw-boot','1')}catch(e){}")
      pg=await c.new_page()
      for path,part in P:
        await pg.goto(B+path,wait_until='load'); await pg.wait_for_timeout(6000); print(nm,path,'iframe text',await txt(pg,part))
        await pg.evaluate("document.querySelector('.ilive').scrollIntoView({behavior:'instant'})"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=f"{O}/live-window-v3-{path.strip('/')}-{nm}.png")
      await pg.goto(B+'work/',wait_until='load'); await pg.click('.card[data-ind="restaurant"] .viz-open'); await pg.wait_for_timeout(6000)
      print(nm,'work modal marker32',await txt(pg,'marker32')); await pg.screenshot(path=f"{O}/live-window-v3-work-modal-{nm}.png")
      await pg.keyboard.press('Escape')
      await pg.goto(B,wait_until='load'); await pg.screenshot(path=f"{O}/v3-home-top-{nm}.png")
      await pg.evaluate("document.getElementById('audit').scrollIntoView({behavior:'instant'})"); await pg.wait_for_timeout(1200); await pg.screenshot(path=f"{O}/v3-home-audit-{nm}.png")
      await pg.goto(B+'free-audit/',wait_until='load'); await pg.wait_for_timeout(500); await pg.screenshot(path=f"{O}/v3-free-audit-{nm}.png",full_page=True)
      body=await pg.evaluate("document.documentElement.outerHTML")
      await c.close()
    await b.close()
asyncio.run(run())
