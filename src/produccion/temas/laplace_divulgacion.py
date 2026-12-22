"""EP011: versión de divulgación. La revisión v0.9 se conserva como antecedente."""
import json
from pathlib import Path
from functools import lru_cache
import numpy as np
from PIL import ImageDraw
from .revision import W,H,FPS,base,cues,progreso,caja,txt,linea,TEAL,AMBER,WHITE,MUTED
from .laplace import ecuacion,plot,transferencia,escalon
from .rc import circuito

RAIZ=Path(__file__).resolve().parents[3]
CARPETA=RAIZ/'episodes/EP011/versiones/v0.10'
GUION=CARPETA/'subtitles/guion.srt'
CUES=cues(GUION)
DURATION=CUES[-1][1]
MINIMO_ESCENA=6.
HEAD=json.loads((CARPETA/'escenas.json').read_text())
FORMULAS=((),(r'F(s)=\int_0^\infty f(t)e^{-st}\,dt',),
          (r'\frac{df}{dt}\ \longrightarrow\ sF(s)',r'\frac{d^2f}{dt^2}\ \longrightarrow\ s^2F(s)'),
          (r'RC\frac{dv_C}{dt}+v_C=v_s',),
          (r'(RCs+1)V_C(s)=V_s(s)',r'V_C(s)=\frac{V_s(s)}{RCs+1}'),
          (r'v_C(t)=5(1-e^{-t/(1\,\mathrm{s})})\,\mathrm{V}',),
          (r'H(s)=\frac{1}{LCs^2+RCs+1}',),
          (r's=\sigma+j\omega',r'H(j\omega)=\frac{1}{1+j\omega RC}'))

@lru_cache(maxsize=8)
def escena(i):
    return base('EP. 011','03 / MATEMÁTICAS',HEAD[i]['titulo'],HEAD[i]['formula'],CUES[i][2])

def formula(im,f,y,color=WHITE):
    eq=ecuacion(f,ancho=860,alto=160,color=color)
    im.paste(eq,(540-eq.width//2,int(y-eq.height/2)),eq)

def frame(t):
    i=min(len(CUES)-1,max(0,int(t/6))); p=float(np.clip(t/6-i,0,1)); im=escena(i).copy();d=ImageDraw.Draw(im)
    ts=np.linspace(0,max(.03,5*p),180)
    if i in (0,3):
        circuito(d,5*p,1,p)
        if i==3: formula(im,FORMULAS[i][0],1190,TEAL)
        else:
            txt(d,(540,1160),'¿CÓMO CALCULAMOS LA CARGA?',39,TEAL,True,anchor='mm')
    elif i in (1,2,4,6):
        caja(d,(72,435,1008,1020),'#0B202B')
        if i==1:
            txt(d,(540,520),'TIEMPO  →  PLANO COMPLEJO',34,MUTED,True,anchor='mm')
            formula(im,FORMULAS[i][0],740,TEAL)
            txt(d,(540,930),'s = σ + jω',52,WHITE,True,anchor='mm')
        elif i in (2,4):
            formula(im,FORMULAS[i][0],590)
            if p>.23:
                linea(d,[(540,710),(540,765)],TEAL,6);d.polygon([(525,755),(555,755),(540,780)],fill=TEAL)
                formula(im,FORMULAS[i][1],880,TEAL)
        else:
            formula(im,FORMULAS[i][0],710,TEAL)
            txt(d,(540,930),'GRADO 2',52,AMBER,True,anchor='mm')
        texto={1:'UNA NUEVA REPRESENTACIÓN',2:'DERIVAR → MULTIPLICAR',4:'DE ECUACIÓN DIFERENCIAL A ALGEBRAICA',6:'EL ORDEN APARECE EN EL POLINOMIO'}[i]
        txt(d,(540,1180),texto,32,TEAL,True,anchor='mm')
    elif i==5:
        formula(im,FORMULAS[i][0],590,TEAL)
        plot(d,(72,790,1008,1350),ts,5*escalon(ts),(0,5),(0,5),'CARGA DEL CAPACITOR','t [s]')
    else:
        formula(im,FORMULAS[i][0],500)
        formula(im,FORMULAS[i][1],690,TEAL)
        w=np.linspace(0,max(.03,8*p),180)
        plot(d,(72,820,1008,1350),w,abs(transferencia(1j*w)),(0,8),(0,1),'RESPUESTA EN FRECUENCIA','ω [rad/s]',AMBER)
    progreso(d,t,DURATION);return im
