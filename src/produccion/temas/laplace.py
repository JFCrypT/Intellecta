"""EP011: transformada unilateral y RC ideal con RC=1 s, entrada escalón 1 V."""
import json
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import ImageDraw
from .revision import *

RAIZ=Path(__file__).resolve().parents[3]
CARPETA=RAIZ/'episodes/EP011/versiones/v0.8'
GUION=CARPETA/'subtitles/guion.srt'
CUES=cues(GUION); DURATION=CUES[-1][1]; MINIMO_ESCENA=5.5
HEAD=json.loads((CARPETA/'escenas.json').read_text())
TAU=1.

def señal(t): return np.exp(-np.asarray(t))
def escalon(t): return -np.expm1(-np.asarray(t)/TAU)
def transferencia(s): return 1/(1+TAU*np.asarray(s))

@lru_cache(maxsize=12)
def escena(i):
    im=base('EP. 011','03 / MATEMÁTICAS',HEAD[i]['titulo'],HEAD[i]['formula'],CUES[i][2]);d=ImageDraw.Draw(im)
    d.rectangle((72,1640,665,1700),fill='#0C1F2B');txt(d,(72,1657),'EJEMPLO MATEMÁTICO · RC IDEAL',23,MUTED)
    return im

def plot(d,box,x,y,xlim,ylim,etiqueta,xlabel,color=TEAL):
    a,b,c,e=box;caja(d,box,'#0B202B');txt(d,(a+24,b+20),etiqueta,29,MUTED,True)
    l,r=a+78,c-38;top,bot=b+85,e-65
    def xy(xx,yy):return (l+(r-l)*(xx-xlim[0])/(xlim[1]-xlim[0]),bot-(bot-top)*(yy-ylim[0])/(ylim[1]-ylim[0]))
    for q in np.linspace(*xlim,5):
        xx,_=xy(q,0);linea(d,[(xx,top),(xx,bot)],DIM,1);txt(d,(xx,bot+18),f'{q:g}',22,MUTED,anchor='mm')
    for q in np.linspace(*ylim,3):
        _,yy=xy(0,q);linea(d,[(l,yy),(r,yy)],DIM,1);txt(d,(l-9,yy),f'{q:g}',22,MUTED,anchor='rm')
    if len(x)>1:
        pts=[xy(xx,yy) for xx,yy in zip(x,y)];linea(d,pts,color,5);px,py=pts[-1];d.ellipse((px-6,py-6,px+6,py+6),fill=color)
    txt(d,(r,e-7),xlabel,22,MUTED,anchor='rs')

def plano(d,sigma,omega):
    caja(d,(72,860,1008,1350),'#0B202B');txt(d,(96,880),'PLANO s · σ + jω',29,MUTED,True)
    x0,y0=530,1115; sx,sy=140,54
    linea(d,[(130,y0),(950,y0)],MUTED,3);linea(d,[(x0,940),(x0,1300)],MUTED,3)
    txt(d,(945,y0-28),'σ',26,MUTED,anchor='ra');txt(d,(x0+20,943),'jω',26,MUTED)
    for j in (-2,-1,1,2):txt(d,(x0+j*sx,y0+28),str(j),22,MUTED,anchor='mm')
    for j in (-3,3):txt(d,(x0-15,y0-j*sy),str(j),22,MUTED,anchor='rm')
    # Polo real −1. ROC a la derecha de −1 para e^−t u(t).
    xp=x0-sx;linea(d,[(xp-12,y0-12),(xp+12,y0+12)],AMBER,5);linea(d,[(xp-12,y0+12),(xp+12,y0-12)],AMBER,5)
    txt(d,(xp,y0-38),'polo −1',24,AMBER,anchor='mm')
    x,y=x0+sigma*sx,y0-omega*sy;d.ellipse((x-10,y-10,x+10,y+10),fill=TEAL);txt(d,(x+20,y-25),'s',25,TEAL)

def frame(t):
    i=min(11,max(0,int(t/6)));f=float(np.clip(t/6-i,0,1));im=escena(i).copy();d=ImageDraw.Draw(im)
    top=(72,410,1008,820);bottom=(72,860,1008,1350)
    ts=np.linspace(0,max(.02,5*f),160)
    if i<=4:
        sigma=0.25+1.5*f if i==2 else 0.;omega=3*f if i in (2,3,4) else 0.
        plot(d,top,ts,señal(ts),(0,5),(0,1),'SEÑAL f(t)','t [s]')
        if i==2:
            x=np.linspace(0,5,220);plot(d,bottom,x,np.exp(-(1+sigma)*x)*np.cos(omega*x),(0,5),(-1,1),'PARTE REAL DEL INTEGRANDO','t [s]',AMBER)
        else:plano(d,sigma,omega)
    elif i in (5,6,7,8,11):
        plot(d,top,ts,escalon(ts),(0,5),(0,1),'RESPUESTA AL ESCALÓN · RC=1 s','t [s]')
        plano(d,0.,3*f)
    else:
        omega=np.linspace(0,max(.02,8*f),180)
        plot(d,top,omega,abs(transferencia(1j*omega)),(0,8),(0,1),'MAGNITUD |H(jω)|','ω [rad/s]',AMBER)
        plot(d,bottom,ts,escalon(ts),(0,5),(0,1),'RESPUESTA AL ESCALÓN · 1 V','t [s]')
    progreso(d,t,DURATION);return im
