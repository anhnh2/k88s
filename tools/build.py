#!/usr/bin/env python3
"""Generate static one-link GitHub Pages reading site from authored Markdown.
Requires markdown-it-py, beautifulsoup4, Node.js/mathjax-full only to rebuild.
The published site itself needs no build tools, CDN or Python server.
"""
from pathlib import Path
import html, re, json, subprocess, hashlib, unicodedata
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

ROOT=Path(__file__).resolve().parents[1]
MAT_DIR=ROOT/'assets'/'math'; MAT_DIR.mkdir(parents=True,exist_ok=True)
md=MarkdownIt('commonmark',{'html':True,'linkify':True}).enable('table')
chapters=[('home','Trang chủ','trang-chu.md'),('c1','Chương 1 · Kiến trúc Internet','chuong-1.md'),('c2','Chương 2 · Giao tiếp mạng','chuong-2.md'),('c3','Chương 3 · API & phân tán','chuong-3.md'),('c4','Chương 4 · ML cơ bản','chuong-4.md'),('c5','Chương 5 · Cloud, IoT & Twin','chuong-5.md'),('c6','Chương 6 · NFV & điều phối','chuong-6.md'),('c7','Chương 7 · Vận hành an toàn','chuong-7.md'),('ml','Sổ tay ML · Tra cứu chỉ số','so-tay-ml.md')]
formulas={}
def id_formula(tex,display):
    key=hashlib.sha1((('D' if display else 'I')+tex).encode()).hexdigest()[:14]
    formulas[key]={'tex':tex,'display':display,'path':str(MAT_DIR/(key+'.svg'))}
    return f'MATHPH{key.upper()}END'

def math_protect(src):
    # Math delimiters in authored Markdown. Keep prose and tables for markdown-it.
    src=re.sub(r'\$\$\s*([\s\S]*?)\s*\$\$',lambda m:id_formula(m.group(1).strip(),True),src)
    src=re.sub(r'(?<!\$)\$([^$\n]+)\$(?!\$)',lambda m:id_formula(m.group(1).strip(),False),src)
    return src

def slug(s):
 s=unicodedata.normalize('NFD',s).lower()
 s=''.join(c for c in s if unicodedata.category(c)!='Mn').replace('đ','d')
 s=re.sub('[^a-z0-9]+','-',s).strip('-')
 return s[:65] or 'section'

rendered=[]
for pid,label,filename in chapters:
    source=(ROOT/'content'/filename).read_text(encoding='utf-8')
    raw=md.render(math_protect(source))
    soup=BeautifulSoup(raw,'html.parser')
    toc=[]; used=set()
    for h in soup.find_all(['h2','h3']):
        text=h.get_text(' ',strip=True)
        anchor=slug(text)
        if anchor in used:
            x=2
            while f'{anchor}-{x}' in used:x+=1
            anchor=f'{anchor}-{x}'
        used.add(anchor)
        hid=f'{pid}-{anchor}'
        h['id']=hid
        toc.append({'id':hid,'text':text,'level':h.name})
    toc_html='<details class="toc"><summary>Mục lục nội dung</summary><div class="toc-links">'+''.join(f'<a class="toc-link {t["level"]}" href="#{pid}/{t["id"]}">{html.escape(t["text"])}</a>' for t in toc)+'</div></details>' if toc else ''
    # Keep the chapter title visible first; collapsed TOC comes immediately after h1.
    first_heading=soup.find('h1')
    if first_heading and toc_html:
        toc_fragment=BeautifulSoup(toc_html,'html.parser')
        first_heading.insert_after(toc_fragment.details)
    s=str(soup)
    rendered.append({'id':pid,'label':label,'toc':toc_html,'html':s,'title':soup.find('h1').get_text(' ',strip=True) if soup.find('h1') else label})

# Render all TeX equations statically into SVG, no runtime math CDN required.
manifest=ROOT/'tools'/'_math_manifest.json'
manifest.write_text(json.dumps(list(formulas.values()),ensure_ascii=False),encoding='utf-8')
subprocess.run(['node',str(ROOT/'tools'/'render_math.js'),str(manifest)],check=True)

