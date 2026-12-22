"""Elementos visuales compartidos por las revisiones EP001 y EP002."""
from functools import lru_cache
from PIL import ImageDraw
from .rc import W,H,FPS,fondo,txt,wrap,caja,linea,fuente,WHITE,TEAL,AMBER,MUTED,DIM
from src.voz.montaje import marca
from .marca_visual import aplicar_marca

def cues(guion):
    return [(i*6,(i+1)*6,' '.join(b.splitlines()[2:])) for i,b in enumerate(guion.read_text(encoding='utf8').strip().split('\n\n'))]

def base(episodio,area,head,sub,cap):
    im=fondo(); aplicar_marca(im); d=ImageDraw.Draw(im)
    d.rectangle((640,95,1010,160),fill='#0C1F2B');txt(d,(1007,119),area,25,MUTED,anchor='ra')
    d.rectangle((680,1640,1010,1700),fill='#0C1F2B');txt(d,(1008,1657),episodio,23,MUTED,anchor='ra')
    size=60
    while fuente(size,True).getlength(head)>920:size-=1
    txt(d,(72,218),head,size,bold=True)
    for j,s in enumerate(wrap(sub,910,34)):txt(d,(72,300+j*42),s,34,TEAL)
    caja(d,(72,1390,930,1598),'#081923')
    lines=wrap(cap,780,42)
    for j,s in enumerate(lines):txt(d,(501,1494+(j-(len(lines)-1)/2)*50),s,42,anchor='mm')
    return im

def progreso(d,t,total):
    linea(d,[(72,1629),(930,1629)],DIM,3);linea(d,[(72,1629),(72+858*min(1,t/total),1629)],TEAL,5)

def grafico(d,x,y,ts,ys,lim,etiqueta,color=TEAL):
    caja(d,(72,y,1008,y+290),'#0B202B');txt(d,(96,y+17),etiqueta,27,MUTED,True)
    x0,x1=140,965; y0,y1=y+245,y+66
    for j in range(5):
        xx=x0+(x1-x0)*j/4;linea(d,[(xx,y1),(xx,y0)],DIM,1)
    def p(a,b):return (x0+(x1-x0)*a/x,y0-(y0-y1)*(b-lim[0])/(lim[1]-lim[0]))
    if lim[0]<=0<=lim[1]:linea(d,[p(0,0),p(x,0)],MUTED,2)
    for v in lim:
        _,yy=p(0,v);txt(d,(130,yy),f'{v:g}',20,MUTED,anchor='rm')
    pts=[p(a,b) for a,b in zip(ts,ys)];linea(d,pts,color,5);px,py=pts[-1];d.ellipse((px-6,py-6,px+6,py+6),fill=color)
    txt(d,(140,y+263),'0 s',23,MUTED);txt(d,(965,y+263),f'{x:g} s',23,MUTED,anchor='ra')
