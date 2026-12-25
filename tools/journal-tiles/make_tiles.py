"""Draw the journal tiles shown beside publications. See README.md in this folder.

    python3 tools/journal-tiles/make_tiles.py            # redraw every tile
    python3 tools/journal-tiles/make_tiles.py tran2025   # redraw one tile
"""
import math
import random
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[2] / "assets/img/publication_preview"

# Colors: teal, dark teal, cream, light teal, burnt orange, peach (accent on teal)
T, D, C, L, O, PEACH = "#0b6e75", "#083f45", "#f3e9d2", "#8cc7c3", "#c9744a", "#f0b48f"

# Typeface (from Google Fonts) and weight, matched on the start of the journal name
FONT = {
        "Nature":("Source Serif 4",700),
        "Cell Reports":("Arimo",700),
        "Neuron":("Arimo",700),
        "Molecular":("Open Sans",700),
        "Alz":("Libre Baskerville",700),
        "Glia":("Montserrat",700),
        "Journal":("Open Sans",700)}


# --- Drawings. Each returns SVG on a 330 x 440 canvas; the script centers it automatically. ---
def c(x,y,r,f,o=1,s=None,w=0): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" opacity="{o}"'+(f' stroke="{s}" stroke-width="{w}"' if s else '')+'/>'


def clusters(a,b,d):
    R=random.Random(4); o=''
    for x,y,n,s,f in[(95,300,60,24,a),(200,265,50,20,b),(245,345,55,22,d),(150,375,30,14,b)]:
        for _ in range(n): o+=c(R.gauss(x,s),R.gauss(y,s),4.5,f,.9)
    return o


def plaque(core,cell,n,seed=1,gap=0):
    R=random.Random(seed); o=c(165,300,34,core)+c(165,300,48,core,.35)
    for i in range(n):
        t=2*math.pi*i/n+R.uniform(-.1,.1); r=78+R.uniform(-6,8); x,y=165+r*math.cos(t),300+r*math.sin(t)
        for k in(-.5,.5): o+=f'<path d="M{x:.0f} {y:.0f}L{165+52*math.cos(t+k*.35):.0f} {300+52*math.sin(t+k*.35):.0f}" stroke="{cell}" stroke-width="4" stroke-linecap="round"/>'
        o+=c(x,y,10,cell)
    return o


def virus(a,b):
    o=c(165,300,44,a)
    for i in range(14):
        t=2*math.pi*i/14; o+=f'<path d="M{165+44*math.cos(t):.0f} {300+44*math.sin(t):.0f}L{165+66*math.cos(t):.0f} {300+66*math.sin(t):.0f}" stroke="{a}" stroke-width="5"/>'+c(165+72*math.cos(t),300+72*math.sin(t),8,b)
    return o


def replace(a,b):
    R=random.Random(3); return ''.join(c(50+i*46,220+j*46,15,b if R.random()<.08+.17*i else 'none',1,b if 0 else a,4) if 1 else '' for i in range(6) for j in range(4))


def net(a,b):
    o=''
    for i in range(-6,14): o+=f'<path d="M{i*34} 205L{i*34+190} 395M{i*34} 395L{i*34+190} 205" stroke="{a}" stroke-width="3" opacity=".75"/>'
    return f'<clipPath id="k"><circle cx="165" cy="300" r="92"/></clipPath><g clip-path="url(#k)">{o}</g>'+c(165,300,40,b)+c(165,300,92,'none',1,a,4)


def layers(a,b):
    o=''
    for i,y in enumerate((225,262,338,375)): o+=f'<path d="M0 {y}Q82 {y-26} 165 {y}T330 {y}" fill="none" stroke="{a}" stroke-width="{7 if i in(1,2) else 4}"/>'
    for x,y in[(30,292),(80,286),(130,296),(182,306),(232,312),(284,304),(150,345),(205,366),(255,352)]: o+=c(x,y,10,b)
    return o


def fronds(a,b):
    o=''
    for i in range(6):
        x=40+i*50; h=100+30*(i%3); o+=f'<path d="M{x} 395V{395-h+24}" stroke="{a}" stroke-width="4"/>'
        for j in range(4): o+=c(x-11,395-h+30+j*26,10,a,.95)+c(x+11,395-h+42+j*26,10,b,.95)
    return o


def lox(a,b): return f'<path d="M40 300H290" stroke="{a}" stroke-width="5"/><path d="M62 266L116 300L62 334Z M214 266L268 300L214 334Z" fill="{a}"/><rect x="136" y="278" width="58" height="44" rx="8" fill="{b}"/>'


def skin(a,b):
    o=f'<path d="M0 232Q82 214 165 232T330 232V262Q247 246 165 262T0 262Z" fill="{a}"/>'
    for i in range(6): o+=f'<rect x="{30+i*50}" y="{246}" width="13" height="{96+14*(i%2)}" rx="6.5" fill="{b}"/>'
    for y in(300,330,360,388): o+=f'<path d="M0 {y}Q55 {y-11} 110 {y}T220 {y}T330 {y}" fill="none" stroke="{a}" stroke-width="2.5" opacity=".55"/>'
    return o


