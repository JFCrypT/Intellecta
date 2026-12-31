from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np
from scipy.special import expit,ndtr
BG='#071A28';C='#35E4DE';A='#FFC66D';W='#F5F8FA';M='#9CB8C6';E='#315568';PN='#102B3B';G='#9DEB75'
def f(n,b=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def tx(s,x,y,n=37,col=W,b=False,w=960):
 font=f(n,b)
 while d.textlength(s,font=font)>w:n-=1;font=f(n,b)
 d.text((x,y),s,font=font,fill=col)
def start(n,title,sub):
 global im,d
 im=Image.new('RGB',(1080,1350),BG);d=ImageDraw.Draw(im);tx('INTELLECTA',60,35,26,M,True);tx('IA · CS014',820,35,26,M)
 tx(title,60,100,60,W,True);tx(sub,60,185,38,C);d.line((60,245,1020,245),fill=E,width=3)
 tx('FUNCIONES DE ACTIVACIÓN',60,1290,26,M,True);tx(f'{n}/4',955,1290,26,M)
def end(n):Path('CS014').mkdir(exist_ok=True);im.save(f'CS014/CS014_{n:02}.png',optimize=True)
def chart(x0,y0,w,h,fn,df,yr):
 lo,hi=yr;x=np.linspace(-4,4,501);X=lambda x:x0+(x+4)/8*w;Y=lambda z:y0+h-(z-lo)/(hi-lo)*h
 for v in [-4,-2,0,2,4]:
  a=X(v);d.line((a,y0,a,y0+h),fill=E,width=2);tx(str(v),a-12,y0+h+8,24,M)
 for v in np.linspace(lo,hi,5):
  h1=Y(v);d.line((x0,h1,x0+w,h1),fill=E,width=2);tx(f'{v:g}',x0-76,h1-13,23,M,w=65)
 if lo<=0<=hi:d.line((x0,Y(0),x0+w,Y(0)),fill=M,width=2)
 d.line([(X(a),Y(b))for a,b in zip(x,fn(x))],fill=C,width=5)
 vals=df(x)
 for k in range(0,len(x)-1,12):
  j=min(k+6,len(x)-1)
  if np.isfinite(vals[k:j+1]).all():d.line([(X(a),Y(b))for a,b in zip(x[k:j+1],vals[k:j+1])],fill=A,width=4)
def panel(y,title,lines,fn,df,yr):
 d.rounded_rectangle((60,y,1020,y+455),radius=18,fill=PN,outline=E,width=2)
 tx(title,85,y+20,42,C,True,915)
 for i,l in enumerate(lines):tx(l,85,y+78+i*48,30,W,False,470)
 chart(640,y+106,330,248,fn,df,yr)
 d.line((640,y+421,700,y+421),fill=C,width=4);tx('f(x)',713,y+406,27,M,w=90)
 d.line((805,y+421,865,y+421),fill=A,width=4);tx("f′(x)",878,y+406,27,M,w=90)
sig=expit;norm=lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi)
start(1,'Funciones de activación','Acotadas y suaves')
panel(270,'Sigmoide logística',['σ(x)=1/(1+e⁻ˣ)','σ′(x)=σ(x)[1−σ(x)]','Salida binaria o multilabel.','Rango: 0 < σ(x) < 1.','Saturación lejos de cero.'],sig,lambda x:sig(x)*(1-sig(x)),(0,1))
panel(755,'Tangente hiperbólica',['f(x)=tanh(x)','f′(x)=1−tanh²(x)','Estados acotados en RNN.','Rango: −1 < f(x) < 1.','Centrada en cero; saturación.'],np.tanh,lambda x:1-np.tanh(x)**2,(-1,1));end(1)
start(2,'Rectificadores','ReLU y Leaky ReLU')
panel(270,'ReLU',['f(x)=máx(0,x)','f′(x)=0 si x<0; 1 si x>0','No derivable en cero.','Capas ocultas de redes profundas.','Puede quedar inactiva con x<0.'],lambda x:np.maximum(0,x),lambda x:np.where(x<0,0,np.where(x>0,1,np.nan)),(0,4))
panel(755,'Leaky ReLU · α=0,1',['f(x)=máx(αx,x)','f′(x)=α si x<0; 1 si x>0','No derivable en cero si α≠1.','0<α<1: permite gradiente','pequeño para x<0.'],lambda x:np.maximum(.1*x,x),lambda x:np.where(x<0,.1,np.where(x>0,1,np.nan)),(-.5,4));end(2)
start(3,'Activaciones modernas','SiLU y GELU · suaves')
panel(270,'SiLU',['f(x)=xσ(x)','f′(x)=σ(x)+xσ(x)[1−σ(x)]','Capas ocultas de algunas CNN.','Suave y no monótona.','Admite valores negativos.'],lambda x:x*sig(x),lambda x:sig(x)+x*sig(x)*(1-sig(x)),(-.5,4))
panel(755,'GELU',['f(x)=xΦ(x)','f′(x)=Φ(x)+xφ(x)','Capas densas en Transformers.','Φ: distribución normal estándar.','φ: densidad normal estándar.'],lambda x:x*ndtr(x),lambda x:ndtr(x)+x*norm(x),(-.5,4));end(3)
start(4,'Softmax','Logits → distribución sobre clases')
def card(y,h,title,lines):
 d.rounded_rectangle((60,y,1020,y+h),radius=18,fill=PN,outline=E,width=2);tx(title,85,y+20,42,C,True,915)
 for i,l in enumerate(lines):tx(l,85,y+90+i*52,37,W,False,915)
card(270,350,'Activación vectorial',['pᵢ = exp(zᵢ) / Σⱼ exp(zⱼ)','0 < pᵢ < 1 si n>1; Σᵢ pᵢ = 1','∂pᵢ/∂zⱼ = pᵢ(δᵢⱼ−pⱼ)','δᵢⱼ = 1 si i=j; 0 si i≠j.','Salidas acopladas; derivada matricial.'])
d.rounded_rectangle((60,640,1020,1020),radius=18,fill=PN,outline=E,width=2);tx('Ejemplo: tres clases excluyentes',85,660,38,C,True,920)
z=np.array([2.,1.,0.]);p=np.exp(z)/sum(np.exp(z))
for i,(zz,pp) in enumerate(zip(z,p)):
 y=740+85*i;tx(f'Clase {chr(65+i)} · z={zz:g}',85,y,33,W,w=300);d.rounded_rectangle((415,y+5,860,y+42),radius=9,fill=E);d.rounded_rectangle((415,y+5,415+int(445*pp),y+42),radius=9,fill=[C,'#79CFFC',A][i]);tx(f'{100*pp:.1f}%'.replace('.',','),878,y,31,W,w=110)
card(1040,215,'Cuándo usarla',['Multiclase excluyente; multilabel: sigmoides.','Softmax no garantiza probabilidades calibradas.']);end(4)
