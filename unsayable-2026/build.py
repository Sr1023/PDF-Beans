"""Builds print.html (56x76 mm cards, 9 per US Letter sheet) and index.html (the browsable page) from cards.txt."""
import json,random,html,base64,sys
font=base64.b64encode(open(sys.argv[1],'rb').read()).decode()
CAT={'S':('Movies & TV','#ff8a66'),'M':('Music','#ffa9cf'),'C':('People & places','#ffd23f'),'I':('Internet','#74d8c0'),
     'P':('Sports','#8fbcff'),'N':('News & tech','#c3b1fa'),'F':('Food & style','#b9de5b')}
cards=[]
for l in open('cards.txt',encoding='utf8'):
    c,w,f,n=l.rstrip('\n').split('|'); cards.append([c,w,[x.strip('"') if x.startswith('"') else x for x in f.split(',')],n])

FACE="@font-face{font-family:Gabarito;font-weight:400 900;src:url(data:font/woff2;base64,"+font+") format('woff2')}"
CARD="""
.card{container-type:inline-size;aspect-ratio:56/76;background:#fff;color:#17201c;font-family:Gabarito,'Trebuchet MS',sans-serif;position:relative;overflow:hidden}
.in{position:absolute;inset:0;padding:6cqw 6.5cqw 5.5cqw;display:flex;flex-direction:column;box-sizing:border-box}
.bub{background:var(--c);border-radius:7cqw;height:34cqw;flex:none;display:flex;align-items:center;justify-content:center;text-align:center;padding:0 4cqw;position:relative;font-weight:800;line-height:1.02;margin-bottom:9.5cqw}
.bub::after{content:"";position:absolute;left:11cqw;bottom:-6.2cqw;width:11cqw;height:6.6cqw;background:var(--c);clip-path:polygon(0 0,100% 0,12% 100%)}
.no{list-style:none;margin:0;padding:0;font-weight:600;line-height:1}
.no li{display:flex;align-items:center;gap:3.2cqw;height:11cqw;white-space:nowrap}
.no svg{width:4.6cqw;height:4.6cqw;flex:none;stroke:#17201c;stroke-width:3.4;stroke-linecap:round}
.why{margin:auto 0 0;font-size:4.7cqw;line-height:1.2;font-weight:450;text-wrap:balance}
.why b{display:block;font-weight:700}
"""
X='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 2 10 10M10 2 2 10"/></svg>'
def fit(w):
    """font size in % of card width so the word fits the bubble in at most 3 lines"""
    for s10 in range(140,50,-2):
        s=s10/10; maxc=78/(0.56*s); lines=1;cur=0;ok=True
        for t in w.split():
            if len(t)>maxc: ok=False;break
            if cur and cur+1+len(t)>maxc: lines+=1;cur=len(t)
            else: cur+=len(t)+(1 if cur else 0)
        if ok and lines*s*1.02<=30: return s
    return 5
def card(c):
    e=html.escape; k,w,f,n=c
    li=''.join(f'<li style="font-size:{min(8.3,76/(0.53*len(x))):.1f}cqw">{X}<span>{e(x)}</span></li>' for x in f)
    return f'<div class="in" style="--c:{CAT[k][1]}"><div class="bub" style="font-size:{fit(w)}cqw">{e(w)}</div><ul class="no">{li}</ul><p class="why"><b>{e(CAT[k][0])}</b>{e(n)}</p></div>'

order=cards[:]; random.Random(2026).shuffle(order)
marks=''
for x in (0,56,112,168): marks+=f'<i style="left:{x}mm;top:-9mm;width:0;height:7mm;border-left:.25mm solid #000"></i><i style="left:{x}mm;bottom:-9mm;width:0;height:7mm;border-left:.25mm solid #000"></i>'
for y in (0,76,152,228): marks+=f'<i style="top:{y}mm;left:-9mm;height:0;width:7mm;border-top:.25mm solid #000"></i><i style="top:{y}mm;right:-9mm;height:0;width:7mm;border-top:.25mm solid #000"></i>'
pages=''.join('<section><div class="g">'+marks+''.join(f'<div class="card">{card(c)}</div>' for c in order[i:i+9])+'</div></section>' for i in range(0,len(order),9))
open('print.html','w',encoding='utf8').write(f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Unsayable 2026 print sheets</title><style>{FACE}{CARD}
@page{{size:215.9mm 279.4mm;margin:0}}html,body{{margin:0;-webkit-print-color-adjust:exact}}
section{{width:215.9mm;height:279.4mm;position:relative;break-after:page;overflow:hidden}}section:last-child{{break-after:auto}}
.g{{position:absolute;left:23.95mm;top:25.7mm;width:168mm;height:228mm;display:grid;grid-template-columns:repeat(3,56mm);grid-template-rows:repeat(3,76mm)}}
.g .card{{width:56mm;height:76mm;aspect-ratio:auto}}.g .card::after{{content:"";position:absolute;inset:0;outline:.1mm dashed #9aa5a0;outline-offset:-.05mm}}
.g i{{position:absolute}}</style>{pages}</html>""")

tpl=open('page.html',encoding='utf8').read()
data=json.dumps([[k,w,f,n,card([k,w,f,n])] for k,w,f,n in cards],ensure_ascii=False).replace('</','<\\/')
cats=json.dumps({k:v for k,v in CAT.items()},ensure_ascii=False)
open('index.html','w',encoding='utf8').write(tpl.replace('/*FACE*/',FACE).replace('/*CARD*/',CARD).replace('"__CARDS__"',data).replace('"__CATS__"',cats).replace('__N__',str(len(cards))))
