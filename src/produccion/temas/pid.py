"""Carro-péndulo no lineal con PID angular. No regula posición."""
import json, math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from PIL import ImageDraw
from .revision import *
RAIZ=Path(__file__).resolve().parents[3]; CARPETA=RAIZ/'episodes/EP001/versiones/v0.8'
GUION=CARPETA/'subtitles/guion.srt'; CUES=cues(GUION); DURATION=CUES[-1][1]; HEAD=json.loads((CARPETA/'escenas.json').read_text())
MINIMO_ESCENA=5.5
M,m,l,g=1.,.2,.65,9.81; KP,KI,KD=40.,8.,10.
GANANCIAS=('Kp = 40 N/rad', 'Ki = 8 N/(rad·s)', 'Kd = 10 N·s/rad')
z0=[0,0,np.deg2rad(8),0,0]
def acciones(z):return np.array([KP*z[2],KI*z[4],KD*z[3]])
def dinamica(t,z,control):
    x,v,a,w,q=z; u=sum(acciones(z)) if control else 0.
    ddx=(u+m*l*w*w*np.sin(a)-m*g*np.sin(a)*np.cos(a))/(M+m*np.sin(a)**2)
    return [v,ddx,w,(g*np.sin(a)-ddx*np.cos(a))/l,a]
def sim(control,T):
    s=solve_ivp(lambda t,z:dinamica(t,z,control),(0,T),z0,dense_output=True,rtol=1e-10,atol=1e-12); assert s.success; return s.sol
O=sim(False,.7); C=sim(True,12.)
@lru_cache(maxsize=12)
def escena(i):return base('EP. 001','01 / CONTROL',HEAD[i]['titulo'],HEAD[i]['formula'],CUES[i][2])
def frame(t):
    i=min(len(CUES)-1,max(0,int(t/6))); f=np.clip(t/6-i,0,1); abierto=i<2
    st=float(np.interp(t,[0,6,12],[0,.1,.7])) if abierto else float(np.interp(t,[12,18,24,30,36,42,48,54,60,66,72],[0,.08,.18,.35,.65,1,2.5,8,10,11,12]))
    z=(O if abierto else C)(st); x,v,a,w,q=z; u=acciones(z) if not abierto else np.zeros(3); col=AMBER if abierto else TEAL
    im=escena(i).copy();d=ImageDraw.Draw(im); cx=250+x*290; py=830; tx=cx+235*np.sin(a);ty=py-235*np.cos(a)
    caja(d,(72,395,1008,460));txt(d,(96,414),'LAZO ABIERTO' if abierto else 'PID ANGULAR',28,col,True);txt(d,(982,416),f't sim. {st:.2f} s',26,MUTED,anchor='ra')
    linea(d,[(90,910),(990,910)],MUTED,8)
    for k in range(4):
        xx=250+k*290; 
        if xx<990:linea(d,[(xx,910),(xx,928)],DIM,3);txt(d,(xx,948),f'{k} m',22,MUTED,anchor='mm')
    linea(d,[(cx,550),(cx,py)],DIM,3);linea(d,[(cx,py),(tx,ty)],'#D5E3E4',19);d.ellipse((tx-39,ty-39,tx+39,ty+39),fill=AMBER,outline='#FFE2A4',width=4)
    caja(d,(cx-83,py-10,cx+83,py+55),'#126B70',TEAL);d.ellipse((cx-65,py+40,cx-20,py+85),fill='#07161F',outline=MUTED,width=4);d.ellipse((cx+20,py+40,cx+65,py+85),fill='#07161F',outline=MUTED,width=4)
    txt(d,(100,478),f'θ = {np.rad2deg(a):+.2f}°',42,col,True);txt(d,(980,478),f'F = {sum(u):+.2f} N',38,WHITE,True,anchor='ra')
    if not abierto:
        end=cx+np.clip(sum(u)*20,-120,120);linea(d,[(cx,982),(end,982)],TEAL,6)
        if abs(end-cx)>8:d.polygon([(end,982),(end-np.sign(end-cx)*15,972),(end-np.sign(end-cx)*15,992)],fill=TEAL)
    if 3<=i<=7:
        for j,(lab,val) in enumerate(zip(('P','I','D'),u)):
            xx=72+j*315; color=TEAL if i==j+4 or i in (3,7) else MUTED;caja(d,(xx,1050,xx+295,1338),'#102B38',color);txt(d,(xx+147,1090),lab,60,color,True,anchor='mm');txt(d,(xx+147,1195),f'{val:+.2f} N',38,WHITE,True,anchor='mm');txt(d,(xx+147,1280),f'{GANANCIAS[j]}',26,MUTED,anchor='mm')
    else:
        ts=np.linspace(0,st,120); ys=np.rad2deg((O if abierto else C)(ts)[2]);grafico(d,.7 if abierto else 12,1050,ts,ys,(-10,80) if abierto else (-10,10),'ÁNGULO θ [°]',col)
    progreso(d,t,DURATION);return im
