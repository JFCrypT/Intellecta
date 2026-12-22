"""Intellecta: plantilla común de láminas técnicas, 1080x1350, export PNG.
Los diagramas y fórmulas se trazan con código, no con imágenes generativas.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math, os
ROOT=Path(__file__).resolve().parent; WS=ROOT.parent
W,H=1080,1350
BG="#0B202B"; PANEL="#102D3A"; BORDER="#28505B"; FG="#F6F2E8"; MUTED="#A8BDC6"; TEAL="#13D8C8"; BLUE="#6AC7F8"; GOLD="#F3B85A"; RED="#FF8993"
FONT_DIR=Path(os.getenv("INTELLECTA_FONT_DIR", str(WS/"assets/fonts")))
LOGO=WS/"assets/identidad/Intellecta_Imagen_Perfil.png"
def font(size=31,bold=False):
    p=FONT_DIR/("Inter-Bold.otf" if bold else "Inter-Regular.otf")
    if not p.exists(): p=FONT_DIR/("Inter_700Bold.ttf" if bold else "Inter_400Regular.ttf")
    return ImageFont.truetype(str(p),size)
def text(draw,xy,s,size=30,color=FG,bold=False,anchor=None):
    draw.text(xy,s,font=font(size,bold),fill=color,anchor=anchor)
def wrapped(draw,xy,s,maxw,size=31,color=FG,bold=False,spacing=7):
    f=font(size,bold);lines=[]
    for para in s.split("\n"):
        line=""
        for word in para.split():
            cand=(line+" "+word).strip()
            if draw.textlength(cand,font=f)>maxw and line:lines.append(line);line=word
            else:line=cand
        lines.append(line)
    x,y=xy
    for l in lines:
        text(draw,(x,y),l,size,color,bold)
        y+=size+spacing
    return y
def box(draw,rect,title=None,accent=TEAL):
    draw.rounded_rectangle(rect,radius=24,fill=PANEL,outline=BORDER,width=2)
    if title:text(draw,(rect[0]+25,rect[1]+22),title,29,accent,True)
def line(draw,p,q,color=TEAL,width=4):
    draw.line([p,q],fill=color,width=width)
def arrow(draw,p,q,color=TEAL,width=4,head=13):
    line(draw,p,q,color,width);a=math.atan2(q[1]-p[1],q[0]-p[0])
    draw.polygon([q,(q[0]-head*math.cos(a-.52),q[1]-head*math.sin(a-.52)),(q[0]-head*math.cos(a+.52),q[1]-head*math.sin(a+.52))],fill=color)
def page(cs,title,subtitle,index,total,category="GUÍA TÉCNICA"):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    logo=Image.open(LOGO).convert("RGB").crop((300,265,950,990)).resize((41,46),Image.Resampling.LANCZOS)
    im.paste(logo,(60,43));text(d,(115,51),"INTELLECTA",25,FG,True)
    text(d,(1020,55),f"{cs} / {category}",20,MUTED,True,"ra")
    line(d,(60,108),(1020,108),BORDER,2)
    # title one line where it fits; otherwise wrap to two lines and shorten title at source.
    size=50
    while d.textlength(title,font=font(size,True))>960 and size>34:size-=2
    assert d.textlength(title,font=font(size,True))<=960
    text(d,(60,135),title,size,FG,True)
    text(d,(60,204),subtitle,27,TEAL,False)
    line(d,(60,1272),(1020,1272),BORDER,2)
    text(d,(60,1290),"CONOCIMIENTO EN MOVIMIENTO",19,MUTED,True)
    text(d,(1020,1290),f"{index:02}/{total:02}",22,TEAL,True,"ra")
    return im,d
def export(im,cs,i,folder=None):
    folder=Path(folder or ROOT/cs);folder.mkdir(parents=True,exist_ok=True)
    p=folder/f"{cs}_{i:02}.png";assert im.size==(W,H);im.save(p,optimize=True)
    return p
