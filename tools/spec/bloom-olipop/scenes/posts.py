import json,subprocess,sys
from PIL import Image
W='/tmp/w/';sys.argv=['x'];sys.path.insert(0,W+'s')
import art2 as a
FA=f'<i style="width:76px;height:76px;border-radius:50%;background:#0F5A2F url({a.LOGO}) center/76% no-repeat;display:block"></i>'
def ig(src,cap): return f'<div id="a" style="background:#fff;color:#111;width:1080px;font-family:L"><div style="display:flex;gap:20px;align-items:center;padding:24px 30px;font-size:36px">{FA}<span>bloomnu</span></div><img src="{src}.png" style="display:block;width:100%"><div style="padding:28px 30px 44px;font-size:42px;line-height:1.35"><svg width="253" height="66" viewBox="0 0 230 60" fill="none" stroke="#111" stroke-width="4" stroke-linejoin="round"><path d="M27 51C9 38 4 30 4 20a12 12 0 0 1 23-5 12 12 0 0 1 23 5c0 10-5 18-23 31z"/><path d="M105 8c-15 0-25 9-25 21s10 21 25 21c4 0 7-1 10-2l11 4-3-10c4-4 6-8 6-13 0-12-9-21-24-21z"/><path d="M160 10h46l-23 41-6-24zM177 27l29-17"/></svg><p style="margin-top:14px;font:400 42px/1.35 L;white-space:normal"><b>bloomnu</b>&nbsp; {cap}</p></div></div>'
P={'post-st':ig('ig-st','the straw stays'),'post-co':ig('ig-co','it’s an orange. it’s allowed.'),'post-wl':ig('ig-wl','well, Kevin checked')}
J=[]
for n,h in P.items(): open(f'{W}o/{n}.html','w').write(f'<meta charset=utf8><style>{a.css}</style>{h}');J.append([n,1080,1700])
json.dump(J,open(W+'o/j.json','w'));subprocess.run(['node',W+'s/shot.js'],check=True)
for n in list(P)+['car1','car2','car3','car4','tt1','tt2','sty-st','sty-co','sty-wl','ig-st','ig-rl','ig-co','ig-wl','ig-all']: Image.open(f'{W}o/{n}.png').convert('RGB').save(f'{W}o/{n}.jpg',quality=90)
