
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

def seq(eta,n=12):
 w=[-1.]
 for k in range(n):w.append(w[-1]-eta*2*(w[-1]-2))
 return np.array(w)
good=seq(.2);osc=seq(.9);bad=seq(1.1)
def verify():
 for eta in [.001,.2,.9,1.1]:
    w=seq(eta);assert np.allclose(w-2,-3*(1-2*eta)**np.arange(len(w)))
 assert abs(good[-1]-2)<.01 and abs(bad[-1]-2)>3
 return good.tolist()
def visual(d,i,u,g):
 C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i==3:flow(d,g,['w₀ = −1','J′(w₀) = −6','η = 0,2','w₁ = −1 − 0,2(−6) = 0,2'],u);return
 if i in (4,5):
    k=max(2,int(13*u));ss=[(np.arange(k),np.abs(good[:k]-2),C)]
    if i==5:ss += [(np.arange(k),np.abs(osc[:k]-2),G),(np.arange(k),np.abs(bad[:k]-2),A)]
    graph(d,g,0,0,(0,12),(0,3 if i==4 else 30),ss,('iteración','|w − 2|'))
    g['center'](d,1460,'η 0,2: cian | 0,9: verde | 1,1: ámbar' if i==5 else 'η = 0,2',27,g['MUTED']);return
 if i==6:flow(d,g,['Definir pérdida','Calcular gradiente','Actualizar parámetros','Comprobar convergencia'],u);return
 x=np.linspace(-2,6,200);xy=graph(d,g,0,0,(-2,6),(0,16),[(x,(x-2)**2,C)],('w','J(w)'))
 k=max(1,int(u*len(good)))
 for w in good[:k]:
    xx,yy=xy(w,(w-2)**2);d.ellipse((xx-8,yy-8,xx+8,yy+8),fill=A)
if __name__=='__main__':print(verify())
