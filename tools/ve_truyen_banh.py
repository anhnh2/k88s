from pathlib import Path
from xml.sax.saxutils import escape
out=Path(__file__).resolve().parents[1]/'assets'/'figures'/'bon-o-banh-bien-mat.svg'; out.parent.mkdir(parents=True,exist_ok=True)
rows=[
 ('TP','BÁO ĐÚNG','Bánh đã mất','Camera báo: CÓ','Cảm biến có ích','#eaf4ed','#216744',True,True),
 ('FP','BÁO NHẦM','Bánh vẫn còn','Camera báo: CÓ','Bánh núp sau hộp sữa','#fff1e8','#a9582f',False,True),
 ('FN','BỎ SÓT','Bánh đã mất','Camera báo: KHÔNG','Chủ bánh buồn','#fdf1ee','#a6433a',True,False),
 ('TN','NHẬN ĐÚNG ÂM','Bánh vẫn còn','Camera báo: KHÔNG','Một ngày bình yên','#edf3fa','#385c80',False,False),
]
S=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 1305" role="img" aria-labelledby="comic-title comic-desc">','<title id="comic-title">Camera trong ký túc xá và bốn ô confusion matrix</title>','<desc id="comic-desc">Bốn kịch bản về bánh biến mất, camera báo có hay không: TP báo đúng, FP báo nhầm, FN bỏ sót, TN nhận đúng bình thường. Minh họa hư cấu.</desc>', '<rect width="920" height="1305" fill="#ffffff"/>', '<text x="45" y="61" font-family="Arial,sans-serif" font-size="35" font-weight="700" fill="#1e2e38">AI GÁC TỦ LẠNH: BÁNH ĐÂU RỒI?</text>', '<text x="45" y="99" font-family="Arial,sans-serif" font-size="23" fill="#506477">Lớp dương (1) = bánh biến mất thật</text>']
for i,(key,label,truth,pred,subtitle,bg,ink,gone,alert) in enumerate(rows):
 y=132+i*286
 S.extend([f'<rect x="28" y="{y}" width="864" height="271" rx="22" fill="{bg}" stroke="#d8dee4" stroke-width="2"/>',f'<rect x="47" y="{y+22}" width="88" height="57" rx="13" fill="{ink}"/>',f'<text x="91" y="{y+61}" font-size="31" font-weight="700" fill="white" font-family="Arial,sans-serif" text-anchor="middle">{key}</text>',f'<text x="152" y="{y+58}" font-size="31" font-family="Arial,sans-serif" font-weight="700" fill="{ink}">{escape(label)}</text>',f'<text x="152" y="{y+99}" font-size="24" font-family="Arial,sans-serif" fill="#2f3e49">{escape(subtitle)}</text>'])
 # fridge
 S.extend([f'<rect x="68" y="{y+124}" width="203" height="119" rx="12" fill="#ffffff" stroke="#8c9dab" stroke-width="3"/>',f'<line x1="68" y1="{y+173}" x2="271" y2="{y+173}" stroke="#9aa9b3" stroke-width="2"/>',f'<line x1="243" y1="{y+134}" x2="243" y2="{y+162}" stroke="#9aa9b3" stroke-width="6" stroke-linecap="round"/>'])
 if not gone:
  S.extend([f'<path d="M 115 {y+222} L 202 {y+222} L 189 {y+194} L 128 {y+194} Z" fill="#f3bd83" stroke="#995c37" stroke-width="2"/>',f'<rect x="128" y="{y+189}" width="61" height="8" rx="3" fill="#e98699"/>',f'<circle cx="159" cy="{y+184}" r="5" fill="#ad4b58"/>'])
 else:
  S.append(f'<path d="M113 {y+212}h96" stroke="#c6cdd3" stroke-width="4" stroke-dasharray="10 8"/>')
 S.extend([f'<text x="311" y="{y+165}" font-size="25" font-family="Arial,sans-serif" fill="#26343e">{escape(truth)}</text>',f'<text x="311" y="{y+211}" font-size="25" font-family="Arial,sans-serif" font-weight="700" fill="{ink}">{escape(pred)}</text>'])
 # camera icon
 S.extend([f'<rect x="702" y="{y+157}" width="125" height="77" rx="16" fill="white" stroke="#8298a8" stroke-width="3"/>',f'<circle cx="765" cy="{y+195}" r="28" fill="none" stroke="{ink}" stroke-width="6"/>',f'<circle cx="765" cy="{y+195}" r="10" fill="{ink}"/>',f'<rect x="723" y="{y+143}" width="56" height="21" rx="7" fill="#8298a8"/>'])
S.append('<text x="460" y="1289" text-anchor="middle" fill="#61717e" font-size="20" font-family="Arial,sans-serif">Truyện hư cấu để nhớ tên bốn ô; không dùng để quy trách nhiệm cho ai.</text>')
S.append('</svg>')
out.write_text('\n'.join(S),encoding='utf-8');print(out,out.stat().st_size)
