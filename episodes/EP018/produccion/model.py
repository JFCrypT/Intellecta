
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

def verify():return {'status':'Clay: solved','sphere':'2D analogy; theorem S³'}
def visual(d,i,u,g):
 C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i in (1,2,3):
    if i==3:
        d.ellipse((125,650,910,1310),fill=g['PANEL'],outline=C,width=7);d.ellipse((350,830,685,1130),fill=g['BG'],outline=C,width=7)
        d.ellipse((255,760,780,1200),outline=A,width=10);g['center'](d,1415,'Lazo no contraíble (esquema 2D)',30,A);return
    d.ellipse((145,570,885,1360),fill=g['PANEL'],outline=C,width=7)
    for k in [-.7,-.35,0,.35,.7]:
        y=960+k*315;rw=330*math.sqrt(1-k*k);d.ellipse((510-rw,y-38,510+rw,y+38),outline=g['GRID'],width=3)
    r=245*(1-u)+38;d.ellipse((510-r,950-r*.38,510+r,950+r*.38),outline=A,width=8)
    g['center'](d,1430,'Lazo contráctil · analogía 2D',30,A);return
 if i==4:flow(d,g,['Variedad de dimensión 3','Cerrada (compacta, sin borde)','Simplemente conexa','Homeomorfa a S³'],u);return
 if i==5:
    flow(d,g,['Métrica inicial g','∂g/∂t = −2 Ric(g)','Control de singularidades','Geometrización'],u);return
 flow(d,g,['1904: formulación','2002–2003: Perelman','Verificación independiente','Clay: RESUELTO'],u)
if __name__=='__main__':print(verify())
