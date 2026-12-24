
import numpy as np, math
def box(d,g,x,y,w,h,text,col=None,size=39):
    col=col or g['CYAN'];g['panel'](d,(x,y,x+w,y+h),col)
    for j,t in enumerate(text.split('|')):
        g['tx'](d,(x+w/2,y+h/2+(j-(len(text.split('|'))-1)/2)*52),t,size,col,True,'mm')
def graph(d,g,x,y,xlim,ylim,series,labels=('x','y'),u=1):
    L,T,R,B=95,570,923,1350
    def xy(a,b):return (L+(a-xlim[0])/(xlim[1]-xlim[0])*(R-L), B-(b-ylim[0])/(ylim[1]-ylim[0])*(B-T))
    for k in range(5):
        a=xlim[0]+k*(xlim[1]-xlim[0])/4; b=ylim[0]+k*(ylim[1]-ylim[0])/4
        xx,_=xy(a,ylim[0]);_,yy=xy(xlim[0],b)
        d.line((xx,T,xx,B),fill=g['GRID'],width=2);d.line((L,yy,R,yy),fill=g['GRID'],width=2)
        g['tx'](d,(xx,B+38),f'{a:.3g}',24,g['MUTED'],False,'mm')
        g['tx'](d,(L-9,yy),f'{b:.3g}',22,g['MUTED'],False,'rm')
    for a,b,c in series:
        pts=[xy(float(i),float(j)) for i,j in zip(a,b)]
        if len(pts)>1:d.line(pts,fill=c,width=4)
    g['tx'](d,(R,B+77),labels[0],27,g['WHITE'],False,'rm');g['tx'](d,(L,T-35),labels[1],27,g['WHITE'])
    return xy
def flow(d,g,items,u):
    for j,t in enumerate(items):
        y=540+j*170;box(d,g,104,y,815,125,t,g['CYAN'] if j<=min(len(items)-1,int(u*len(items))) else g['GRID'],34)
        if j<len(items)-1:g['arrow'](d,(512,y+126),(512,y+164),g['AMBER'],5)

def f(x):return x*x-2
w=[2.]
for _ in range(4):w.append(w[-1]-f(w[-1])/(2*w[-1]))
err=np.abs(np.array(w)-math.sqrt(2))
def verify():
 assert np.allclose(w[1:],[1.5,17/12,577/408,665857/470832])
 assert err[-1]<2e-12
 return w
def visual(d,i,u,g):
 C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i==6:flow(d,g,['xₙ: estimación','f′(xₙ) ≠ 0','xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)','¿Residuo suficientemente pequeño?'],u);return
 if i==5:
    graph(d,g,0,0,(0,4),(-13,0),[(np.arange(5),np.log10(err),A)],('iteración','log₁₀ error'));return
 xs=np.linspace(.8,2.2,220);series=[(xs,f(xs),C)]
 k=0 if i in (1,2,3) else min(3,int(u*4))
 if i!=1:
    xx=np.linspace(w[k+1],w[k],40);series.append((xx,f(w[k])+2*w[k]*(xx-w[k]),A))
 xy=graph(d,g,0,0,(.8,2.2),(-1.5,3),series,('x','f(x)'))
 for v in w[:k+2]:
    x,y=xy(v,0);d.ellipse((x-9,y-9,x+9,y+9),fill=G)
 g['center'](d,1450,f'x = {w[k]:.8f}  →  {w[k+1]:.8f}',33,A)
if __name__=='__main__':print(verify())
