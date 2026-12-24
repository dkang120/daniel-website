import math
G,M,P,L,C,Y,MINT='#205b31','#ff0088','#ffd3e6','#cfc8f7','#fdf4ea','#d8f20f','#bbe2b9'
def star(cx,cy,R,r,n,fill,rot=0):
    pts=[]
    for i in range(n*2):
        a=math.pi*i/n+rot;q=R if i%2==0 else r;pts.append(f'{cx+q*math.sin(a):.1f},{cy-q*math.cos(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'
def cherry():
    c=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e4002f"/><path d="M{x-r*.95} {y+r*.2}A{r} {r} 0 0 0 {x+r*.95} {y+r*.25}A{r*1.15} {r} 0 0 1 {x-r*.95} {y+r*.2}Z" fill="#a80028"/><ellipse cx="{x-r*.38}" cy="{y-r*.42}" rx="{r*.24}" ry="{r*.15}" transform="rotate(-35 {x-r*.38} {y-r*.42})" fill="#fff"/><path d="M{x-r*.3} {y-r*.88}Q{x} {y-r*.6} {x+r*.3} {y-r*.88}" fill="none" stroke="#a80028" stroke-width="5" stroke-linecap="round"/>'
    return f'<path d="M62 118C66 78 92 40 132 22M140 126C142 84 138 50 132 22" fill="none" stroke="{G}" stroke-width="7" stroke-linecap="round"/><path d="M132 22C150 0 184 2 198 20C184 42 152 44 132 22Z" fill="#4fa35a"/><path d="M136 22C156 16 176 16 192 20" stroke="{G}" stroke-width="3" fill="none" stroke-linecap="round"/>'+c(58,148,42)+c(142,158,42)
def citrus(rind,pith,flesh,n=9):
    s=f'<circle cx="100" cy="100" r="96" fill="{rind}"/><circle cx="100" cy="100" r="84" fill="{pith}"/>'
    for i in range(n):
        a=2*math.pi*i/n;b=2*math.pi/n
        p=lambda t,q:(100+q*math.cos(t),100+q*math.sin(t))
        m=a+b/2;x0,y0=p(m,12);x1,y1=p(a+.07,74);x2,y2=p(a+b-.07,74)
        s+=f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}A74 74 0 0 1 {x2:.1f} {y2:.1f}Z" fill="{flesh}" stroke="{flesh}" stroke-width="6" stroke-linejoin="round"/>'
        hx,hy=p(m,52);s+=f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="9" ry="3.6" transform="rotate({math.degrees(m):.0f} {hx:.1f} {hy:.1f})" fill="#fff" opacity=".55"/>'
    return s
def rasp():
    s=''
    rows=[(66,[62,100,138]),(96,[46,82,118,154]),(126,[62,100,138]),(154,[80,120]),(176,[100])]
    for y,xs in rows:
        for x in xs: s+=f'<circle cx="{x}" cy="{y}" r="23" fill="#f0327f"/><circle cx="{x}" cy="{y+3}" r="19" fill="#ff5c9c"/><ellipse cx="{x-7}" cy="{y-7}" rx="6" ry="4" fill="#fff" opacity=".85"/>'
    return s+f'<path d="M100 52C78 58 56 50 48 34C68 28 88 34 100 50C100 30 98 18 108 6C120 18 116 34 104 50C118 34 138 28 154 36C144 54 122 58 100 52Z" fill="#3f9a4c"/>'
def mint(): return '<path d="M100 190C98 150 96 120 100 90" stroke="#205b31" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M100 96C60 70 62 26 100 6C138 26 140 70 100 96Z" fill="#4fb35c"/><path d="M98 132C66 142 34 128 24 98C56 88 90 102 98 132Z" fill="#3f9a4c"/><path d="M102 132C134 142 166 128 176 98C144 88 110 102 102 132Z" fill="#3f9a4c"/><path d="M100 90V26M94 126C76 114 58 106 40 102M106 126C124 114 142 106 160 102" stroke="#205b31" stroke-width="3" fill="none" stroke-linecap="round"/>'
def spark(f='#fff'): return f'<path d="M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z" fill="{f}"/>'
SY={'cherry':(200,204,cherry()),'orange':(200,200,citrus('#ff7a00','#fff0d6','#ff9d2e')),'lemon':(200,200,citrus('#f7cf00','#fffbe0','#ffe14a')),'lime':(200,200,citrus('#4fa83d','#f1fbe3','#9bd65a')),'rasp':(200,204,rasp()),'mint':(200,196,mint()),'spark':(100,100,spark('currentColor'))}
def use(k,x,y,w,rot=0): 
    W,H,_=SY[k];return f'<g transform="translate({x} {y}) rotate({rot}) scale({w/W:.3f}) translate({-W/2} {-H/2})"><use href="#{k}"/></g>'
