"""Carro-péndulo no lineal con PID angular. No regula posición."""
import json, math
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from PIL import ImageDraw
from .revision import *
RAIZ=Path(__file__).resolve().parents[3]; CARPETA=RAIZ/'episodes/EP001/versiones/v0.8'
GUION=RAIZ/'episodes/EP001/produccion/guion.srt'; CUES=cues(GUION); DURATION=CUES[-1][1]; HEAD=json.loads((CARPETA/'escenas.json').read_text())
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
@lru_cache(maxsize=1)
def esfera():
    from PIL import Image
    r = 48
    y, x = np.mgrid[-r:r+1, -r:r+1] / r
    z = np.sqrt(np.clip(1 - x*x - y*y, 0, 1))
    luz = np.clip(-.48*x - .43*y + .76*z, 0, 1)
    bord = np.clip((1-np.hypot(x,y))*r, 0, 1)
    rgb = np.array([106, 48, 23]) + luz[...,None]*np.array([149, 169, 111])
    brillo = 43*np.power(luz, 26)
    return Image.fromarray(np.dstack((np.clip(rgb+brillo[...,None],0,255), bord*255)).astype(np.uint8))


def mecanismo(im, d, cx, py, a, x):
    d.ellipse((80,905,1000,968),fill='#07131B')
    d.polygon([(89,890),(969,890),(993,910),(111,910)],fill='#7F9BA3')
    d.polygon([(111,910),(993,910),(993,928),(111,928)],fill='#354F59')
    linea(d,[(111,909),(993,909)],'#A8C5C9',3)
    for k in range(3):
        xx=250+k*290
        linea(d,[(xx,926),(xx,939)],DIM,3)
        txt(d,(xx,956),f'{k} m',22,MUTED,anchor='mm')
    for yy in range(557, py-18, 26):
        linea(d,[(cx,yy),(cx,yy+12)],DIM,3)
    tx=cx+245*np.sin(a); ty=py-245*np.cos(a)
    linea(d,[(cx+8,py+4),(tx+8,ty+4)],'#263B47',24)
    linea(d,[(cx,py),(tx,ty)],'#B7D0D7',17)
    linea(d,[(cx-4,py),(tx-4,ty)],'#E6F2F2',5)
    bola=esfera()
    im.paste(bola,(round(tx)-48,round(ty)-48),bola)
    d.ellipse((cx-95,py+62,cx+110,py+92),fill='#07131B')
    d.polygon([(cx-83,py-13),(cx-65,py-28),(cx+99,py-28),(cx+83,py-13)],fill='#45BBB2')
    d.polygon([(cx+83,py-13),(cx+99,py-28),(cx+99,py+37),(cx+83,py+56)],fill='#0D4B55')
    d.rounded_rectangle((cx-83,py-13,cx+83,py+56),radius=13,fill='#126B70',outline=TEAL,width=3)
    d.ellipse((cx-13,py-13,cx+13,py+13), fill='#E8AD53',outline='#FFF0BD',width=2)
    for wx in (cx-43,cx+43):
        wy=py+63
        d.ellipse((wx-23,wy-23,wx+23,wy+23),fill='#07161F',outline=MUTED,width=4)
        d.ellipse((wx-8,wy-8,wx+8,wy+8),fill='#506D78')
        for j in range(3):
            rj=x/.082+j*2*math.pi/3
            linea(d,[(wx+9*np.cos(rj),wy+9*np.sin(rj)),(wx+17*np.cos(rj),wy+17*np.sin(rj))],MUTED,2)


def lazo(d,f):
    caja(d,(72,1050,1008,1338),'#0B202B')
    for j, (a,b) in enumerate([('SENSOR','ángulo θ'),('PID','fuerza F'),('CARRO','corrige θ')]):
        x=102+j*305; activo=int(f*3)==j; c=TEAL if activo else MUTED
        caja(d,(x,1100,x+244,1220),'#11323E',c)
        txt(d,(x+122,1137),a,33,c,True,anchor='mm')
        txt(d,(x+122,1182),b,26,WHITE,anchor='mm')
        if j<2:
            txt(d,(x+275,1156),'→',36,c,True,anchor='mm')
    linea(d,[(834,1220),(834,1283),(224,1283),(224,1226)],MUTED,3)
    d.polygon([(224,1220),(216,1237),(232,1237)],fill=MUTED)
    txt(d,(530,1312),'REALIMENTACIÓN',23,MUTED,anchor='mm')


def frame(t, *, credito_musica=None):
    i=min(len(CUES)-1,max(0,int(t/6))); f=np.clip(t/6-i,0,1); abierto=i<2
    st=float(np.interp(t,[0,6,12],[0,.40,.7])) if abierto else float(np.interp(t,[12,18,24,30,36,42,48,54,60,66,72],[0,.08,.18,.35,.65,1,2.5,8,10,11,12]))
    z=(O if abierto else C)(st); x,v,a,w,q=z; u=acciones(z) if not abierto else np.zeros(3); col=AMBER if abierto else TEAL
    im=escena(i).copy();d=ImageDraw.Draw(im); cx=250+x*290; py=824
    caja(d,(72,395,1008,460));txt(d,(96,414),'LAZO ABIERTO' if abierto else 'PID ANGULAR',28,col,True);txt(d,(982,416),f't sim. {st:.2f} s',26,MUTED,anchor='ra')
    mecanismo(im,d,cx,py,a,x)
    txt(d,(100,478),f'θ = {np.rad2deg(a):+.2f}°',42,col,True);txt(d,(980,478),f'F = {sum(u):+.2f} N',38,WHITE,True,anchor='ra')
    if not abierto:
        end=cx+np.clip(sum(u)*20,-120,120);linea(d,[(cx,983),(end,983)],TEAL,6)
        if abs(end-cx)>8:d.polygon([(end,983),(end-np.sign(end-cx)*15,973),(end-np.sign(end-cx)*15,993)],fill=TEAL)
    if i>=10:
        txt(d,(100,995),f'Posición del carro: {x:.2f} m',27,MUTED)
    if 3<=i<=7:
        for j,(lab,val) in enumerate(zip(('P','I','D'),u)):
            xx=72+j*315; color=TEAL if i==j+4 or i in (3,7) else MUTED;caja(d,(xx,1050,xx+295,1338),'#102B38',color);txt(d,(xx+147,1090),lab,60,color,True,anchor='mm');txt(d,(xx+147,1195),f'{val:+.2f} N',38,WHITE,True,anchor='mm');txt(d,(xx+147,1280),f'{GANANCIAS[j]}',26,MUTED,anchor='mm')
    elif i==11:
        lazo(d,f)
    else:
        ts=np.linspace(0,st,120); ys=np.rad2deg((O if abierto else C)(ts)[2]);grafico(d,.7 if abierto else 12,1050,ts,ys,(-10,80) if abierto else (-10,10),'ÁNGULO θ [°]',col)
    if i==11 and credito_musica:
        texto = f'Música: {credito_musica}'
        for j, linea_credito in enumerate(wrap(texto,936,23)):
            txt(d,(72,1720+j*28),linea_credito,23,MUTED)
    progreso(d,t,DURATION);return im