# --- Tiles: (file name, journal, date line, background, text color, drawing) ---
TILES = [
    ("emerson2027","Nature Reviews Neuroscience","2027",D,C,"<g transform=\"translate(14,-22) scale(.95)\">"+clusters(L,O,C)+"</g>"),
    ("javonillo2026","Alzheimer’s &amp; Dementia","2026",T,C,virus(C,PEACH)),
    ("butler2026","Alzheimer’s &amp; Dementia","2026",L,D,plaque(O,D,5,2)),
    ("tran2025","Molecular Neurodegeneration","2025",C,D,plaque(O,T,12)),
    ("tsourmas2025","Nature Communications","2025",T,C,replace(C,PEACH)),
    ("barahona2025","Cell Reports","2025",D,C,net(L,O)),
    ("hohsfield2025","Neuron","2025",C,D,layers(T,O)),
    ("masters2025","Nature Communications","2025",L,D,"<g transform=\"translate(16,-6) scale(.9)\">"+fronds(D,T)+"</g>"),
    ("henningfield2025","Glia","2025",T,C,lox(C,PEACH)),
    ("kuan2024","Journal of Investigative Dermatology","2024",C,D,skin(T,O)),
    ("abstract2026","Alzheimer’s &amp; Dementia","Abstract, 2026",C,D,plaque(T,O,8,5)),
    ("abstract2025a","Alzheimer’s &amp; Dementia","Abstract, 2025",C,D,"<g transform=\"translate(14,-34) scale(.95)\">"+clusters(T,L,O)+"</g>"),
    ("abstract2025b","Alzheimer’s &amp; Dementia","Abstract, 2025",C,D,plaque(O,T,12))]

# Shrinks the journal name until its longest word fits on one line
FIT = """()=>{const h=document.querySelector('h1');let s=40;const c=document.createElement('canvas').getContext('2d'),cs=getComputedStyle(h);
const words=h.textContent.split(' ');for(;s>18;s-=.5){c.font=cs.fontWeight+' '+s+'px '+cs.fontFamily;if(Math.max(...words.map(w=>c.measureText(w).width))<=280)break}
h.style.fontSize=s+'px';return [h.textContent,s,cs.fontFamily,document.fonts.check(cs.fontWeight+' 20px '+cs.fontFamily),h.scrollWidth<=h.clientWidth,Math.round(h.getBoundingClientRect().height/s/1.1)].join(' | ')}"""

# Centers the drawing between the journal name and the date
PLACE = """()=>{const a=document.querySelector('#art'),r=()=>{const e=[...a.querySelectorAll('circle,path,rect')].filter(x=>!x.closest('clipPath')&&!(x.parentNode.getAttribute&&x.parentNode.getAttribute('clip-path'))).map(x=>x.getBoundingClientRect());return [Math.min(...e.map(b=>b.top)),Math.max(...e.map(b=>b.bottom))]};
const top=document.querySelector('h1').getBoundingClientRect().bottom+22,bot=document.querySelector('p').getBoundingClientRect().top-38;let [y0,y1]=r();const s=Math.min(1,(bot-top)/(y1-y0)),wide=a.getBoundingClientRect().width>325;
const cy=(y0+y1)/2,ty=(top+bot)/2;a.setAttribute('transform',`translate(165 ${ty}) scale(${wide?1:s} ${s}) translate(-165 ${-cy})`);[y0,y1]=r();
return 'scale '+s.toFixed(2)+' art '+Math.round(y0)+'-'+Math.round(y1)+' title '+Math.round(top-22)+' date '+Math.round(bot+38)}"""


def main():
    wanted = set(sys.argv[1:])
    unknown = wanted - {tile[0] for tile in TILES}
    if unknown:
        sys.exit(f"No tile named: {', '.join(sorted(unknown))}")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        g = browser.new_page(viewport={"width": 330, "height": 440})
        for key, n, y, bg, fg, art in TILES:
            if wanted and key not in wanted:
                continue
            fam, wt = next((f for start, f in FONT.items() if n.startswith(start)), ("Source Serif 4", 700))
            g.set_content(
                f'''<link href="https://fonts.googleapis.com/css2?family={fam.replace(' ','+')}:wght@{wt}&family=Roboto:wght@500&display=block" rel="stylesheet"><style>*{{margin:0}}body{{width:330px;height:440px;background:{bg};color:{fg};position:relative;overflow:hidden}}svg{{position:absolute;inset:0}}h1{{position:absolute;left:24px;top:22px;width:285px;font:{wt} 40px/1.1 "{fam}",serif;hyphens:none}}p{{position:absolute;left:24px;bottom:14px;font:500 21px Roboto,sans-serif}}</style><svg width="330" height="440" viewBox="0 0 330 440"><g id="art">{art}</g></svg><h1>{n}</h1><p>{y}</p>''',
                wait_until="networkidle",
            )
            g.evaluate("document.fonts.ready")
            g.evaluate(FIT)
            g.evaluate(PLACE)
            g.screenshot(path=str(OUT / f"{key}.png"))
            print("drew", key)
        browser.close()


if __name__ == "__main__":
    main()