def inject_math(text):
 def replace(m):
  key=m.group(1).lower();f=formulas[key]; tex=f['tex']; a=html.escape(tex,quote=True)
  img=f'<img loading="lazy" decoding="async" src="assets/math/{key}.svg" alt="{a}">'
  return f'<span class="math-display" role="math" aria-label="{a}">{img}</span>' if f['display'] else f'<span class="math-inline" role="math" aria-label="{a}">{img}</span>'
 text=re.sub(r'MATHPH([A-F0-9]{14})END',replace,text)
 # A display formula placeholder was enclosed inside <p>, which is fine; CSS gives block behavior.
 return text

for r in rendered:r['html']=inject_math(r['html'])

links=''.join(f'<a class="nav-link" data-page-link="{r["id"]}" href="#{r["id"]}"><span class="nav-dot"></span>{html.escape(r["label"])}</a>' for r in rendered)
pages='\n'.join(f'<section class="page" id="page-{r["id"]}" data-page="{r["id"]}" tabindex="-1" aria-label="{html.escape(r["title"])}"><div class="reading"><article class="prose">{r["html"]}</article><div class="endnav" data-endnav="{r["id"]}"></div></div></section>' for r in rendered)
source='''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="color-scheme" content="light"><meta name="theme-color" content="#ffffff"><meta name="description" content="Sổ tay Công nghệ và lập trình Internet, 7 chương và sổ tay các chỉ số Machine Learning. Học và ôn lý thuyết trên điện thoại."><title>Sổ tay Công nghệ và lập trình Internet</title><link rel="stylesheet" href="style.css"><link rel="icon" type="image/svg+xml" href="assets/favicon.svg"></head>
<body>
<header class="topbar"><button id="menu-toggle" class="icon-button" type="button" aria-label="Mở mục lục" aria-expanded="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button><a class="brand" href="#home" aria-label="Về trang chủ"><span class="brand-short">CNLT Internet</span><span class="brand-long">CÔNG NGHỆ VÀ LẬP TRÌNH INTERNET</span></a><span id="current-page" class="current-page">Sổ tay học lý thuyết</span><button id="search-toggle" class="icon-button search-toggle" type="button" aria-label="Tìm trong sổ tay" aria-expanded="false" aria-controls="search-panel"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.4"/><path d="m15.5 15.5 5 5"/></svg></button><button id="font-minus" class="text-tool" type="button" aria-label="Giảm cỡ chữ">A−</button><button id="font-plus" class="text-tool" type="button" aria-label="Tăng cỡ chữ">A+</button></header>
<div id="shade" class="shade" hidden></div>
<aside id="sidebar" class="sidebar" aria-label="Chọn chương" aria-hidden="true" inert><div class="sidebar-inner"><div class="side-top"><div class="side-title">Chọn nội dung</div><button id="menu-close" class="drawer-close" type="button" aria-label="Đóng mục lục">✕</button></div><p class="side-description">7 chương · Kiến thức và ứng dụng ML</p><nav class="primary-nav">NAVLINKS</nav><div class="side-bottom">Tài liệu bổ trợ cho giáo trình, slide và Colab. Các kết quả số có thể là mô phỏng.</div></div></aside>
<main id="main" class="main"><div class="search-wrap" id="search-panel" hidden><label for="search-box" class="search-label">Tìm nhanh trong nội dung và tên chỉ số</label><input id="search-box" type="search" placeholder="Ví dụ: F1, Recall, quá tải, Digital Twin..." autocomplete="off"><div id="search-results" class="search-results" hidden></div></div>PAGES<footer class="footer">Sổ tay Công nghệ và lập trình Internet · 7 chương · Tài liệu lý thuyết đọc nhanh, không thay thế notebook và giáo trình.<div>Đọc mọi lúc trên điện thoại · Công thức và biểu đồ được tạo sẵn, không cần máy chủ Python.</div></footer></main>
<script src="app.js" defer></script></body></html>'''
source=source.replace('NAVLINKS',links).replace('PAGES',pages)
(ROOT/'index.html').write_text(source,encoding='utf-8')
(ROOT/'tools'/'_site_manifest.json').write_text(json.dumps([{'id':x['id'],'label':x['label'],'title':x['title'],'headings':x['toc'].count('toc-link')} for x in rendered],ensure_ascii=False,indent=2),encoding='utf-8')
print('Generated index.html',round((ROOT/'index.html').stat().st_size/1024,1),'KiB','pages',len(rendered),'unique formulas',len(formulas))
