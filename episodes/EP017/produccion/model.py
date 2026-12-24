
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

def verify():return {'status':'Clay: unsolved','gap':'schematic, no measured value'}
def visual(d,i,u,g):
 C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i==4 or i==1:
    g['arrow'](d,(220,1380),(220,550),C);g['tx'](d,(150,540),'E',35,C,True)
    d.line((280,1320,850,1320),fill=C,width=8);g['tx'](d,(560,1370),'Vacío E = 0',34,C,True,'mm')
    y=970;d.line((280,y,850,y),fill=A,width=8)
    for j in range(1,5):
        yy=y-j*70;d.line((280,yy,850,yy),fill=g['GRID'],width=4)
    g['arrow'](d,(400,1310),(400,y+10),G,7);g['tx'](d,(430,1130),'Δ > 0',42,G,True)
    g['center'](d,1450,'Espectro esquemático (sin unidades)',27,g['MUTED']);return
 if i in (2,5):
    for r in range(5):
        for c in range(5):
            x=135+c*187;y=620+r*175
            if c<4:d.line((x,y,x+187,y),fill=g['GRID'],width=4)
            if r<4:d.line((x,y,x,y+175),fill=g['GRID'],width=4)
            d.ellipse((x-17,y-17,x+17,y+17),fill=C)
            if i==2:
                a=(r+c)*.8+u*math.pi;g['arrow'](d,(x,y),(x+55*math.cos(a),y+55*math.sin(a)),A,5)
    g['center'](d,1450,'Esquema de grados de libertad locales',28,g['MUTED']);return
 if i==3:flow(d,g,['Conexión A','Curvatura F','dA + A ∧ A','Grupo no conmutativo'],u);return
 flow(d,g,['Grupo gauge compacto simple','Teoría cuántica en ℝ⁴','Existencia no trivial','Brecha positiva Δ'],u)
if __name__=='__main__':print(verify())
