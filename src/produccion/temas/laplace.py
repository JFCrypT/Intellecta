"""EP011 v0.9: la matemática ocupa el centro de cada escena."""
import json
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
from matplotlib import rc_context
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from io import BytesIO
from .revision import *

RAIZ=Path(__file__).resolve().parents[3]
CARPETA=RAIZ/'episodes/EP011/versiones/v0.9'
GUION=CARPETA/'subtitles/guion.srt'
CUES=cues(GUION); DURATION=CUES[-1][1]; MINIMO_ESCENA=6.
HEAD=json.loads((CARPETA/'escenas.json').read_text())
TAU=1.

def señal(t): return np.exp(-np.asarray(t))
def escalon(t): return -np.expm1(-np.asarray(t)/TAU)
def transferencia(s): return 1/(1+TAU*np.asarray(s))

# Mathtext genera fracciones, integrales y subíndices reales, no texto Unicode diminuto.
FORMULAS = [
    [r"RC\frac{dv_C}{dt}+v_C=v_s",r"(RCs+1)V_C=V_s"],
    [r"F(s)=\mathcal{L}\{f(t)\}",r"F(s)=\int_0^\infty f(t)e^{-st}\,dt"],
    [r"s=\sigma+j\omega",r"e^{-st}=e^{-\sigma t}e^{-j\omega t}"],
    [r"f(t)=e^{-at},\quad t\geq0",r"F(s)=\int_0^\infty e^{-(s+a)t}dt",r"F(s)=\frac{1}{s+a},\quad\mathrm{Re}(s)>-a"],
    [r"\mathcal{L}\{f'\}=sF(s)-f(0^+)",r"\mathcal{L}\{f''\}=s^2F-sf(0^+)-f'(0^+)",r"\mathcal{L}\{f^{(n)}\}=s^nF(s)"],
    [r"v_s=Ri+v_C",r"i=C\frac{dv_C}{dt}",r"RC\frac{dv_C}{dt}+v_C=v_s"],
    [r"RC[sV_C-v_C(0^+)]+V_C=V_s",r"v_C(0^+)=0",r"RCsV_C+V_C=V_s"],
    [r"(RCs+1)V_C=V_s",r"V_C(s)=\frac{V_s(s)}{RCs+1}",r"H(s)=\frac{V_C(s)}{V_s(s)}=\frac{1}{RCs+1}"],
    [r"v_s(t)=1\cdot u(t)\ [\mathrm{V}]",r"V_s(s)=\frac{1}{s}",r"V_C(s)=\frac{1}{s(s+1)}"],
    [r"V_C(s)=\frac{1}{s(s+1)}",r"=\frac{1}{s}-\frac{1}{s+1}"],
    [r"v_C(t)=\mathcal{L}^{-1}\{V_C(s)\}",r"v_C(t)=1-e^{-t}\ [\mathrm{V}]"],
    [r"LC\frac{d^2v_C}{dt^2}+RC\frac{dv_C}{dt}+v_C=v_s",r"(LCs^2+RCs+1)V_C=V_s"],
    [r"H(s)=\frac{1}{LCs^2+RCs+1}",r"LCs^2+RCs+1=0"],
    [r"H(j\omega)=\frac{1}{1+j\omega RC}",r"|H(j\omega)|=\frac{1}{\sqrt{1+(\omega RC)^2}}"],
]

@lru_cache(maxsize=80)
def ecuacion(formula, ancho=850, alto=126, color=WHITE):
    b=BytesIO()
    with rc_context({"savefig.transparent": True}): math_to_image('$'+formula+'$',b,prop=FontProperties(size=42),dpi=160,format='png',color=color)
    b.seek(0); im=Image.open(b).convert('RGBA'); im=im.crop(im.getbbox())
    k=min(ancho/im.width,alto/im.height,1.0)
    return im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.Resampling.LANCZOS)

@lru_cache(maxsize=14)
def escena(i):
    im=base('EP. 011','03 / MATEMÁTICAS',HEAD[i]['titulo'],HEAD[i]['formula'],CUES[i][2]);d=ImageDraw.Draw(im)
    d.rectangle((72,1640,665,1700),fill='#0C1F2B');txt(d,(72,1657),'MODELO IDEAL · LAPLACE UNILATERAL',23,MUTED)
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
    i=min(len(CUES)-1,max(0,int(t/6))); f=float(np.clip(t/6-i,0,1)); im=escena(i).copy();d=ImageDraw.Draw(im)
    # La última ecuación se revela en el primer 45% de la escena y permanece visible.
    formulas=FORMULAS[i]; n=len(formulas)
    caja(d,(72,410,1008,835),'#0B202B')
    for j,formula in enumerate(formulas):
        if j and f < .45*j/(n-1): continue
        yy=425+(j+.5)*395/n
        eq=ecuacion(formula,alto=min(128,int(350/n)),color=TEAL if j==n-1 else WHITE)
        im.paste(eq,(540-eq.width//2,int(yy-eq.height/2)),eq)
    ts=np.linspace(0,max(.02,5*f),160); bottom=(72,860,1008,1350)
    if i==2: plano(d,.3,3*f)
    elif i in (1,3):
        plot(d,bottom,ts,señal(ts),(0,5),(0,1),'SEÑAL CAUSAL · a = 1/s','t [s]')
    elif i in (5,8,10):
        plot(d,bottom,ts,escalon(ts),(0,5),(0,1),'CARGA DEL CAPACITOR · RC=1 s','t [s]')
    elif i==13:
        omega=np.linspace(0,max(.02,8*f),180)
        plot(d,bottom,omega,abs(transferencia(1j*omega)),(0,8),(0,1),'MAGNITUD |H(jω)|','ω [rad/s]',AMBER)
    else:
        caja(d,bottom,'#0B202B')
        textos={0:('TIEMPO','ECUACIÓN DIFERENCIAL','DOMINIO s','ECUACIÓN ALGEBRAICA'),4:('DERIVAR','d/dt','MULTIPLICAR','s'),6:('ESTADO INICIAL','vC(0⁺) = 0','RESULTADO','Sin derivadas'),7:('FACTOR COMÚN','RCs + 1','DESPEJE','Dividir ambos miembros'),9:('DESCOMPONER','Fracciones parciales','INVERTIR','Tabla de transformadas'),11:('SEGUNDO ORDEN','d²/dt²','DOMINIO s','s²'),12:('DENOMINADOR','Polinomio de grado 2','RAÍCES','Polos del sistema')}
        a,b,c,e=textos[i]; txt(d,(540,920),a,31,MUTED,True,anchor='mm');txt(d,(540,1000),b,45,WHITE,True,anchor='mm')
        linea(d,[(540,1050),(540,1100)],TEAL,6);d.polygon([(525,1090),(555,1090),(540,1115)],fill=TEAL)
        if f>.25:txt(d,(540,1160),c,31,MUTED,True,anchor='mm');txt(d,(540,1240),e,45,TEAL,True,anchor='mm')
    progreso(d,t,DURATION);return im
