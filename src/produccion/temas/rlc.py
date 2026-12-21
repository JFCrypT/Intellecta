"""RC, RL y RLC serie: escalón ideal de 5 V, estados iniciales nulos."""
import json,math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from PIL import ImageDraw
from .revision import *
RAIZ=Path(__file__).resolve().parents[3]; CARPETA=RAIZ/'episodes/EP002/versiones/v0.7'; GUION=CARPETA/'subtitles/guion.srt'; CUES=cues(GUION); DURATION=CUES[-1][1]; HEAD=json.loads((CARPETA/'escenas.json').read_text())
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
def frame(t):
    i=min(len(CUES)-1,max(0,int(t/6))); f=np.clip(t/6-i,0,1); tipo='RC' if i<5 else 'RL' if i<8 else 'RLC'; im=escena(i).copy();d=ImageDraw.Draw(im)
    caja(d,(72,392,1008,458));txt(d,(96,413),f'{tipo} SERIE',30,TEAL,True);txt(d,(984,416),'ESCALÓN · 5 V',26,MUTED,anchor='ra');circuito(d,tipo)
    txt(d,(540,870), 'R = 2 Ω · C = 0,5 F' if tipo=='RC' else 'R = 2 Ω · L = 2 H' if tipo=='RL' else 'L = 2 H · C = 0,5 F · R = 1 Ω',26,MUTED,anchor='mm')
    st=5*f if tipo!='RLC' else 12*f; ts=np.linspace(0,st,160)
    if tipo=='RC':ys=rc(ts);label='TENSIÓN vC [V]';lim=(0,5);T=5; val=ys[-1];unit='V'
    elif tipo=='RL':ys=rl(ts);label='CORRIENTE i [A]';lim=(0,2.5);T=5;val=ys[-1];unit='A'
    else:ys=BAJA(ts)[0];label='TENSIÓN vC [V] · R = 1 Ω';lim=(0,10);T=12;val=ys[-1];unit='V'
    txt(d,(100,905),f'{val:.2f} {unit}',48,TEAL,True);txt(d,(980,915),f't = {st:.2f} s',30,MUTED,anchor='ra')
    if i>=11:
        for j,(name,order) in enumerate([('RC','1'),('RL','1'),('RLC','2')]):
            xx=72+j*315;caja(d,(xx,1040,xx+295,1338));txt(d,(xx+147,1100),name,40,WHITE,True,anchor='mm');txt(d,(xx+147,1215),order,86,TEAL,True,anchor='mm');txt(d,(xx+147,1290),'ORDEN',25,MUTED,anchor='mm')
    else:
        grafico(d,T,1040,ts,ys,lim,label)
        if i==10:
            pts=[(140+825*a/T,1285-179*b/10) for a,b in zip(ts,ALTA(ts)[0])];linea(d,pts,AMBER,5);txt(d,(982,1087),'R = 6 Ω',25,AMBER,anchor='ra')
    progreso(d,t,DURATION);return im
