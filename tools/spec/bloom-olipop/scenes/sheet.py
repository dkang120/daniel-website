import json,subprocess
from PIL import Image
W='/tmp/w/';L='file:///home/user/daniel-website/fonts/lexend.woff2'
# reference crops
Image.open(W+'oli/t6.img').convert('RGB').crop((250,520,2450,1600)).save(W+'o/R1.jpg',quality=92)
Image.open(W+'oli/t4.img').convert('RGB').crop((250,520,2450,1600)).save(W+'o/R2.jpg',quality=92)
im=Image.open(W+'oli/c11.img').convert('RGB');im.crop((900,0,1400,1000)).save(W+'o/R4.jpg',quality=92)
Image.open(W+'oli/w7.r.jpg').save(W+'o/R3.jpg',quality=92)
Image.open(W+'oli/kD.img').convert('RGB').save(W+'o/R5.jpg',quality=92)
m=Image.open(W+'o/M1.jpg');m.crop((130,30,2510,1198)).save(W+'o/M1c.jpg',quality=93)
m=Image.open(W+'o/M2.jpg');m.crop((130,120,1980,1028)).save(W+'o/M2c.jpg',quality=93)
m=Image.open(W+'o/M3.jpg');m.crop((330,60,1530,1860)).save(W+'o/M3c.jpg',quality=93)
Image.open(W+'o/M1.jpg').crop((420,0,1920,1500)).save(W+'o/M1sq.jpg',quality=93) if 0 else None
m=Image.open(W+'o/M3.jpg');m.crop((330,150,1698,1860)).save(W+'o/M3p.jpg',quality=93)
css=f'''@font-face{{font-family:L;src:url({L})}}*{{margin:0;box-sizing:border-box}}body{{background:#fff;font:500 30px/1.35 L;color:#1b1b1b}}#a{{padding:44px;background:#fff}}img{{display:block;width:100%}}.t{{display:flex;justify-content:space-between;margin:0 0 16px}}.t+img{{margin-bottom:44px}}table{{width:100%;border-collapse:collapse;font-size:27px}}td,th{{padding:13px 0;border-top:2px solid #e5e5e5;text-align:left;font-weight:500}}th{{color:#777}}.g{{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}}.g img{{margin:0 0 30px;height:100%;object-fit:cover}}'''
def tb(r): return '<table><tr><th></th><th>Olipop</th><th>Bloom</th></tr>'+''.join(f'<tr>{"".join(f"<td>{c}</td>" for c in x)}</tr>' for x in r)+'</table>'
M=json.load(open(W+'s/meas.json'))
def two(a,b,r): return f'<div class="t"><b>Olipop</b></div><img src="{a}"><div class="t"><b>Bloom</b></div><img src="{b}">{tb(r)}'
def side(a,b,r,h): return f'<div class="g"><div>Olipop</div><div>Bloom</div></div><div class="g" style="height:{h}px;margin:14px 0 34px"><img src="{a}" style="margin:0;height:{h}px"><img src="{b}" style="margin:0;height:{h}px"></div>{tb(r)}'
P={'match-1-billboard':two('R1.jpg','M1c.jpg',M['1']),'match-2-lineup':two('R2.jpg','M2c.jpg',M['2']),'match-3-post':side('R3.jpg','port.png',M['3'],640),'match-4-bus-stop':side('R4.jpg','M3c.jpg',M['4'],990)}
FA='<i style="width:76px;height:76px;border-radius:50%;background:#0F5A2F url(file:///tmp/w/logo.svg) center/76% no-repeat;display:block"></i>'
def ig(src,cap,ar): return f'<div style="background:#fff;width:1080px"><div style="display:flex;gap:20px;align-items:center;padding:22px 28px;font-size:34px">{FA}<span>bloomnu</span></div><img src="{src}" style="aspect-ratio:{ar};object-fit:cover;object-position:50% 30%"><div style="padding:26px 28px 40px;font-size:34px;line-height:1.35"><svg width="230" height="60" viewBox="0 0 230 60" fill="none" stroke="#111" stroke-width="4" stroke-linejoin="round"><path d="M27 51C9 38 4 30 4 20a12 12 0 0 1 23-5 12 12 0 0 1 23 5c0 10-5 18-23 31z"/><path d="M105 8c-15 0-25 9-25 21s10 21 25 21c4 0 7-1 10-2l11 4-3-10c4-4 6-8 6-13 0-12-9-21-24-21z"/><path d="M160 10h46l-23 41-6-24zM177 27l29-17"/></svg><p style="margin-top:14px"><b>bloomnu</b>&nbsp; {cap}</p></div></div>'
P2={'post-key-art':ig('port.png','3g sugar. shirley you jest 🍒','4/5'),'post-street':ig('M3p.jpg','bring a plus one','4/5')}
P2['campaign']='<div style="width:1080px;background:#fff;display:grid;gap:24px"><img src="M1.jpg"><div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start"><img src="post-key-art.png"><img src="story.png" style="height:767px;object-fit:cover;object-position:50% 100%"></div><img src="M2.jpg"><img src="M3.jpg"></div>'
J=[]
for n,h in P.items(): open(f'{W}o/{n}.html','w').write(f'<meta charset=utf8><style>{css}</style><div id="a" style="width:1200px">{h}</div>');J.append([n,1200,2000])
for n,h in P2.items(): open(f'{W}o/{n}.html','w').write(f'<meta charset=utf8><style>{css}</style><div id="a" style="width:1080px;padding:0">{h}</div>');J.append([n,1080,1700])
json.dump(J,open(W+'o/j.json','w'));subprocess.run(['node',W+'s/shot.js'],check=True)
