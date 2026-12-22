"""Intellecta CS014. Original vector line graphs drawn using mathematical functions."""
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
DEST=Path(__file__).resolve().parent
CS="CS014"
def sigma(x):return 1/(1+math.exp(-x))
def relu(x):return max(0,x)
def lrelu(x):return x if x>=0 else .1*x
def phi(x):return math.exp(-x*x/2)/math.sqrt(2*math.pi)
def Phi(x):return (1+math.erf(x/math.sqrt(2)))/2
def silu(x):return x*sigma(x)
def gelu(x):return x*Phi(x)
def dot(d,xy,col,r=5,outline=None):
 x,y=xy;d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline=outline,width=2)
def dashed(d,points,col,width):
 for j in range(0,len(points)-1,7):
  d.line(points[j:min(j+5,len(points))],fill=col,width=width,joint="curve")
def plot(d,rect,func,deriv,ylim,xticks=(-4,-2,0,2,4),yticks=None,kink=False):
 x0,y0,x1,y1=rect
 minx,maxx=-4,4;miny,maxy=ylim
 X=lambda x:x0+(x-minx)/(maxx-minx)*(x1-x0)
 Y=lambda y:y1-(y-miny)/(maxy-miny)*(y1-y0)
 d.rounded_rectangle((x0-17,y0-20,x1+13,y1+32),radius=12,fill=BG,outline=BORDER,width=1)
 if yticks is None:yticks=[0,1,2,3,4] if maxy>2 else [-1,0,1]
 for x in xticks:
  line(d,(X(x),y0),(X(x),y1),BORDER,1);text(d,(X(x),y1+5),str(x),22,MUTED,False,"mt")
 for y in yticks:
  if miny<=y<=maxy:
   line(d,(x0,Y(y)),(x1,Y(y)),BORDER,1);text(d,(x0-4,Y(y)),str(y).replace(".",","),22,MUTED,False,"rm")
 if miny<=0<=maxy:line(d,(x0,Y(0)),(x1,Y(0)),MUTED,2)
 line(d,(X(0),y0),(X(0),y1),MUTED,2)
 xx=[minx+(maxx-minx)*i/400 for i in range(401)]
 p=[(X(x),Y(func(x))) for x in xx]
 d.line(p,fill=TEAL,width=4,joint="curve")
 if kink:
  for xx2 in (xx[:200],xx[201:]):
   dashed(d,[(X(x),Y(deriv(x))) for x in xx2],GOLD,3)
  for v in [deriv(-.001),deriv(.001)]:dot(d,(X(0),Y(v)),BG,5,GOLD)
 else:dashed(d,[(X(x),Y(deriv(x))) for x in xx],GOLD,3)
 text(d,(x1+8,y1+29),"x",21,FG,False,"ra")

def card(d,y,title,f,der,uso,detail,func,df,ylim,yticks,kink=False):
 box(d,(60,y,1020,y+452),title,TEAL)
 text(d,(85,y+65),f,31,FG,True)
 text(d,(85,y+108),der,26,GOLD,False)
 bodyw=450
 end=wrapped(d,(85,y+158),"Uso: "+uso,bodyw,27,FG,spacing=5)
 wrapped(d,(85,end+12),detail,bodyw,24,MUTED,spacing=5)
 plot(d,(615,y+166,980,y+383),func,df,ylim,yticks=yticks,kink=kink)
def legend(d):
 line(d,(85,1218),(145,1218),TEAL,4);text(d,(159,1204),"f(x)",24,FG)
 for i in (0,21,42):line(d,(315+i,1218),(328+i,1218),GOLD,3)
 text(d,(385,1204),"f′(x)",24,FG)
 text(d,(995,1205),"Derivada en amarillo",23,MUTED,False,"ra")
