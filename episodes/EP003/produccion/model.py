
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

from scipy.integrate import solve_ivp
def fun(t,s):
    x,y,z=s;return [10*(y-x),x*(28-z)-y,x*y-8*z/3]
t=np.linspace(0,40,4001)
def sol(delta,rtol=1e-10):
    return solve_ivp(fun,[0,40],[1+delta,1,1],t_eval=t,rtol=rtol,atol=rtol/100,method='DOP853').y
a=sol(0);b=sol(1e-6);dist=np.linalg.norm(a-b,axis=0)
def verify():
    c=sol(0,1e-12); assert np.max(np.abs(c[:,:500]-a[:,:500]))<1e-6
    assert abs(dist[0]-1e-6)<1e-12 and dist.max()>1
    return {'distance_max':float(dist.max()),'short_error':float(np.max(np.abs(c[:,:500]-a[:,:500])))}
def visual(d,i,u,g):
    C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
    if i in (1,3,4):
        k=max(2,int(len(t)*u)) if i!=4 else max(2,int(1200*u))
        series=[(a[0,:k],a[2,:k],C)]
        if i in (1,4):series.append((b[0,:k],b[2,:k],A))
        graph(d,g,0,0,(-22,22),(0,50),series,('x','z'))
    elif i==2:flow(d,g,['dx/dt = 10(y − x)','dy/dt = x(28 − z) − y','dz/dt = xy − (8/3)z','Estado inicial (1, 1, 1)'],u)
    elif i==5:
        k=max(2,int(len(t)*u));graph(d,g,0,0,(0,40),(-8,2),[(t[:k],np.log10(np.maximum(dist[:k],1e-8)),A)],('t','log₁₀ d'))
    else:flow(d,g,['Ecuaciones deterministas','Estado inicial incierto','Trayectorias se separan','Horizonte de predicción'],u)
if __name__=='__main__':print(verify())
