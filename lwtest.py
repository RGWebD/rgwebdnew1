import asyncio,sys
from playwright.async_api import async_playwright
B=sys.argv[1]; O=sys.argv[2]; T=sys.argv[3]
async def fr_info(pg,src_part):
    for f in pg.frames:
        if src_part in f.url:
            try:
                n=await f.evaluate('document.body?document.body.innerText.length:0'); return n
            except Exception as e: return 'err '+str(e)[:60]
    return None
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for vw,vh,nm in [(1440,900,'desktop'),(390,844,'mobile')]:
      c=await b.new_context(viewport={'width':vw,'height':vh},is_mobile=nm=='mobile',has_touch=nm=='mobile')
      await c.add_init_script("try{sessionStorage.setItem('rgw-boot','1')}catch(e){}")
      pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
      # home finder
      await pg.goto(B,wait_until='load'); await pg.evaluate("document.getElementById('find').scrollIntoView({behavior:'instant'})")
      await pg.wait_for_timeout(5000); print(nm,'finder roofing frame text:',await fr_info(pg,'keithstern'))
      await pg.select_option('#finder','hvac'); await pg.wait_for_timeout(5000); print(nm,'finder hvac frame text:',await fr_info(pg,'airelement'))
      await pg.evaluate("document.querySelector('.fwin').scrollIntoView({behavior:'instant',block:'center'})"); await pg.wait_for_timeout(800)
      await pg.screenshot(path=f'{O}/live-window-{T}home-finder-{nm}.png')
      await pg.click('#fres-expand'); await pg.wait_for_timeout(5000); print(nm,'finder modal open:',await pg.evaluate("!document.getElementById('lwm').hidden"))
      await pg.screenshot(path=f'{O}/live-window-{T}home-modal-{nm}.png'); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
      print(nm,'esc closes:',await pg.evaluate("document.getElementById('lwm').hidden"))
      # industry page
      await pg.goto(B+'websites-for-roofers/',wait_until='load'); await pg.wait_for_timeout(6000)
      print(nm,'industry frame text:',await fr_info(pg,'keithstern'), 's=',await pg.evaluate("getComputedStyle(document.querySelector('.lw-ind')).getPropertyValue('--s')"))
      await pg.evaluate("document.querySelector('.ilive').scrollIntoView({behavior:'instant'})"); await pg.wait_for_timeout(500)
      await pg.screenshot(path=f'{O}/live-window-{T}industry-roofers-{nm}.png')
      # work modal
      await pg.goto(B+'work/',wait_until='load'); await pg.wait_for_timeout(500)
      await pg.click('.card[data-ind="barbershop"] .viz-open'); await pg.wait_for_timeout(6000)
      print(nm,'work modal frame text:',await fr_info(pg,'domsbarbershop'),'focus:',await pg.evaluate("document.activeElement.className"))
      await pg.screenshot(path=f'{O}/live-window-{T}work-modal-{nm}.png')
      if nm=='desktop':
        await pg.click('.lwm .lw-tog [data-m=phone]'); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{O}/live-window-{T}work-modal-phone-toggle.png')
      await pg.click('.lwm-x'); 
      # client cards
      res=[]
      for k in ['shishu-matcha','get-gutters-jax','pirates-bay-st-aug','pirates-bay-jax','legacy-premier-painting','god-fearing-sisters','perfection-in-paint','boardman-lawn-care','grasshopper-earth']:
        if nm=='mobile': break
        btn=pg.locator(f'button.viz-open[data-k="client-{k}"]')
        if await btn.count()==0: res.append((k,'no-embed')); continue
        await btn.scroll_into_view_if_needed(); await btn.click(); await pg.wait_for_timeout(7000)
        src=await pg.evaluate("document.querySelector('.lwm iframe').src"); host=src.split('//')[1].split('/')[0].replace('www.','')
        n=await fr_info(pg,host); res.append((k,n)); await pg.screenshot(path=f'/workspace/rgwebdnew1/qa/client-embed-{k}.png'); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
      if res: print('clients:',res)
      print(nm,'errors:',errs[:3]); await c.close()
    await b.close()
asyncio.run(run())
