"""Láminas originales, modelos de banda media. Ejecutar con style.py del catálogo."""
from pathlib import Path
import os, sys, json, hashlib
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
from style import *
ROOT=Path(__file__).resolve().parent
def ground(d,x,y):
    line(d,(x,y),(x,y+18),FG,3)
    for i,w in enumerate((36,24,12)):line(d,(x-w/2,y+18+i*9),(x+w/2,y+18+i*9),FG,3)
def node(d,x,y):
    d.ellipse((x-5,y-5,x+5,y+5),fill=TEAL)
def resistor(d,x,y,h,lab,side=1):
    line(d,(x,y),(x,y+20),FG,3)
    d.rectangle((x-13,y+20,x+13,y+h-20),outline=FG,width=3)
    line(d,(x,y+h-20),(x,y+h),FG,3)
    text(d,(x+side*32,y+h/2),lab,24,GOLD,False,"lm" if side==1 else "rm")
def source(d,x,y,h,lab,direction=1,side=1):
    cy=y+h/2
    line(d,(x,y),(x,cy-38),FG,3);line(d,(x,cy+38),(x,y+h),FG,3)
    d.polygon([(x,cy-38),(x+30,cy),(x,cy+38),(x-30,cy)],outline=FG,width=3)
    arrow(d,(x,cy-20*direction),(x,cy+20*direction),TEAL,3,10)
    text(d,(x+side*48,cy),lab,24,TEAL,False,"lm" if side==1 else "rm")
def wire(d,pts):
    for p,q in zip(pts,pts[1:]):line(d,p,q,FG,3)
def pi(d,fet=False,common=None,deg=False):
    # Explicit intrinsic equivalent circuit; top node voltage and terminal labels.
    box(d,(60,264,1020,760),"Equivalente incremental")
    X=330; C=690; R=880; y=410; bottom=650
    names=("G","D","S") if fet else ("B","C","E")
    text(d,(90,y-14),names[0],32,TEAL,True)
    wire(d,[(140,y),(X,y)])
    if not fet:resistor(d,X,y,bottom-y,"rπ")
    else:
        node(d,X,y);text(d,(X-4,y+40),"ig = 0",25,MUTED,False,"ma")
    wire(d,[(590,y),(R,y)])
    text(d,(570,y-50),names[1],32,TEAL,True)
    source(d,C,y,bottom-y,"gm vgs" if fet else "gm vπ",side=-1)
    resistor(d,R,y,bottom-y,"rd" if fet else "ro")
    wire(d,[(X,bottom),(R,bottom)])
    text(d,(590,bottom+15),names[2],32,TEAL,True)
    for a,b in [(X,y),(C,y),(C,bottom),(R,y),(R,bottom)]:node(d,a,b)
    text(d,(96,690),"vgs = vg − vs" if fet else "vπ = vb − ve",27,GOLD)
