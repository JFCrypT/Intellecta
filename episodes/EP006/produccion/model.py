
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

A=list(range(1,32,2))
def search(a,target):
 lo,hi=0,len(a)-1;h=[]
 while lo<=hi:
    mid=(lo+hi)//2;h.append((lo,hi,mid))
    if a[mid]==target:return mid,h
    if a[mid]<target:lo=mid+1
    else:hi=mid-1
 return None,h
idx,H=search(A,29)
def verify():
 for n in range(1,130):
    a=list(range(0,n*2,2))
    for x in range(-1,n*2+1):
        i,h=search(a,x);assert i==(a.index(x) if x in a else None)
        assert len(h)<=n.bit_length()
 return {'example':H,'index':idx,'bound':1000000 .bit_length()}
def visual(d,i,u,g):
 C,A1,G=g['CYAN'],g['AMBER'],g['GREEN']
 if i==6:
    flow(d,g,['n = 16 → hasta 5','n = 1.024 → hasta 11','n = 1.000.000 → hasta 20','O(log n) comparaciones'],u);return
 stages=H[:max(1,min(len(H),i-2))] if i>=3 else [H[0]]
 if i==4:stages=H[1:3]
 if i==5:stages=H
 for j,(lo,hi,m) in enumerate(stages):
    yy=550+j*205
    for k,v in enumerate(A):
        xx=98+(k%8)*103;y=yy+(k//8)*68
        col=A1 if k==m else C if lo<=k<=hi else g['GRID']
        if v==29 and i==5:col=G
        d.rounded_rectangle((xx,y,xx+94,y+60),9,fill=g['PANEL'],outline=col,width=3);g['tx'](d,(xx+47,y+30),v,29,col,True,'mm')
    g['center'](d,yy+143,f'[{lo}, {hi}] → medio {m}: valor {A[m]}',29,A1)
 if i in (1,2):box(d,g,100,850,822,240,'29: objetivo|Lista impar ascendente',C)
if __name__=='__main__':print(verify())
