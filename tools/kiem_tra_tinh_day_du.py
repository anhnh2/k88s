from pathlib import Path
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]
soup=BeautifulSoup((root/'index.html').read_text(encoding='utf-8'),'html.parser')
assert len(soup.select('section.page'))==9
ids={x.get('id') for x in soup.select('[id]')}
assert len(ids)==len(soup.select('[id]')),'Duplicate HTML ids'
assert not soup.select('script[src^="https"],link[href^="https"]'),'External dependencies'
for i in soup.select('img[src]'):
 p=root/i['src']; assert p.is_file(),str(p)
for a in soup.select('a[href^="#"]'):
 h=a.get('href','')[1:].split('/')[-1]
 if '/' in a.get('href',''):
  assert h in ids,'Missing linked heading: '+h
figs=len(list((root/'assets'/'figures').glob('*.svg')))
maths=len(list((root/'assets'/'math').glob('*.svg')))
assert figs>=7 and maths>=70
assert 'MATHPH' not in str(soup)
print(f'PASS: 9 views, {maths} math SVG, {figs} figures, internal links/images valid, zero remote script dependencies')
