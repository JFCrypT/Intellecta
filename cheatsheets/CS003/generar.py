"""CS003: pares, ROC y propiedades de Laplace unilateral."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
from control_style import *
CS="CS003"; TOTAL=4
# página 1
im,d=page(CS,"Transformada de Laplace","Pares elementales • señales causales",1,TOTAL,"MATEMÁTICA")
section(im,d,(60,258,1020,391),"Definición unilateral")
eq(im,(540,347),r"F(s)=\mathcal{L}\{f(t)\}=\int_{0^-}^{\infty} f(t)e^{-st}\,dt",32,FG,"mm")
rows=[
(r"$\delta(t)",r"$1","Todo s"),
(r"$\mu(t)",r"$\frac{1}{s}",r"$\operatorname{Re}(s)>0"),
(r"$1\quad(t\geq0)",r"$\frac{1}{s}",r"$\operatorname{Re}(s)>0"),
(r"$t^n",r"$\frac{n!}{s^{n+1}}",r"$\operatorname{Re}(s)>0"),
(r"$e^{at}",r"$\frac{1}{s-a}",r"$\operatorname{Re}(s)>a"),
(r"$t e^{at}",r"$\frac{1}{(s-a)^2}",r"$\operatorname{Re}(s)>a"),
]
table(im,d,rows,("f(t)","F(s)","ROC"),(60,408,1020,1049),(305,340,315),31,94)
section(im,d,(60,1068,1020,1232),"Convenciones","n = 0, 1, 2…; a real. μ(t): escalón unitario; δ(t): impulso ideal de área 1. ROC = región de convergencia.")
export(im,CS,1)
# página 2
im,d=page(CS,"Funciones oscilatorias","Trigonométricas, hiperbólicas y desplazadas",2,TOTAL,"MATEMÁTICA")
rows=[
(r"$\sin(\omega t)",r"$\frac{\omega}{s^2+\omega^2}",r"$\operatorname{Re}(s)>0"),
(r"$\cos(\omega t)",r"$\frac{s}{s^2+\omega^2}",r"$\operatorname{Re}(s)>0"),
(r"$\sinh(\omega t)",r"$\frac{\omega}{s^2-\omega^2}",r"$\operatorname{Re}(s)>\omega"),
(r"$\cosh(\omega t)",r"$\frac{s}{s^2-\omega^2}",r"$\operatorname{Re}(s)>\omega"),
(r"$e^{at}\sin(\omega t)",r"$\frac{\omega}{(s-a)^2+\omega^2}",r"$\operatorname{Re}(s)>a"),
(r"$e^{at}\cos(\omega t)",r"$\frac{s-a}{(s-a)^2+\omega^2}",r"$\operatorname{Re}(s)>a"),
]
table(im,d,rows,("f(t)","F(s)","ROC"),(60,258,1020,1025),(295,380,285),30,112)
section(im,d,(60,1043,1020,1238),"¿Qué significa la ROC?","Con a real y ω > 0, en estos pares la ROC queda a la derecha del polo más a la derecha. s = σ + jΩ: variable compleja, no solo frecuencia.")
export(im,CS,2)
# página 3
im,d=page(CS,"Propiedades básicas","F(s) = Laplace{f(t)}; G(s) = Laplace{g(t)}",3,TOTAL,"MATEMÁTICA")
spec=[
("Linealidad",r"\mathcal{L}\{af+bg\}=aF(s)+bG(s)"),
("Derivación temporal",r"\mathcal{L}\{f'\}=sF(s)-f(0^-)"),
("Segunda derivada",r"\mathcal{L}\{f''\}=s^2F(s)-sf(0^-)-f'(0^-)"),
("Integración desde 0",r"\mathcal{L}\{\int_0^t f(\lambda)d\lambda\}=\frac{F(s)}{s}"),
("Desplazamiento en s",r"\mathcal{L}\{e^{at}f(t)\}=F(s-a)"),
("Retardo T ≥ 0 (causal)",r"\mathcal{L}\{f(t-T)\mu(t-T)\}=e^{-sT}F(s)"),
]
for i,(label,expr) in enumerate(spec):
    y=260+146*i;box(d,(60,y,1020,y+131));text(d,(85,y+15),label,28,TEAL,True);eq(im,(540,y+88),expr,30,FG,"mm")
note(d,1150,"Aplicar en la ROC común, bajo hipótesis de existencia. Derivadas generalizadas si hay saltos; 0⁻ indica el valor justo antes del origen.",MUTED,25)
export(im,CS,3)

# página 4: procedimiento de la guía y teoremas
im,d=page(CS,"Aplicación de Laplace","Ecuación diferencial y antitransformada",4,TOTAL,"MATEMÁTICA")
box(d,(60,260,1020,715),"Ejemplo propio • primer orden")
eq(im,(540,356),r"f'+2f=3\mu(t),\quad f(0^-)=0",33,FG,"mm")
eq(im,(540,442),r"(s+2)F=\frac{3}{s}",33,FG,"mm")
eq(im,(540,530),r"F=\frac{3}{s(s+2)}=\frac{3/2}{s}-\frac{3/2}{s+2}",30,TEAL,"mm")
eq(im,(540,618),r"f(t)=\frac{3}{2}(1-e^{-2t})\mu(t)",32,TEAL,"mm")
note(d,657,"Linealidad → despeje → fracciones simples → inversa.",MUTED,25)
box(d,(60,733,1020,1237),"Teoremas del valor inicial y final")
eq(im,(540,837),r"f(0^+)=\lim_{s\to\infty}sF(s)",33,FG,"mm")
note(d,888,"Sin impulso en el origen y con límite inicial finito.",MUTED,25)
eq(im,(540,981),r"f(\infty)=\lim_{s\to0}sF(s)",33,TEAL,"mm")
note(d,1034,"Aplicar al sistema racional si todos los polos de sF(s) están en el semiplano izquierdo.",MUTED,25)
eq(im,(540,1172),r"f(0^+)=0;\quad f(\infty)=\frac{3}{2}",32,GOLD,"mm")
export(im,CS,4)