def arr(d,y,title,rows):
    h=62+sum(max(1,len(t)//50+1)*33+10 for t in rows)
    box(d,(60,y,1020,y+h),title)
    z=y+66
    for s in rows:z=wrapped(d,(86,z),s,905,28,FG,False,6)+10
    return y+h+15
def output(cs,i,total,title,subtitle,blocks,diagram=None):
    im,d=page(cs,title,subtitle,i,total,"ELECTRÓNICA")
    y=265
    if diagram:diagram(d);y=778
    for title,rows in blocks:y=arr(d,y,title,rows)
    assert y<1260,(cs,i,y)
    export(im,cs,i,ROOT)
def top(d,fet,typ):
    box(d,(60,264,1020,760),"Modelo de CA simplificado (rd → ∞)" if fet else "Modelo de CA simplificado (ro → ∞)")
    b,c,e = typ
    names=("G","D","S") if fet else ("B","C","E")
    x=330; y=420; z=610; cx=620
    wire(d,[(150,y),(x,y)]);node(d,x,y)
    text(d,(125,y-45),names[0],27,GOLD)
    if not fet:resistor(d,x,y,z-y,"rπ")
    else:text(d,(x-20,y+34),"ig = 0",23,MUTED,False,"ra")
    source(d,cx,y,z-y,"gm vgs" if fet else "gm vπ",side=1)
    wire(d,[(cx,y),(850,y)])
    text(d,(cx,y-42),names[1],27,GOLD,False,"ma")
    wire(d,[(x,z),(850,z)]);node(d,x,z);node(d,cx,z)
    text(d,(x+25,z+10),names[2],27,GOLD)
    if b=="in":text(d,(86,y+28),"vi",27,TEAL,True)
    elif b=="gnd":wire(d,[(150,y),(150,y+50)]);ground(d,150,y+50)
    if c=="out":
        node(d,850,y);text(d,(885,y-40),"vo",26,TEAL,True)
        resistor(d,850,y,130,"RD" if fet else "RC",side=1);ground(d,850,y+130)
    elif c=="gnd":wire(d,[(850,y),(850,y+40)]);ground(d,850,y+40)
    if e=="in":text(d,(875,z-10),"vi",28,TEAL,True);node(d,850,z)
    elif e=="out":
        node(d,850,z);text(d,(880,z-10),"vo",28,TEAL,True);resistor(d,850,z,80,"RS" if fet else "RE",side=1);ground(d,850,z+80)
    else:
        wire(d,[(620,z),(620,z+42)]);ground(d,620,z+42)
    text(d,(85,715),"Polarización y RL no dibujadas",23,MUTED)
def hdiagram(d):
    box(d,(60,264,1020,760),"Modelo h de emisor común")
    x=220;y=405;bottom=650
    wire(d,[(100,y),(x,y)])
    text(d,(94,y-38),"B",28,GOLD)
    resistor(d,x,y,105,"hie")
    line(d,(x,y+105),(x,y+129),FG,3)
    cy=y+166
    d.polygon([(x,cy-35),(x+30,cy),(x,cy+35),(x-30,cy)],outline=FG,width=3)
    text(d,(x,cy-19),"+",22,TEAL,True,"mm");text(d,(x,cy+16),"−",22,TEAL,True,"mm")
    text(d,(x+45,cy),"hre vce",23,TEAL)
    wire(d,[(x,cy+35),(x,bottom),(860,bottom)])
    wire(d,[(620,y),(860,y)]);text(d,(620,y-40),"C",28,GOLD)
    source(d,680,y,bottom-y,"hfe ib",side=-1);resistor(d,860,y,bottom-y,"1/hoe")
    text(d,(450,bottom+12),"E común",28,TEAL)
    for p in [(680,y),(860,y),(680,bottom),(860,bottom)]:node(d,*p)
def tdiagram(d):
    box(d,(60,264,1020,760),"Modelo T (sin efecto Early)")
    wire(d,[(110,480),(450,480),(690,480)])
    text(d,(100,435),"B",30,GOLD);node(d,450,480)
    source(d,690,350,130,"α ie",side=1)
    text(d,(690,305),"C",30,GOLD,True,"mm")
    resistor(d,450,480,180,"re")
    arrow(d,(395,525),(395,606),TEAL,3);text(d,(375,567),"ie",25,TEAL,False,"rm")
    text(d,(450,675),"E",30,GOLD,True,"ma")
    text(d,(95,710),"α = β/(β+1)     re = VT/IEQ",28,MUTED)
def bjt():
    cs="CS015";N=10
    output(cs,1,N,"BJT: pequeña señal","Linealización alrededor del punto Q",[
      ("1. Resolver continua",["NPN en región activa directa. Hallar IBQ, ICQ, IEQ y VCEQ antes de linealizar. Para PNP se invierten polaridades y flechas de corriente."]),
      ("2. Calcular parámetros",["VT ≈ 26 mV a temperatura ambiente; gm = ICQ/VT; re = VT/IEQ.","rπ = βac/gm; ro ≈ VA/ICQ (efecto Early). Se usa βac ≈ βdc = β para las relaciones con re."]),
      ("3. Construir equivalente de CA",["Cortocircuitar fuentes ideales de tensión DC (VCC a masa de CA); acople y bypass en corto si su reactancia es despreciable.","Conservar fuentes dependientes. Una fuente ideal de corriente DC se abre."]),
      ("4. Resolver",["Av = vo/vi; Zi = vi/ii; Zo = vp/ip con carga externa retirada y entrada anulada."])])
    output(cs,2,N,"BJT: híbrido π","Fuente de corriente controlada por vπ",[
      ("Parámetros",["rπ representa entrada base-emisor; ro modela pendiente de salida entre colector y emisor.","ic = gm vπ + vce/ro. Si ro → ∞, se desprecia el efecto Early."]),
      ("Ejemplo",["ICQ = 1 mA; βac ≈ βdc = 100; VT = 26 mV.","gm = 38,46 mS; rπ = 2,60 kΩ; re ≈ 25,74 Ω."])],lambda d:pi(d))
    output(cs,3,N,"BJT: modelo T","Corriente de emisor como variable de control",[
      ("Equivalencia en región activa",["vbe = re ie, con ie saliendo del emisor.","ic = α ie; ib = (1−α)ie. rπ = (β+1)re."]),
      ("Alcance",["Se puede incorporar ro entre C y E para representar Early. Aquí se omite."])],tdiagram)
    output(cs,4,N,"BJT: parámetros híbridos h","Modelo de cuadripolo en emisor común",[
      ("Dos ecuaciones",["vbe = hie ib + hre vce; ic = hfe ib + hoe vce.","hie [Ω], hfe y hre sin unidad, hoe [S]."]),
      ("Aproximación del examen",["Si hre y hoe son cero: hie ≈ rπ, hfe ≈ βac; salida ideal de corriente."])],hdiagram)
    output(cs,5,N,"Emisor común (CE)","Entrada B, salida C, emisor a tierra de CA",[
      ("Ganancias e impedancias",["R'C = RC || RL || ro; Av = −gm R'C ≈ −R'C/re.","Zi = RB || rπ ≈ RB || βre; Zo = RC || ro sin RL."]),
      ("Emisor sin bypass, ro → ∞",["Av = −β(RC || RL)/(rπ + (β+1)RE).","Zi = RB || [rπ + (β+1)RE]."])],lambda d:top(d,False,("in","out","gnd")))
    output(cs,6,N,"Base común (CB)","Entrada E, salida C, base a tierra de CA",[
      ("CB: base común",["Entrada E, salida C, base en tierra de CA. ro → ∞.","Av = +gm(RC || RL); Zi ≈ re (si RE queda en CA: RE || re); Zo ≈ RC."]),
      ("Aplicación",["Entrada de baja impedancia y buena respuesta en alta frecuencia."])],lambda d:top(d,False,("gnd","out","in")))
    output(cs,7,N,"Colector común (CC)","Seguidor de emisor: entrada B, salida E",[
      ("Ganancia no inversora",["R'E = RE || RL || ro; colector a tierra de CA.","Av = R'E/(R'E + re); Zi = RB || [(β+1)(R'E + re)]."]),
      ("Salida",["Zo = RE || ro || [re + (RB || Rg)/(β+1)], sin RL.","Si ro → ∞, se elimina esa rama."])],lambda d:top(d,False,("in","gnd","out")))
    output(cs,8,N,"Del circuito al resultado","Procedimiento de resolución de ejercicios",[
      ("Polarización por divisor",["VTH = VCC R2/(R1+R2); RTH = R1 || R2.","IBQ = (VTH − VBE)/(RTH + (β+1)RE).","ICQ = β IBQ; VCEQ = VCC − ICQ RC − IEQ RE."]),
      ("Comprobar antes de linealizar",["Para NPN activa: juntura B–E directa, B–C inversa.","Sustituir VCC por tierra de CA; RB = R1 || R2; verificar si RE tiene bypass."]),
      ("Cuatro parámetros",["Av = vo/vi; Zi = vi/ii; Zo = vp/ip con RL retirada y entrada independiente anulada.","Ai = iL/ii = Av Zi/RL si iL entra en la carga resistiva conectada al puerto de salida."]),
      ("Atención",["R'E, R'C y equivalentes en paralelo dependen de las conexiones de CA. No aplicar expresiones sin identificar la configuración."])])
    output(cs,9,N,"Dos polarizaciones de emisor común","Modelo rₑ: de continua a pequeña señal",[
      ("1. Polarización fija: emisor a masa",["RB entre VCC y base; RC entre VCC y colector.", "IBQ = (VCC − VBE)/RB; IEQ = (β+1)IBQ.","ICQ = β IBQ; VCEQ = VCC − ICQ RC."]),
      ("2. Polarización por divisor",["R1 arriba, R2 a tierra; RE en emisor con bypass en CA.", "R′ = R1 || R2; VTH = VCC R2/(R1+R2).","IBQ = (VTH − VBE)/(R′ + (β+1)RE)."]),
      ("3. Equivalente de pequeña señal",["re = 26 mV/IEQ; a temperatura ambiente.","rπ = (β+1)re ≈ βre para β grande.","Polarización fija: Zi ≈ RB || βre; divisor: Zi ≈ R′ || βre.","Zo = RC || ro; Av ≈ −(RC || ro || RL)/re, con emisor a tierra en CA."])])

    im,d=page(cs,"Polarización fija y por divisor","Circuitos de continua y bypass del emisor",10,N,"ELECTRÓNICA")
    def npn(cx,cy):
        line(d,(cx-25,cy-60),(cx-25,cy+60),FG,5)
        wire(d,[(cx-90,cy),(cx-25,cy)])
        wire(d,[(cx-25,cy-27),(cx+65,cy-90)])
        arrow(d,(cx-25,cy+27),(cx+65,cy+90),FG,4,15)
        return (cx-90,cy),(cx+65,cy-90),(cx+65,cy+90)
    box(d,(60,260,1020,715),"1. Polarización fija")
    B,C,E=npn(550,510)
    text(d,(390,322),"VCC",27,TEAL,True)
    wire(d,[(390,360),(615,360)]);node(d,410,360)
    resistor(d,410,360,150,"RB",side=-1);wire(d,[(410,510),B])
    resistor(d,615,360,60,"RC")
    wire(d,[E,(E[0],620)]);ground(d,E[0],620)
    text(d,(85,654),"Emisor a masa. RB fija IBQ.",28,FG)
    box(d,(60,732,1020,1252),"2. Polarización por divisor")
    B,C,E=npn(550,996)
    text(d,(390,785),"VCC",27,TEAL,True);wire(d,[(390,825),(615,825)]);node(d,410,825)
    resistor(d,410,825,171,"R1",side=-1);wire(d,[(410,996),B]);node(d,410,996)
    resistor(d,410,996,135,"R2",side=-1);ground(d,410,1131)
    resistor(d,615,825,81,"RC")
    resistor(d,615,E[1],90,"RE");ground(d,615,E[1]+90)
    # Bypass capacitor in parallel with RE
    wire(d,[E,(790,E[1]),(790,1121)]);node(d,*E);line(d,(770,1121),(810,1121),FG,4);line(d,(770,1133),(810,1133),FG,4);wire(d,[(790,1133),(790,E[1]+90),(615,E[1]+90)]);node(d,615,E[1]+90)
    text(d,(820,1125),"CE",24,GOLD)
    text(d,(85,1220),"RE estabiliza Q; CE puentea RE en banda media.",24,FG)
    export(im,cs,10,ROOT)
if __name__=="__main__":bjt()
