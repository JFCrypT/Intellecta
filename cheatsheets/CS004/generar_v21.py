"""CS004: álgebra de bloques; diagramas de señales originales."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from style import *
from control_style import *
CS="CS004";TOTAL=4
def tag(d,x,y,label,color=MUTED,anchor="mm",sz=24):text(d,(x,y),label,sz,color,False,anchor)
def sumplus(d,x,y):tag(d,x-29,y-23,"+",TEAL,sz=22)
def plusminus(d,x,y,sign="±"):tag(d,x-29,y+24,sign,GOLD,sz=22)
def diagram_sum(d,x,y,w=20):
    junction(d,x,y);sumplus(d,x,y);plusminus(d,x,y)
# 1
im,d=page(CS,"Álgebra de bloques","Reducción SISO • sistemas lineales invariantes",1,TOTAL,"CONTROL")
box(d,(60,258,1020,550),"1. Serie")
y=393
tag(d,130,y-40,"R");arrow(d,(105,y),(260,y));block(d,325,y,130,"G₁");arrow(d,(390,y),(565,y));block(d,630,y,130,"G₂");arrow(d,(695,y),(935,y));tag(d,929,y-40,"C")
eq(im,(540,494),r"\frac{C}{R}=G_2G_1",36,TEAL,"mm")
box(d,(60,568,1020,874),"2. Paralelo")
y=720
tag(d,115,y-27,"R");arrow(d,(100,y),(255,y));pick(d,255,y)
poly(d,[(255,y),(255,y-56),(435,y-56)]);block(d,500,y-56,130,"G₁",56)
poly(d,[(255,y),(255,y+56),(435,y+56)]);block(d,500,y+56,130,"G₂",56)
poly(d,[(565,y-56),(760,y-56),(760,y-20)]);poly(d,[(565,y+56),(760,y+56),(760,y+20)])
junction(d,760,y);tag(d,730,y-34,"+",TEAL,sz=22);tag(d,730,y+34,"±",GOLD,sz=22);arrow(d,(780,y),(945,y));tag(d,931,y-33,"C")
eq(im,(540,832),r"\frac{C}{R}=G_1\pm G_2",34,TEAL,"mm")
box(d,(60,892,1020,1236),"3. Realimentación")
y=1001
tag(d,120,y-40,"R");arrow(d,(105,y),(235,y));junction(d,255,y);sumplus(d,255,y);plusminus(d,255,y)
arrow(d,(275,y),(435,y));block(d,505,y,140,"G");arrow(d,(575,y),(935,y));pick(d,825,y);tag(d,934,y-40,"C")
poly(d,[(825,y),(825,y+91),(600,y+91)]);block(d,525,y+91,150,"H",62);poly(d,[(450,y+91),(255,y+91),(255,y+20)])
eq(im,(340,1196),r"M_- = \frac{G}{1+GH}",28,TEAL,"mm");eq(im,(739,1196),r"M_+ = \frac{G}{1-GH}",28,GOLD,"mm");tag(d,340,1146,"Negativa (−)",TEAL,sz=22);tag(d,739,1146,"Positiva (+)",GOLD,sz=22)
export(im,CS,1)
# 2: moving sum
im,d=page(CS,"Mover un sumador","No cambia la señal de salida. V: señal adicional.",2,TOTAL,"CONTROL")
# case A: original before, result after
box(d,(60,260,1020,727),"A. Delante → detrás del bloque")
def sum_before(d,y,left=110,comp=None):
    tag(d,left+15,y-39,"U");arrow(d,(left,y),(285,y));diagram_sum(d,305,y)
    tag(d,115,y+77,"V")
    if comp:
        arrow(d,(115,y+48),(169,y+48));block(d,219,y+48,100,comp,42);poly(d,[(269,y+48),(305,y+48),(305,y+20)])
    else:poly(d,[(115,y+48),(305,y+48),(305,y+20)])
    arrow(d,(325,y),(572,y));block(d,637,y,130,"G");arrow(d,(702,y),(937,y));tag(d,925,y-38,"C")
def sum_after(d,y,comp=None):
    tag(d,125,y-39,"U");arrow(d,(110,y),(280,y));block(d,345,y,130,"G")
    arrow(d,(410,y),(735,y));diagram_sum(d,755,y)
    tag(d,135,y+78,"V")
    if comp:
        arrow(d,(125,y+48),(419,y+48));block(d,474,y+48,110,comp,42);poly(d,[(529,y+48),(755,y+48),(755,y+20)])
    else:poly(d,[(125,y+48),(755,y+48),(755,y+20)])
    arrow(d,(775,y),(937,y));tag(d,925,y-35,"C")
sum_before(d,379);tag(d,540,468,"↓ transformación equivalente",TEAL,sz=25)
sum_after(d,545,"G")
eq(im,(540,686),r"C=G(U\pm V)=GU\pm GV",31,TEAL,"mm")
box(d,(60,743,1020,1193),"B. Detrás → delante del bloque")
sum_after(d,851);tag(d,540,940,"↓ transformación equivalente",TEAL,sz=25)
sum_before(d,1011,comp="1/G")
eq(im,(540,1153),r"C=GU\pm V=G(U\pm V/G)",30,TEAL,"mm")
note(d,1210,"1/G exige G invertible; el inverso algebraico puede no ser realizable.",MUTED,25)
export(im,CS,2)
# 3: moving pickoff
im,d=page(CS,"Mover una toma","La rama conserva su señal original W",3,TOTAL,"CONTROL")
def pick_before(d,y,comp=None):
    tag(d,125,y-41,"U");arrow(d,(110,y),(420,y));pick(d,275,y);block(d,485,y,130,"G");arrow(d,(550,y),(935,y));tag(d,925,y-39,"C")
    if comp:
        poly(d,[(275,y),(275,y+62),(500,y+62)]);block(d,560,y+62,120,comp,47);arrow(d,(620,y+62),(936,y+62))
    else:poly(d,[(275,y),(275,y+62),(936,y+62)])
    tag(d,950,y+62,"W",BLUE,anchor="lm",sz=22)
def pick_after(d,y,comp=None):
    tag(d,125,y-41,"U");arrow(d,(110,y),(305,y));block(d,370,y,130,"G");arrow(d,(435,y),(937,y));pick(d,550,y);tag(d,925,y-39,"C")
    if comp:
        poly(d,[(550,y),(550,y+62),(680,y+62)]);block(d,740,y+62,120,comp,47);arrow(d,(800,y+62),(936,y+62))
    else:poly(d,[(550,y),(550,y+62),(936,y+62)])
    tag(d,950,y+62,"W",BLUE,anchor="lm",sz=22)
box(d,(60,260,1020,718),"A. Toma antes → después de G")
pick_before(d,378);tag(d,540,464,"↓ transformación equivalente",TEAL,sz=25);pick_after(d,541,"1/G")
eq(im,(540,682),r"W=U=\frac{C}{G}",31,TEAL,"mm")
box(d,(60,735,1020,1192),"B. Toma después → antes de G")
pick_after(d,849);tag(d,540,936,"↓ transformación equivalente",TEAL,sz=25);pick_before(d,1010,"G")
eq(im,(540,1154),r"W=C=GU",31,TEAL,"mm")
note(d,1210,"La toma es una copia de la señal; no la divide. 1/G solo si G es invertible.",MUTED,25)
export(im,CS,3)
# 4 worked example: v2.1, explicit numerator/denominator rule; no changes to plates 1–3.
im,d=page(CS,"Ejemplo de reducción","Serie + realimentación negativa no unitaria",4,TOTAL,"CONTROL")
box(d,(60,258,1020,538),"1. Diagrama inicial")
y=358
tag(d,110,y-35,"R");arrow(d,(95,y),(190,y));junction(d,210,y);sumplus(d,210,y);plusminus(d,210,y,"−")
arrow(d,(230,y),(345,y));tag(d,290,y-35,"E");block(d,400,y,110,"2");arrow(d,(455,y),(565,y));block(d,665,y,200,"1/(s+1)");arrow(d,(765,y),(944,y));pick(d,854,y);tag(d,931,y-36,"C")
poly(d,[(854,y),(854,y+94),(605,y+94)]);block(d,540,y+94,130,"1/2",52)
poly(d,[(475,y+94),(210,y+94),(210,y+20)])
eq(im,(540,509),r"G_1=2,\quad G_2=\frac{1}{s+1},\quad H=\frac{1}{2}",24,FG,"mm")
box(d,(60,550,1020,701),"2. Reducir la serie")
eq(im,(540,650),r"G=G_1G_2=\frac{2}{s+1}",34,TEAL,"mm")
box(d,(60,715,1020,1198),"3. Cerrar el lazo: regla de numeradores y denominadores")
eq(im,(540,807),r"G=\frac{N_G}{D_G},\quad H=\frac{N_H}{D_H},\quad M=\frac{C}{R}",29,FG,"mm")
tag(d,295,852,"Negativa (−)",TEAL,sz=23);tag(d,785,852,"Positiva (+)",GOLD,sz=23)
eq(im,(295,903),r"M_- = \frac{N_G D_H}{D_G D_H+N_G N_H}",28,TEAL,"mm")
eq(im,(785,903),r"M_+ = \frac{N_G D_H}{D_G D_H-N_G N_H}",28,GOLD,"mm")
eq(im,(540,970),r"N_G=2,\quad D_G=s+1,\quad N_H=1,\quad D_H=2",25,FG,"mm")
eq(im,(540,1030),r"M_-=\frac{2\cdot2}{(s+1)\cdot2+2\cdot1}=\frac{2}{s+2}",31,TEAL,"mm")
tag(d,540,1090,"Polo: s = −2. Ganancia estática: M(0) = 1.",FG,sz=26)
y=1150;tag(d,110,y-32,"R");arrow(d,(95,y),(415,y));block(d,540,y,250,"2/(s+2)",60);arrow(d,(665,y),(945,y));tag(d,930,y-32,"C")
note(d,1205,"Hipótesis: LTI SISO, condiciones iniciales nulas. No cancelar polos/ceros sin comprobar estabilidad interna.",MUTED,24)
export(im,CS,4)
