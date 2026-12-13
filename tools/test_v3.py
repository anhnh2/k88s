#!/usr/bin/env python3
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from math import isclose, sqrt
from xml.etree import ElementTree as ET
import base64
R=Path(__file__).resolve().parents[1]
soup=BeautifulSoup((R/'index.html').read_text('utf-8'),'html.parser')
assert len(soup.select('.page'))==9
assert len(soup.select('img[src^="assets/figures/"]'))>=10
assert soup.select('#sidebar[inert]') and soup.select('#search-panel[hidden]')
for elem in soup.select('img[src]'):
 path=R/elem['src']; assert path.is_file(),path
for f in (R/'assets'/'math').glob('*.svg'):ET.parse(f)
ET.parse(R/'assets'/'figures'/'bon-o-banh-bien-mat.svg')
math_count=len(list((R/'assets'/'math').glob('*.svg')))
assert math_count>=142
for a in soup.select('article a[href^="#"]'):
 h=a['href'][1:].split('/')[-1];assert soup.find(id=h),h
# Independently verify key story metrics.
def m(tp,fp,fn,tn):
 return dict(acc=(tp+tn)/(tp+fp+fn+tn),precision=tp/(tp+fp),recall=tp/(tp+fn),f1=2*tp/(2*tp+fp+fn),spec=tn/(tn+fp))
a=m(20,5,20,95);b=m(32,32,8,68)
assert isclose(a['f1'],b['f1']) and isclose(a['f1'],8/13)
assert isclose(a['precision'],.8) and isclose(b['recall'],.8)
assert isclose(m(24,10,6,60)['f1'],.75)
assert isclose(m(1,0,29,70)['recall'],1/30)
assert isclose(m(30,70,0,0)['precision'],.3)
assert isclose(50/990, 0.0505050505050505)
assert isclose(50/59, 0.847457627118644)
assert isclose(sqrt((16**2)/4),8)

# User-facing offline preview: inline all assets in one HTML for no server/no dependencies.
for link in soup.find_all('link',rel='stylesheet'):
 st=soup.new_tag('style');st.string=(R/link['href']).read_text('utf-8');link.replace_with(st)
for node in soup.find_all('script',src=True):
 st=soup.new_tag('script');st.string=(R/node['src']).read_text('utf-8');node.replace_with(st)
for im in soup.select('img[src]'):
 path=R/im['src']; mime='image/svg+xml' if path.suffix=='.svg' else 'image/png'
 im['src']=f'data:{mime};base64,'+base64.b64encode(path.read_bytes()).decode('ascii')
html=str(soup)
preview=R.parent/'SoTay_Internet_ML_V3_XemTruoc_Offline.html';preview.write_text(html,'utf-8')
print('OFFLINE PREVIEW bytes',preview.stat().st_size,'formula SVGS',math_count)
checks=[]
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu'])
 for w,h,route in [(320,700,'home'),(320,700,'ml'),(360,780,'c4'),(390,844,'ml'),(390,844,'c6'),(768,900,'c7'),(1280,900,'ml'),(1280,900,'c5')]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
  errors=[];page.on('pageerror',lambda err: errors.append(str(err)))
  page.set_content(html,wait_until='domcontentloaded',timeout=60000)
  page.evaluate('(x)=>location.hash="#"+x',route)
  page.wait_for_timeout(130)
  assert page.locator('.page.active').get_attribute('data-page')==route,route
  data=page.evaluate('''()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,mainLeft:document.querySelector('.main').getBoundingClientRect().left,menuRight:document.querySelector('#sidebar').getBoundingClientRect().right,mainWidth:document.querySelector('.main').getBoundingClientRect().width})''')
  assert data['sw']<=data['cw']+1,(route,w,data)
  assert data['mainWidth']<=w+1,(route,w,data)
  assert data['menuRight']<2,(route,w,data) # closed/off-canvas, no left frame
  # All visible images in active chapter must load correctly.
  imgs=page.locator('.page.active img')
  imgN=imgs.count()
  imgs.evaluate_all('(xs)=>xs.forEach(x=>x.loading="eager")')
  page.wait_for_timeout(650)
  bad=imgs.evaluate_all('(xs)=>xs.filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.alt).slice(0,3)')
  assert not bad,(route,bad)
  assert not errors,(route,errors)
  if route in ('home','ml','c4','c5'):
   page.screenshot(path=str(R/'tools'/f'preview_v3_{w}_{route}.png'),full_page=False)
  # Drawer works at both desktop and mobile sizes, search never reserves left space.
  page.locator('#menu-toggle').click()
  assert 'open' in (page.locator('#sidebar').get_attribute('class') or '')
  assert page.locator('#sidebar').get_attribute('aria-hidden')=='false'
  page.locator('#menu-close').click()
  assert page.locator('#sidebar').get_attribute('aria-hidden')=='true'
  page.locator('#search-toggle').click()
  assert not page.locator('#search-panel').is_hidden()
  page.locator('#search-box').fill('FPR')
  assert not page.locator('#search-results').is_hidden()
  page.keyboard.press('Escape')
  assert page.locator('#search-panel').is_hidden()
  checks.append((w,route,imgN,data['mainLeft'],data['mainWidth']))
  page.close()
 browser.close()
for x in checks:print('PASS viewport',x)
print('PASS navigation, search, hidden drawer, all images, 9 chapters/views, formula SVG, math examples')