def finish(im,i):export(im,CS,i,DEST)
# 1
im,d=page(CS,"Funciones de activación","Acotadas y suaves: sigmoide y tangente hiperbólica",1,4,"IA")
card(d,260,"SIGMOIDE LOGÍSTICA","σ(x) = 1 / (1 + e⁻ˣ)","σ′(x) = σ(x)[1 − σ(x)]","Salidas binarias o multietiqueta.","Rango: 0 < σ(x) < 1. Se satura lejos de cero: su derivada se aproxima a 0.",sigma,lambda x:sigma(x)*(1-sigma(x)),(-.08,1.12),[0,.5,1])
card(d,733,"TANGENTE HIPERBÓLICA","f(x) = tanh(x)","f′(x) = 1 − tanh²(x)","Estados acotados en redes recurrentes.","Rango: −1 < f(x) < 1. Centrada en cero, también presenta saturación.",math.tanh,lambda x:1-math.tanh(x)**2,(-1.12,1.12),[-1,0,1])
legend(d);finish(im,1)
# 2
im,d=page(CS,"Rectificadores","ReLU y Leaky ReLU",2,4,"IA")
card(d,260,"ReLU","f(x) = máx(0, x)","f′(x) = 0 si x < 0; 1 si x > 0","Capas ocultas de redes profundas.","No derivable en 0. Puede quedar inactiva con entradas negativas.",relu,lambda x:0 if x<0 else 1,(-.6,4.3),[0,1,2,3,4],True)
card(d,733,"LEAKY ReLU  (α = 0,1)","f(x) = máx(αx, x)","f′(x) = α si x < 0; 1 si x > 0","Alternativa a ReLU.","0 < α < 1. Permite un gradiente pequeño para x < 0. No derivable en 0.",lrelu,lambda x:.1 if x<0 else 1,(-.6,4.3),[-.5,0,1,2,3,4],True)
legend(d);finish(im,2)
# 3
im,d=page(CS,"Activaciones suaves modernas","SiLU (Swish con β = 1) y GELU",3,4,"IA")
card(d,260,"SiLU","f(x) = x σ(x)","f′(x) = σ(x) + xσ(x)[1 − σ(x)]","Capas ocultas en algunas CNN.","Suave y no monótona: admite valores negativos en parte de su dominio.",silu,lambda x:sigma(x)+x*sigma(x)*(1-sigma(x)),(-.55,4.2),[-.5,0,1,2,3,4])
card(d,733,"GELU","f(x) = x Φ(x)","f′(x) = Φ(x) + x φ(x)","Capas densas en Transformers.","Φ: distribución acumulada normal estándar. φ: densidad normal estándar.",gelu,lambda x:Phi(x)+x*phi(x),(-.55,4.2),[-.5,0,1,2,3,4])
legend(d);finish(im,3)
# 4
im,d=page(CS,"Softmax","De logits a una distribución de probabilidades",4,4,"IA")
box(d,(60,260,1020,612),"ACTIVACIÓN VECTORIAL",TEAL)
text(d,(85,325),"pᵢ = exp(zᵢ) / Σⱼ exp(zⱼ)",38,FG,True)
text(d,(85,384),"0 < pᵢ < 1      Σᵢ pᵢ = 1   (n > 1)",31,FG)
text(d,(85,442),"∂pᵢ/∂zⱼ = pᵢ(δᵢⱼ − pⱼ)",35,GOLD,True)
wrapped(d,(85,504),"δᵢⱼ = 1 si i = j; 0 si i ≠ j. Las salidas están acopladas: la derivada es una matriz jacobiana.",890,27,MUTED,spacing=5)
box(d,(60,633,1020,1025),"EJEMPLO: TRES CLASES EXCLUYENTES",BLUE)
zs=[2,1,0];ep=[math.exp(z-max(zs)) for z in zs];ps=[x/sum(ep) for x in ep]
for i,(z,p) in enumerate(zip(zs,ps)):
 y=711+i*95
 text(d,(85,y),"Clase "+chr(65+i),28,FG,True)
 text(d,(230,y),f"z = {z}",27,MUTED)
 d.rounded_rectangle((350,y-1,865,y+42),radius=10,fill=BG,outline=BORDER,width=1)
 d.rounded_rectangle((350,y-1,350+515*p,y+42),radius=10,fill=[TEAL,BLUE,GOLD][i])
 text(d,(975,y+2),f"{100*p:.1f}%".replace(".",","),28,FG,True,"ra")
box(d,(60,1045,1020,1242),"CUÁNDO USARLA",GOLD)
wrapped(d,(85,1105),"Salida multiclase exclusiva. Para clases simultáneas, usá sigmoides independientes. Softmax no garantiza probabilidades calibradas.",890,29,FG,spacing=5)
finish(im,4)

# Finite-difference checks for smooth functions, outside kinks for rectifiers.
for name,f,df in [
 ("sigmoid",sigma,lambda x:sigma(x)*(1-sigma(x))),
 ("tanh",math.tanh,lambda x:1-math.tanh(x)**2),
 ("relu",relu,lambda x:float(x>0)),
 ("leaky_relu",lrelu,lambda x:1. if x>0 else .1),
 ("silu",silu,lambda x:sigma(x)+x*sigma(x)*(1-sigma(x))),
 ("gelu",gelu,lambda x:Phi(x)+x*phi(x)),
]:
 eps=1e-5
 err=max(abs((f(x+eps)-f(x-eps))/(2*eps)-df(x)) for x in [-4,-2,-.3,.3,2,4])
 assert err<1e-8,(name,err)
 print(name,"max derivative abs error",err)
def softmax(z):
 q=[math.exp(a-max(z)) for a in z];return [x/sum(q) for x in q]
ps=softmax([2,1,0]);assert abs(sum(ps)-1)<1e-15
err=0
for i in range(3):
 for j in range(3):
  a=[2,1,0];b=a.copy();a[j]+=1e-5;b[j]-=1e-5
  numerical=(softmax(a)[i]-softmax(b)[i])/2e-5
  err=max(err,abs(numerical-ps[i]*((1 if i==j else 0)-ps[j])))
assert err<1e-8
print("softmax",ps,"max Jacobian err",err)
