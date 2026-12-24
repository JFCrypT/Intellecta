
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

def verify():
 assert all(n+0==n for n in range(1000));assert 2+2!=5;return {'python_examples':1000,'Lean_execution':'not claimed'}
def visual(d,i,u,g):
 C,A,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i==3:
    box(d,g,95,600,825,300,'example (n : Nat) :|  n + 0 = n := by|  simp',C,37)
    flow(d,g,[''],u) if False else None
    box(d,g,95,1000,825,240,'Tipo: número natural|Enunciado: igualdad',G,37);return
 if i==5:
    box(d,g,95,600,825,240,'example : 2 + 2 = 5 := by|  decide',A,36)
    box(d,g,95,950,825,240,'RECHAZADO|Proposición falsa',g['PINK'],40);return
 if i==4:flow(d,g,['Enunciado formal','Táctica / IA','Término de prueba','Kernel: verificar'],u);return
 if i==6:flow(d,g,['Enunciado correcto','Axiomas e hipótesis','Sin sorry ni huecos','Revisión de correspondencia'],u);return
 flow(d,g,['Pregunta matemática','Propuesta de la IA','Formalización','Verificación independiente'],u)
if __name__=='__main__':print(verify())
