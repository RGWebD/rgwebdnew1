import asyncio
from playwright.async_api import async_playwright
from PIL import Image
S={'dental':'https://rgwebd.github.io/mcalpindental-demo/','auto-repair':'https://rgwebd.github.io/garyscarcraft/','auto-body-and-paint':'https://rgwebd.github.io/marios-collision-center/','restaurant':'https://rgwebd.github.io/marker32/'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,u in S.items():
      for nm,vp,mob in [('m',{'width':390,'height':844},True),('d',{'width':1440,'height':900},False)]:
        c=await b.new_context(viewport=vp,is_mobile=mob,has_touch=mob); pg=await c.new_page()
        await pg.goto(u,wait_until='load',timeout=60000); await pg.wait_for_timeout(5000)
        # dismiss intros: press Escape and click once
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(1500)
        f=f'clientshots/swap-{k}-{nm}.png'; await pg.screenshot(path=f)
        im=Image.open(f).convert('RGB')
        if nm=='d': im=im.resize((960,600),Image.LANCZOS)
        im.save(f'docs/assets/work/{k}-{nm}.webp','WEBP',quality=80,method=6); print('ok',k,nm)
        await c.close()
    await b.close()
asyncio.run(main())
