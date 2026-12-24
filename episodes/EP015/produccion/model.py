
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

import itertools
V='ABCDEF';E={frozenset(x) for x in ['AB','BC','CD','DE','EF','AC','BE','CF']}
def check(p):return len(p)==6 and set(p)==set(V) and all(frozenset((a,b)) in E for a,b in zip(p,p[1:]))
def verify():
 assert check('ABCDEF') and not check('AFBCDE')
 return sum(check(p) for p in itertools.permutations(V))
def visual(d,i,u,g):
 C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i<=3:
    points={q:(512+315*math.cos(2*math.pi*j/6-math.pi/2),940+315*math.sin(2*math.pi*j/6-math.pi/2)) for j,q in enumerate(V)}
    for e in sorted(E,key=lambda e:sorted(e)):
        a,b=[points[x] for x in sorted(e)];d.line((a,b),fill=g['GRID'],width=6)
    if i==3:
        for j,(a,b) in enumerate(zip(V,V[1:])):
            if j<max(1,int(u*5)):g['arrow'](d,points[a],points[b],G,8)
    for q,(x,y) in points.items():
        d.ellipse((x-58,y-58,x+58,y+58),fill=g['PANEL'],outline=C,width=5);g['tx'](d,(x,y),q,44,C,True,'mm')
    return
 if i==4:flow(d,g,['6 ciudades → 6! = 720','10 ciudades → 10! = 3.628.800','Certificado: revisar cada arista','Enumeración no prueba dificultad'],u)
 elif i==5:
    d.rounded_rectangle((95,550,930,1410),48,fill=g['PANEL'],outline=A,width=6);g['center'](d,600,'NP',60,A,True)
    d.ellipse((195,800,825,1320),fill=g['BG'],outline=C,width=6);g['center'](d,950,'P',64,C,True);g['center'](d,1050,'Incluida en NP',38,g['WHITE']);g['center'](d,1350,'No indica inclusión estricta',28,g['MUTED'])
 else:flow(d,g,['P = NP  ¿?','Camino hamiltoniano: NP completo','Algoritmo polinómico implicaría P = NP','Problema abierto'],u)
if __name__=='__main__':print('valid paths',verify())
