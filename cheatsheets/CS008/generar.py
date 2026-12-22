"""CS008: compuertas lógicas combinacionales. Símbolos ANSI dibujados por curvas."""
from pathlib import Path
import sys
import math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *
CS="CS008"; TOTAL=3
def mkpage(title,sub,idx):return page(CS,title,sub,idx,TOTAL,"ELECTRÓNICA DIGITAL")
def save(im,i):return export(im,CS,i)
def c(d,xy,s,size=28,color=FG,bold=False):text(d,xy,s,size,color,bold,"mm")
def label(d,x,y,s,size=27,color=MUTED,bold=False):text(d,(x,y),s,size,color,bold)
truth=lambda a,b:(a&b,a|b,a^b,1-(a&b),1-(a|b),1-(a^b))
PAIRS=[(0,0),(0,1),(1,0),(1,1)]
def bezier(p0,p1,p2,p3,n=48):
    return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0],(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in np.linspace(0,1,n)]
def gate(d,name,cx,cy,scale=1):
    """Direct drawing with input wires ending at ANSI gate outline (or XOR auxiliary arc)."""
    col=FG; wirec=BLUE; output=TEAL
    def point(x,y):return (cx+scale*x,cy+scale*y)
    def path(points,color=FG,w=4):d.line([point(*q) for q in points],fill=color,width=max(2,round(scale*w)),joint="curve")
    def tag(x,y,t,col=FG,sz=25):c(d,point(x,y),t,max(19,round(scale*sz)),col,True)
    def bubble(x,y,r=9):
        d.ellipse((*point(x-r,y-r),*point(x+r,y+r)),fill=PANEL,outline=col,width=max(2,round(scale*4)))
    invert=name in ("NAND","NOR","XNOR","NOT")
    base={"NAND":"AND","NOR":"OR","XNOR":"XOR"}.get(name,name)
    if base=="NOT":
        path([(-80,-49),(-80,49),(51,0),(-80,-49)],col,5)
        path([(-139,0),(-80,0)],wirec,4);tag(-155,0,"A",wirec)
        bubble(60,0);path([(69,0),(139,0)],output,4);tag(156,0,"Y",output)
        return 
    if base=="AND":
        pts=[(-80,-50),(-12,-50)]
        pts += [(-12+77*math.cos(a),50*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,50)]
        pts.extend([(-80,50),(-80,-50)])
        path(pts,col,5)
        rear=[(-80,-25),(-80,25)]
        for (x,y),lab in zip(rear,("A","B")):
            path([(-139,y),(x,y)],wirec,4);tag(-155,y,lab,wirec)
    else:
        # concave trailing edge, convex output curves.
        upper=bezier((-80,-50),(-11,-63),(40,-41),(65,0))
        lower=bezier((65,0),(40,41),(-11,63),(-80,50))
        rear=bezier((-80,50),(-40,20),(-40,-20),(-80,-50))
        path(upper+lower+rear,col,5)
        extra=-20 if base=="XOR" else 0
        if extra:path([(x+extra,y) for x,y in rear],col,4)
        for y,lab in [(-25,"A"),(25,"B")]:
            r=min(rear,key=lambda p:abs(p[1]-y))
            path([(-139,y),(r[0]+extra,y)],wirec,4);tag(-155,y,lab,wirec)
    if invert:
        bubble(74,0)
        path([(83,0),(139,0)],output,4)
    else:path([(65,0),(139,0)],output,4)
    tag(156,0,"Y",output)

def mini_table(d,x,y,width,typ):
    # Horizontal mini table: each column one input combination, bottom row output.
    if typ=="NOT":
        rows=[["A","0","1"],["Y","1","0"]]
    else:
        idx={"AND":0,"OR":1,"XOR":2}[typ]
        rows=[["A","0","0","1","1"],["B","0","1","0","1"],["Y",*[str(truth(a,b)[idx]) for a,b in PAIRS]]]
    rw=width/len(rows[0]);rh=32
    for i,r in enumerate(rows):
        y2=y+i*rh
        if i==len(rows)-1:d.rounded_rectangle((x,y2,x+width,y2+rh),8,fill="#164249")
        for j,v in enumerate(r):
            c(d,(x+rw*(j+.5),y2+rh/2),v,24,TEAL if i==len(rows)-1 else FG,i==len(rows)-1)

def basecard(d,rect,name,caption,eq,desc):
    x0,y0,x1,y1=rect;cx=(x0+x1)/2
    box(d,rect)
    label(d,x0+24,y0+22,name,37,TEAL,True)
    label(d,x0+24,y0+73,caption,25,MUTED)
    gate(d,name,cx,y0+171,1.0)
    c(d,(cx,y0+253),eq,34,FG,True)
    yy=wrapped(d,(x0+24,y0+295),desc,x1-x0-48,27,FG,False,7)
    assert yy<y0+371,(name,yy)
    mini_table(d,x0+24,y0+365,x1-x0-48,name)
