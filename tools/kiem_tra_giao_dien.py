from pathlib import Path
from bs4 import BeautifulSoup
import base64
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
s=BeautifulSoup((r/'index.html').read_text(), 'html.parser')
for node in s.find_all('link',rel='stylesheet'):
 st=s.new_tag('style');st.string=(r/node['href']).read_text();node.replace_with(st)
for node in s.find_all('script',src=True):
 st=s.new_tag('script');st.string=(r/node['src']).read_text();node.replace_with(st)
count=0
for img in s.find_all('img',src=True):
 asset=r/img['src']
 if asset.exists():
  img['src']='data:image/svg+xml;base64,'+base64.b64encode(asset.read_bytes()).decode('ascii');count+=1
text=str(s)
print('Inline image assets',count,'html bytes',len(text))
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu'])
 for w,h,route in [(390,844,'ml'),(320,720,'c4'),(1280,780,'c5'),(390,844,'home')]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
  errors=[];page.on('pageerror',lambda x:errors.append(str(x)))
  page.set_content(text,wait_until='domcontentloaded',timeout=60000)
  page.evaluate("window.location.hash = '#'+arguments[0]" if False else '(route)=>window.location.hash="\\#"+route'.replace('\\#','#'),route)
  page.wait_for_timeout(350)
  active=page.locator('.page.active').count()
  pagename=page.locator('.page.active').get_attribute('data-page') if active else 'none'
  scroll=page.evaluate('({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth})')
  n=page.locator('.page.active img').count() if active else 0
  out=r/'tools'/f'preview_{w}_{route}.png'
  page.screenshot(path=str(out),full_page=False)
  print(f'{w}x{h} route={route} active={pagename} overflow={scroll} images={n} errors={errors[:2]} screenshot={out}')
  if w==390 and route=='ml':
   page.locator('#ml-2-precision-do-chinh-xac-cua-cac-canh-bao').scroll_into_view_if_needed()
   page.wait_for_timeout(180)
   page.screenshot(path=str(r/'tools'/'preview_390_precision.png'),full_page=False)
   print('math images loaded:', page.locator('.page.active img[src^=\"data:image\"]').evaluate_all('(els)=>els.filter(x=>x.complete && x.naturalWidth>0).length'))
   page.locator('#search-box').fill('Specificity')
   print('search result visible:',not page.locator('#search-results').is_hidden())
   page.locator('#search-box').fill('')
   page.locator('#menu-toggle').click()
   print('nav drawer open:', page.locator('#sidebar').evaluate('(e)=>e.classList.contains(\"open\")'))
  page.close()
 browser.close()
