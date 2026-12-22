"""RC, RL y RLC serie: escalón ideal de 5 V, estados iniciales nulos."""
import json,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from PIL import ImageDraw
from .revision import *
RAIZ=Path(__file__).resolve().parents[3]; CARPETA=RAIZ/'episodes/EP002/produccion'
GUION=CARPETA/'guion.srt'; CUES=cues(GUION); DURATION=CUES[-1][1]; HEAD=json.loads((CARPETA/'escenas.json').read_text(encoding='utf8'))
if len(HEAD) != len(CUES):
    raise ValueError('El guion y el plan visual de EP002 deben tener la misma cantidad de escenas.')
MINIMO_ESCENA=5.5
V=5.; R=2.; L=2.; C=.5; R_BAJA=1.; R_ALTA=6.
def rc(t):return V*(-np.expm1(-np.asarray(t)/(R*C)))
def rl(t):return V/R*(-np.expm1(-np.asarray(t)*R/L))
def rlc(r):
    s=solve_ivp(lambda t,z:[z[1]/C,(V-r*z[1]-z[0])/L],(0,12),[0,0],rtol=1e-10,atol=1e-12,dense_output=True);assert s.success;return s.sol
BAJA=rlc(R_BAJA); ALTA=rlc(R_ALTA)
@lru_cache(maxsize=14)
def escena(i):return base('EP. 002','02 / ELECTRÓNICA',HEAD[i]['titulo'],HEAD[i]['formula'],CUES[i][2])
def circuito(d,tipo,y=550):
    # Fuente ideal, R, L (si corresponde), C (si corresponde), retorno.
    x0,x1=180,890; bottom=y+290; linea(d,[(x0,y+100),(x0,y),(x1,y)],TEAL,5);linea(d,[(x0,y+170),(x0,bottom),(x1,bottom)],TEAL,5)
    linea(d,[(140,y+100),(220,y+100)],WHITE,8);linea(d,[(155,y+170),(205,y+170)],WHITE,8);txt(d,(125,y+135),'5 V',28,AMBER,anchor='rm')
    d.rectangle((325,y-28,525,y+28),fill='#0C1F2B');linea(d,[(325,y)]+[(340+j*18,y+(-1)**j*23) for j in range(10)]+[(525,y)],WHITE,6);txt(d,(425,y-65),'R',32,WHITE,True,anchor='mm')
    if tipo in ('RL','RLC'):
        d.rectangle((595,y-35,805,y+15),fill='#0C1F2B');
        for j in range(5):d.arc((595+j*42,y-31,637+j*42,y+31),180,360,fill=AMBER,width=6)
        txt(d,(700,y-65),'L',32,AMBER,True,anchor='mm')
    if tipo in ('RC','RLC'):
        linea(d,[(x1,y),(x1,y+115)],TEAL,5);linea(d,[(x1,y+165),(x1,bottom)],TEAL,5);linea(d,[(x1-60,y+115),(x1+60,y+115)],WHITE,9);linea(d,[(x1-60,y+165),(x1+60,y+165)],WHITE,9);txt(d,(x1-80,y+140),'C',32,TEAL,True,anchor='rm')
    else:linea(d,[(x1,y),(x1,bottom)],TEAL,5)
def paralelo(d):
    """Dos capacitores ideales en paralelo comparten una sola tensión."""
    teal, amber = TEAL, AMBER
    for xx, nombre in ((350,'C₁'),(700,'C₂')):
        linea(d,[(xx,550),(xx,662)],teal,5)
        linea(d,[(xx,722),(xx,840)],teal,5)
        for yy in (662,722):
            linea(d,[(xx-55,yy),(xx+55,yy)],WHITE,8)
        txt(d,(xx+78,691),nombre,36,WHITE,True,anchor='lm')
    for yy,signo in ((550,'+'),(840,'−')):
        linea(d,[(230,yy),(700,yy)],teal,5)
        for xx in (230,350,700):
            d.ellipse((xx-6,yy-6,xx+6,yy+6),fill=teal)
        txt(d,(199,yy),signo,36,amber,True,anchor='mm')
    txt(d,(540,880),'vC₁ = vC₂',34,teal,True,anchor='mm')
    txt(d,(540,937),'UNA TENSIÓN INDEPENDIENTE',27,MUTED,anchor='mm')

def frame(t, *, credito_musica=None):
    i=min(len(CUES)-1,max(0,int(t/6))); f=np.clip(t/6-i,0,1); tipo='RLC' if i==0 or i>=8 else 'RC' if i<5 else 'RL'; im=escena(i).copy();d=ImageDraw.Draw(im)
    caja(d,(72,392,1008,458))
    txt(d,(96,413),'EJEMPLO DE TOPOLOGÍA' if i==12 else f'{tipo} SERIE',30,TEAL,True)
    if i==12:
        paralelo(d)
    else:
        txt(d,(984,416),'ESCALÓN · 5 V',26,MUTED,anchor='ra')
        circuito(d,tipo)
    if i!=12:
        parametros = (
            'R = 2 Ω · C = 0,5 F' if tipo=='RC' else
            'R = 2 Ω · L = 2 H' if tipo=='RL' else
            'L = 2 H · C = 0,5 F' if i in (0,10) else
            'L = 2 H · C = 0,5 F · R = 1 Ω'
        )
        txt(d,(540,870),parametros,26,MUTED,anchor='mm')
    st=5*f if tipo!='RLC' else 12*f; ts=np.linspace(0,st,160)
    if tipo=='RC':ys=rc(ts);label='TENSIÓN vC [V]';lim=(0,5);T=5; val=ys[-1];unit='V'
    elif tipo=='RL':ys=rl(ts);label='CORRIENTE i [A]';lim=(0,2.5);T=5;val=ys[-1];unit='A'
    else:ys=BAJA(ts)[0];label='TENSIÓN vC [V] · R = 1 Ω';lim=(0,10);T=12;val=ys[-1];unit='V'
    if i<11:
        txt(d,(100,905),f'{val:.2f} {unit}',48,TEAL,True)
        txt(d,(980,915),f't = {st:.2f} s',30,MUTED,anchor='ra')
    if i==12:
        caja(d,(72,1040,1008,1338))
        txt(d,(540,1125),'2 CAPACITORES',36,WHITE,True,anchor='mm')
        txt(d,(540,1210),'1 ESTADO',63,TEAL,True,anchor='mm')
    elif i>=11:
        for j,(name,order) in enumerate([('RC','1'),('RL','1'),('RLC','2')]):
            xx=72+j*315;caja(d,(xx,1040,xx+295,1338));txt(d,(xx+147,1100),name,40,WHITE,True,anchor='mm');txt(d,(xx+147,1215),order,86,TEAL,True,anchor='mm');txt(d,(xx+147,1290),'ORDEN',25,MUTED,anchor='mm')
    else:
        grafico(d,T,1040,ts,ys,lim,label)
        if i in (0,10):
            pts=[(140+825*a/T,1285-179*b/10) for a,b in zip(ts,ALTA(ts)[0])]
            linea(d,pts,AMBER,5)
            px,py=pts[-1]
            d.ellipse((px-6,py-6,px+6,py+6),fill=AMBER)
            txt(d,(982,1057),'R = 6 Ω',25,AMBER,anchor='ra')
    if i==len(CUES)-1 and credito_musica:
        for j, linea_credito in enumerate(wrap(f'Música: {credito_musica}',936,23)):
            txt(d,(72,1720+j*28),linea_credito,23,MUTED)
    progreso(d,t,DURATION);return im
