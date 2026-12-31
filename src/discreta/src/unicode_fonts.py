"""True Unicode font coverage, failing closed for any unsupported character.
Inter preserves the house style; DejaVu / Noto Math cover Greek and maths.
All PDF fonts are embedded, including fallback runs.
"""
from functools import lru_cache
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import ImageFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as RLTTFont
REG=[('InterR','/usr/share/fonts/truetype/artifacts/inter/Inter_400Regular.ttf'),('DejaVuR','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),('MathR','/usr/share/fonts/truetype/noto/NotoSansMath-Regular.ttf'),('SymbolsR','/usr/share/fonts/truetype/noto/NotoSansSymbols2-Regular.ttf')]
BOLD=[('InterB','/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'),('DejaVuB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),*REG[2:]]
@lru_cache(maxsize=None)
def cmap(path):return set(TTFont(path).getBestCmap())
def runs(s,bold=False):
    s=str(s);out=[]
    for ch in s:
        if ch=='\n':raise ValueError('split lines before drawing')
        match=next(((name,path)for name,path in BOLD if ord(ch)in cmap(path)),None) if bold else next(((name,path)for name,path in REG if ord(ch)in cmap(path)),None)
        if match is None:raise ValueError(f'No glyph U+{ord(ch):04X}: {ch!r} in {s!r}')
        if out and out[-1][0]==match:out[-1]=(match,out[-1][1]+ch)
        else:out.append((match,ch))
    return out
@lru_cache(maxsize=200)
def pilfont(path,size):return ImageFont.truetype(path,int(size))
def measure(draw,s,size,bold=False):
    return sum(draw.textlength(t,font=pilfont(p,size))for (_,p),t in runs(s,bold))
def draw_pil(draw,xy,s,size,fill,bold=False,anchor='lt'):
    x,y=xy;parts=runs(s,bold);w=measure(draw,s,size,bold)
    if anchor.startswith('m'):x-=w/2
    elif anchor.startswith('r'):x-=w
    # PIL's baseline anchor protects mixed-font alignment.
    base=pilfont((BOLD if bold else REG)[0][1],size)
    if anchor.endswith('m'):y+=((base.getmetrics()[0]-base.getmetrics()[1])/2)
    elif anchor.endswith('a'):y+=base.getmetrics()[0]
    else:y+=base.getbbox('Á',anchor='ls')[3]-base.getbbox('Á',anchor='ls')[1]
    for (_,p),t in parts:
        f=pilfont(p,size);draw.text((x,y),t,font=f,fill=fill,anchor='ls');x+=draw.textlength(t,font=f)
def register():
    for name,path in REG+BOLD:
        if name not in pdfmetrics.getRegisteredFontNames():pdfmetrics.registerFont(RLTTFont(name,path))
def pdf_width(s,size,bold=False):
    return sum(pdfmetrics.stringWidth(t,n,size)for (n,_),t in runs(s,bold))
def pdf_draw(c,x,y,s,size,bold=False,align='left'):
    w=pdf_width(s,size,bold)
    if align=='center':x-=w/2
    elif align=='right':x-=w
    for (name,_),t in runs(s,bold):
        c.setFont(name,size);c.drawString(x,y,t);x+=pdfmetrics.stringWidth(t,name,size)
def pdf_wrap(s,size,bold=False,max_width=760):
    line='';out=[]
    for word in str(s).split():
        q=(line+' '+word).strip()
        if line and pdf_width(q,size,bold)>max_width:out.append(line);line=word
        else:line=q
        # hard-wrap exceptionally long URL or formula, never clip.
        while pdf_width(line,size,bold)>max_width:
            j=1
            while j<len(line) and pdf_width(line[:j+1],size,bold)<=max_width:j+=1
            out.append(line[:j]);line=line[j:]
    if line:out.append(line)
    return out
