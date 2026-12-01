import asyncio
from playwright.async_api import async_playwright
B="https://rgwebd.github.io/rgwebdnew1/"; O="/workspace/rgwebdnew1-shots"
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=await b.new_context(viewport={'width':1440,'height':900})
    await c.add_init_script("try{sessionStorage.setItem('rgw-boot','1')}catch(e){}")
    pg=await c.new_page()
    await pg.goto(B+"work/",wait_until='load')
    await pg.click('[data-g="3"]'); t=await pg.text_content('#gcount'); print('filter auto:',t)
    await pg.fill('#gq','orange park'); print('search:',await pg.text_content('#gcount'))
    await pg.fill('#gq',''); await pg.select_option('#gi','bakery'); print('select:',await pg.text_content('#gcount'))
    await pg.goto(B+"contact/",wait_until='load')
    await pg.click('#contact-form button[type=submit]'); print('err:',await pg.text_content('#contact-form .err'))
    for n,v in [('biz',"Joe's Roofing"),('link','https://g.page/joes'),('name','Joe'),('phone','9045550123')]: await pg.fill(f'#contact-{n}',v)
    print('msg:',repr(await pg.evaluate("document.getElementById('contact-form')._build()")))
    await pg.goto(B+"404-test/",wait_until='load'); print('404 title:',await pg.title(), 'css ok:', await pg.evaluate("getComputedStyle(document.body).backgroundColor"))
    await pg.goto(B,wait_until='load'); await pg.select_option('#finder','hvac'); print('finder:',await pg.text_content('#fres h3'))
    # boot intro check (fresh context)
    c2=await b.new_context(viewport={'width':1440,'height':900}); p2=await c2.new_page(); await p2.goto(B,wait_until='domcontentloaded'); await p2.wait_for_timeout(700)
    await p2.screenshot(path=f"{O}/home-intro-desktop.png"); await p2.wait_for_timeout(2500); print('boot removed:', await p2.evaluate("!document.querySelector('.boot')"))
    # mobile menu
    m=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); await m.add_init_script("try{sessionStorage.setItem('rgw-boot','1')}catch(e){}")
    mp=await m.new_page(); await mp.goto(B,wait_until='load'); await mp.click('.mbtn'); await mp.wait_for_timeout(300)
    print('menu open:', await mp.evaluate("!document.getElementById('mnav').hidden")); await mp.screenshot(path=f"{O}/home-mobile-menu.png")
    await b.close()
asyncio.run(run())
