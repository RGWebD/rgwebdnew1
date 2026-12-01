import asyncio
from playwright.async_api import async_playwright
S={'shishu-matcha':'https://www.shishumatcha.com','get-gutters-jax':'https://www.getguttersjax.com','pirates-bay-st-aug':'https://thepiratesbaystaug.com','pirates-bay-jax':'https://thepiratesbayjax.com','legacy-premier-painting':'https://legacypremierpainting.com','god-fearing-sisters':'https://godfearingsisters.com','perfection-in-paint':'https://www.perfectioninpaint.com','boardman-lawn-care':'https://boardmanlawncare.com','grasshopper-earth':'https://grasshopperearthservice.com'}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,u in S.items():
      for name,vp,mob in [('mobile',{'width':390,'height':844},True),('desktop',{'width':1440,'height':900},False)]:
        c=await b.new_context(viewport=vp,device_scale_factor=1,is_mobile=mob,has_touch=mob)
        pg=await c.new_page()
        try:
          await pg.goto(u,wait_until='domcontentloaded',timeout=40000); await pg.wait_for_timeout(5000)
          await pg.screenshot(path=f'clientshots/{k}-{name}.png')
          print('ok',k,name)
        except Exception as e: print('ERR',k,name,e)
        await c.close()
    await b.close()
asyncio.run(main())