def page1():
    im,d=mkpage("Compuertas lógicas","Símbolos ANSI, función booleana y tabla de verdad",1)
    basecard(d,(60,258,530,730),"AND","Conjunción","Y = A · B","Y vale 1 sólo si ambas entradas valen 1.")
    basecard(d,(550,258,1020,730),"OR","Disyunción inclusiva","Y = A + B","Y vale 1 si al menos una entrada vale 1.")
    basecard(d,(60,750,530,1222),"XOR","Disyunción exclusiva","Y = A ⊕ B","Y vale 1 si las dos entradas son distintas.")
    basecard(d,(550,750,1020,1222),"NOT","Negación","Y = ¬A","Invierte el valor lógico de una entrada.")
    label(d,63,1241,"Lógica positiva: 0 y 1 son estados lógicos, no tensiones universales.",22,MUTED)
    return save(im,1)
def page2():
    im,d=mkpage("Compuertas complementarias","La burbuja de salida indica una inversión",2)
    for i,(n,eq,desc) in enumerate([("NAND","Y = ¬(A · B)","0 sólo si A=B=1."),("NOR","Y = ¬(A + B)","1 sólo si A=B=0."),("XNOR","Y = ¬(A ⊕ B)","1 si A y B son iguales.")]):
        x=60+i*326; r=(x,258,x+308,626)
        box(d,r)
        c(d,(x+154,303),n,34,TEAL,True)
        gate(d,n,x+154,413,.79)
        c(d,(x+154,502),eq,27,FG,True)
        wrapped(d,(x+20,549),desc,268,24,FG,False,6)
    box(d,(60,649,1020,1040),"TABLA GENERAL (DOS ENTRADAS)")
    x0=83;x1=997; widths=(77,77,126,126,126,126,126,130)
    edges=[x0]
    for w in widths:edges.append(edges[-1]+w)
    assert edges[-1]==x1
    rows=[["A","B","AND","OR","XOR","NAND","NOR","XNOR"]]+[[a,b,*truth(a,b)] for a,b in PAIRS]
    cy=705;rh=56
    for i,row in enumerate(rows):
        y=cy+rh*i
        if i==0:d.rounded_rectangle((x0,y,x1,y+rh),10,fill="#164249")
        for j,val in enumerate(row):
            c(d,((edges[j]+edges[j+1])/2,y+rh/2),str(val),24 if i==0 else 31,TEAL if i==0 else FG if j<2 else BLUE if val==1 else MUTED,i==0 or j>=2)
        if i!=0:line(d,(x0,y+rh),(x1,y+rh),BORDER,2)
    label(d,85,1000,"NOT es unaria: 0→1 y 1→0.",27,MUTED)
    box(d,(60,1061,1020,1225),"LECTURA RÁPIDA")
    y=wrapped(d,(85,1115),"NAND = NOT(AND); NOR = NOT(OR); XNOR = NOT(XOR).",890,28,FG,False,6)
    y=wrapped(d,(85,y+10),"NAND y NOR son universales: cada una permite construir cualquier función booleana.",890,26,TEAL,True,6)
    label(d,63,1241,"Fuentes: hojas de datos TI de las familias 74HC.",22,MUTED)
    return save(im,2)
def iec_gate(d,name,cx,cy):
    invert=name in ("NAND","NOR","XNOR","NOT")
    base={"NAND":"AND","NOR":"OR","XNOR":"XOR"}.get(name,name)
    glyph={"AND":"&","OR":"≥1","XOR":"=1","NOT":"1"}[base]
    d.rectangle((cx-80,cy-45,cx+80,cy+45),outline=FG,width=4)
    c(d,(cx,cy),glyph,33)
    for offset in ([0] if base=="NOT" else [-24,24]):
        line(d,(cx-132,cy+offset),(cx-80,cy+offset),BLUE,4)
    if invert:
        d.line([(cx+80,cy-17),(cx+103,cy),(cx+80,cy)],fill=FG,width=4)
        line(d,(cx+103,cy),(cx+132,cy),TEAL,4)
    else:line(d,(cx+80,cy),(cx+132,cy),TEAL,4)
def page3():
    im,d=mkpage("Dos notaciones de compuertas","Símbolos de contorno ANSI y rectangulares IEC",3)
    box(d,(60,260,1020,1090))
    for x,t in [(155,"FUNCIÓN"),(445,"ANSI"),(790,"IEC")]:
        c(d,(x,305),t,27,TEAL,True)
    for i,n in enumerate(["AND","OR","NOT","NAND","NOR","XOR","XNOR"]):
        y=380+i*106
        c(d,(155,y),n,28,FG,True)
        gate(d,n,445,y,.7)
        iec_gate(d,n,790,y)
        if i<6:line(d,(80,y+53),(1000,y+53),BORDER,2)
    box(d,(60,1110,1020,1249))
    wrapped(d,(85,1134),"IEC: & exige todas las entradas; ≥1, al menos una; =1, exactamente una (aquí dos entradas). La marca de negación invierte la salida.",900,30,FG,False,5)
    return save(im,3)
def main():
    for p in (page1(),page2(),page3()):print(p)
if __name__=="__main__":main()