_n=[0]
def drink(kind,top,bot,garn='',ice=True,straw=None,surface=None):
    _n[0]+=1;i=f'd{_n[0]}'
    sh={'high':('M66 60L174 60L164 288Q163 304 147 304L93 304Q77 304 76 288Z',92,'M66 60H174'),
        'rocks':('M48 120L192 120L182 284Q181 304 161 304L79 304Q59 304 58 284Z',148,''),
        'coupe':('M34 96L206 96C204 156 170 186 120 186C70 186 36 156 34 96Z',112,''),
        'wine':('M62 40L178 40C196 130 178 200 120 200C62 200 44 130 62 40Z',84,'')}[kind]
    d,ly,_=sh;stem=''
    if kind in('coupe','wine'):
        y=186 if kind=='coupe' else 200
        stem=f'<path d="M120 {y-4}V296" stroke="#fff" stroke-width="9" opacity=".9"/><ellipse cx="120" cy="300" rx="50" ry="9" fill="#fff" opacity=".95"/>'
    s=f'<defs><clipPath id="{i}"><path d="{d}"/></clipPath><linearGradient id="{i}g" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
    if straw: s+=f'<path d="M132 {ly+90}L176 6" stroke="{straw}" stroke-width="11" stroke-linecap="round"/><path d="M132 {ly+90}L176 6" stroke="#fff" stroke-width="11" stroke-dasharray="9 13"/>'
    s+=stem+f'<path d="{d}" fill="#fff" opacity=".42"/><g clip-path="url(#{i})"><rect x="0" y="{ly}" width="240" height="230" fill="url(#{i}g)"/>'
    if ice:
        for x,y,r in((78,ly+4,-12),(126,ly-4,14),(100,ly+44,24),(146,ly+48,-8)): s+=f'<rect x="{x-19}" y="{y}" width="40" height="40" rx="9" transform="rotate({r} {x} {y+20})" fill="#fff" opacity=".4"/><path d="M{x-8} {y+10}h12" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8" transform="rotate({r} {x} {y+20})"/>'
    if surface: s+=f'<path d="M0 {ly}H240V{ly+34}C200 {ly+58} 170 {ly+20} 130 {ly+42}S50 {ly+60} 0 {ly+30}Z" fill="{surface}"/>'
    for x,y,r in((92,250,4),(118,226,6),(146,262,4),(134,200,3.5),(104,196,3),(156,232,3)):
        if kind in('coupe','wine'): y=y-80
        s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>'
    hl={'high':'M82 84L90 270','rocks':'M66 142L74 270','coupe':'M50 112C56 140 72 158 92 168','wine':'M70 62C62 110 68 150 88 176'}[kind]
    return s+f'</g><path d="{d}" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="{hl}" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".9"/>'+garn
def D():
    return {
    'dirty':drink('high','#ff4f8f','#e0003f',use('lime',66,66,70,-10)+use('cherry',158,54,76,8),straw=Y),
    'fizz':drink('high','#ffc0da','#ff4d94',use('rasp',150,52,62,14)+use('mint',92,40,74,-14)),
    'cream':drink('rocks','#ff9a2e','#ff7a00',use('orange',184,112,92,0),surface='#fff3e2'),
    'office':drink('coupe','#ff6fa6','#e4124f',use('cherry',150,92,62,10)+use('lemon',44,92,60),ice=False),
    'spritz':drink('wine','#ffb347','#ff6a13',use('orange',168,52,96,0)),
    'mule':drink('rocks','#ffd0de','#f04a86',use('lime',58,112,84,-8)+use('rasp',150,116,54,10)+use('mint',178,96,66,20)),
    }
def svg(k,cls='',extra=''): W,H,_=SY[k];return f'<svg class="{cls}" viewBox="0 0 {W} {H}" aria-hidden="true" {extra}><use href="#{k}"/></svg>'
SYMS='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join(f'<symbol id="{k}" viewBox="0 0 {v[0]} {v[1]}" overflow="visible">{v[2]}</symbol>' for k,v in SY.items())+'</svg>'
SYMS=SYMS.replace('<symbol','<g').replace('</symbol>','</g>').replace('overflow="visible"','')
SYMS=__import__('re').sub(r' viewBox="0 0 \d+ \d+" >','>',SYMS).replace('<g id','<g id')
SYMS=SYMS.replace('aria-hidden="true">','aria-hidden="true"><defs>',1).replace('</svg>','</defs></svg>')
