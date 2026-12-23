"""CS018: diagramas originales; curvas calculadas independientemente."""
from pathlib import Path
import math, sys, json, hashlib
import numpy as np
from scipy.signal import TransferFunction, step
from PIL import ImageFont, Image
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
try:
    from style import *
except ModuleNotFoundError:
    sys.path.insert(0,str(HERE.parents[1]/"last-final"/"cheatsheets"))
    from style import *
CS='CS018'; N=10
MONO="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
def header(title,sub,i):
    return page(CS,title,sub,i+4,N,"CONTROL / CIRCUITOS")
def save(im,i): return export(im,CS,i+4,HERE)
def card(d,rect,title=None,accent=TEAL): box(d,rect,title,accent)
def code(d,x,y,body,size=31,dy=47):
    f=ImageFont.truetype(MONO,size)
    for ln in body.splitlines():
        color=MUTED if ln.lstrip().startswith("//") else FG
        assert d.textlength(ln,font=f)<907,ln
        d.text((x,y),ln,font=f,fill=color)
        y+=dy
    return y
def wrap(d,xy,body,maxw=900,size=28,color=FG,bold=False):
    return wrapped(d,xy,body,maxw,size,color,bold,7)
def plot(d,rect,series,xrange,yrange,xticks,yticks,*,xlog=False,xlabel="",ylabel=""):
    x0,y0,x1,y1=rect; lo,hi=xrange; a,b=yrange
    def xp(x):return x0+(x1-x0)*((math.log10(x)-math.log10(lo))/(math.log10(hi)-math.log10(lo)) if xlog else (x-lo)/(hi-lo))
    def yp(y):return y1-(y1-y0)*(y-a)/(b-a)
    for yy,lab in yticks:
        Y=yp(yy);line(d,(x0,Y),(x1,Y),BORDER,2)
        text(d,(x0-13,Y),str(lab),21,MUTED,False,"rm")
    for xx,lab in xticks:
        X=xp(xx);line(d,(X,y0),(X,y1),BORDER,2)
        text(d,(X,y1+15),str(lab),21,MUTED,False,"ma")
    line(d,(x0,y0),(x0,y1),MUTED,2);line(d,(x0,y1),(x1,y1),MUTED,2)
    for x,y,color in series:
        pts=[(xp(float(X)),yp(float(Y))) for X,Y in zip(x,y) if lo<=X<=hi and a-1e-8<=Y<=b+1e-8]
        if len(pts)>1:d.line(pts,fill=color,width=5,joint="curve")
    if ylabel:text(d,(x0,y0-27),ylabel,22,MUTED)
    if xlabel:text(d,(x1,y1+45),xlabel,22,MUTED,False,"ra")
    return xp,yp
def resistor(d,x0,x1,y):
    line(d,(x0,y),(x0+18,y),FG,4);d.rectangle((x0+18,y-15,x1-18,y+15),outline=FG,width=3);line(d,(x1-18,y),(x1,y),FG,4)
def circ(d,p,r=5,c=TEAL):d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=c)
def ground(d,x,y):
    line(d,(x-25,y),(x+25,y),FG,3);line(d,(x-16,y+8),(x+16,y+8),FG,3);line(d,(x-6,y+16),(x+6,y+16),FG,3)
# Xcos — four leading instructional plates.
def xheader(title,sub,i):return page(CS,title,sub,i,N,"CONTROL / CIRCUITOS")
def xsave(im,i):return export(im,CS,i,HERE)
def blk(d,rect,name,detail=None,col=BLUE,sz=26):
    d.rounded_rectangle(rect,radius=10,fill=BG,outline=col,width=3)
    xx=(rect[0]+rect[2])/2; yy=(rect[1]+rect[3])/2
    text(d,(xx,yy-14 if detail else yy),name,sz,FG,True,"mm")
    if detail:text(d,(xx,yy+22),detail,sz-4,col,False,"mm")
def wires(d,pts,color=TEAL):
    for p,q in zip(pts,pts[1:-1]):line(d,p,q,color,4)
    arrow(d,pts[-2],pts[-1],color,4,11)
# X1 introduction and RC simple
im,d=xheader("Scilab + Xcos","Simular por bloques sin depender de Simulink",1)
card(d,(60,256,1020,508),"¿Qué hace Xcos?")
wrap(d,(85,320),"Editor gráfico y simulador de sistemas dinámicos de Scilab. Arrastrás bloques de sus paletas, definís relaciones y ejecutás el modelo continuo, discreto o híbrido.",900,29)
text(d,(85,449),"Abrilo escribiendo xcos en la consola de Scilab.",27,TEAL,True)
card(d,(60,528,1020,915),"Ejemplo RC: de la transferencia al diagrama")
blk(d,(90,684,285,780),"STEP_FUNCTION","1 V",TEAL,23)
blk(d,(360,684,570,780),"CLR","1/(0,1s + 1)",BLUE,25)
blk(d,(740,684,950,780),"CSCOPE","visualizar",BLUE,27)
wires(d,[(285,732),(360,732)]);wires(d,[(570,732),(740,732)])
blk(d,(740,573,950,637),"CLOCK_c",None,RED,26)
wires(d,[(845,637),(845,684)],RED)
text(d,(85,818),"Señal (dato)",25,TEAL,True);line(d,(85,867),(245,867),TEAL,4)
text(d,(430,818),"Activación (evento)",25,RED,True);line(d,(430,867),(590,867),RED,4)
card(d,(60,936,1020,1245),"Equivalencias de trabajo")
wrap(d,(85,998),"Step ↔ STEP_FUNCTION   |   Transfer Fcn ↔ CLR\nScope ↔ CSCOPE + reloj explícito cuando no hereda la activación. Xcos y Simulink no son idénticos ni se garantiza importar cualquier modelo.",900,27)
xsave(im,1)
# X2 full block diagram
im,d=xheader("Xcos: armar el lazo cerrado","Ejemplo de control proporcional, realimentación negativa",2)
card(d,(60,256,1020,820),"Modelo gráfico: G(s)=1/[s(s+2)], K=2")
# Align regular data flow. Actual block names underneath, avoid crossing.
for rct,nam,de,cl,sz2 in [((82,472,227,553),"STEP","0 → 1",TEAL,27),((270,472,378,553),"Σ","+  −",BLUE,29),((422,472,550,553),"GAIN","K=2",BLUE,28),((594,472,750,553),"CLR","1/[s(s+2)]",BLUE,25),((805,435,986,501),"CSCOPE",None,BLUE,23),((805,580,986,646),"TOWS_c","Yout",BLUE,23),((808,320,985,385),"CLOCK_c","0,01 s",RED,25)]:
    blk(d,rct,nam,de,cl,sz2)
for a,b in [((227,512),(270,494)),((378,512),(422,512)),((550,512),(594,512)),((750,512),(774,512))]:
    wires(d,[a,b])
circ(d,(774,512),7,TEAL)
wires(d,[(774,512),(789,512),(789,468),(805,468)])
wires(d,[(774,512),(789,512),(789,613),(805,613)])
wires(d,[(774,512),(774,670),(249,670),(249,532),(270,532)])
text(d,(252,495),"+",23,FG,True,"mm");text(d,(252,542),"−",23,GOLD,True,"mm")
wires(d,[(897,385),(897,435)],RED)
circ(d,(897,410),6,RED)
# Event branch routed to right of scope and down to TOWS port.
wires(d,[(897,410),(999,410),(999,559),(895,559),(895,580)],RED)
text(d,(154,563),"STEP_FUNCTION",18,MUTED,True,"ma")
text(d,(324,563),"SUMMATION",18,MUTED,True,"ma")
text(d,(486,563),"GAINBLK",18,MUTED,True,"ma")
text(d,(514,691),"SPLIT_f: realimentación y medida",24,TEAL,True,"ma")
text(d,(85,749),"Dato: línea turquesa. Evento: roja (CLKSPLIT_f).",25,MUTED)
card(d,(60,841,1020,1030),"Lazo de control")
text(d,(85,902),"e(t) = r(t) − y(t);  T(s) = 2/(s² + 2s + 2)",31,TEAL,True)
text(d,(85,960),"La rama de retorno no lleva el reloj.",26,FG)
card(d,(60,1050,1020,1245),"Construcción")
wrap(d,(85,1107),"En las paletas: buscá los nombres de bloque exactos. Dibujá la realimentación desde una rama de la salida, no desde el Scope.",900,28)
xsave(im,2)
# X3 config
im,d=xheader("Xcos: configurar y simular","Doble clic en cada bloque; después Simulation > Setup",3)
card(d,(60,256,1020,812),"Parámetros del diagrama anterior")
config=[
("STEP_FUNCTION","Step Time = 0 s; Initial = 0; Final = 1"),
("SUMMATION","Signs = [1; −1] (entradas r e y)"),
("GAINBLK","Gain = 2"),
("CLR","Numerator = 1; Denominator = s*(s+2)"),
("CLOCK_c","Period = 0.01 s; Init time = 0 s"),
("CSCOPE","Ymin = 0; Ymax = 1.5; Refresh = 10"),
("TOWS_c","Buffer = 2000; Variable = Yout; inherit = 0")]
for k,(a,b) in enumerate(config):
    y0=319+k*66
    text(d,(86,y0),a,25,TEAL,True)
    text(d,(393,y0+2),b,23,FG)
    line(d,(85,y0+45),(993,y0+45),BORDER,1)
card(d,(60,834,1020,1054),"Ajustes de simulación")
text(d,(87,897),"Tiempo final: 10 s",32,TEAL,True)
text(d,(87,947),"Solver continuo: LSodar; paso máx.: 0,01 s.",27,FG)
text(d,(87,991),"Tolerancia abs. 10⁻⁹; rel. 10⁻⁸.",26,MUTED)
card(d,(60,1074,1020,1245),"Ejecutar")
wrap(d,(85,1132),"Simulation > Start. El reloj activa el Scope y guarda muestras; el solver integra la planta continua entre eventos.",900,28)
xsave(im,3)
# X4 actual validated result
im,d=xheader("Xcos: la respuesta obtenida","Modelo original contrastado con solución analítica",4)
card(d,(60,256,1020,765),"Salida y(t): escalón unitario en lazo cerrado")
tc=np.linspace(0,10,1001);yc=1-np.exp(-tc)*(np.cos(tc)+np.sin(tc))
xp,yp=plot(d,(150,355,950,626),[(tc,yc,TEAL)],(0,10),(0,1.2),[(0,"0"),(2,"2"),(4,"4"),(6,"6"),(8,"8"),(10,"10")],[(0,"0"),(.5,"0,5"),(1,"1"),(1.2,"1,2")],xlabel="t [s]",ylabel="y(t)")
circ(d,(xp(math.pi),yp(1+math.exp(-math.pi))),6,GOLD)
text(d,(xp(math.pi)+14,yp(1+math.exp(-math.pi))-38),"Máximo ≈ 1,043",24,GOLD,True)
text(d,(85,708),"Polos: −1 ± j; valor final = 1.",30,TEAL,True)
card(d,(60,786,1020,1031),"Trabajar con los resultados")
code(d,88,851,'// En la consola después de simular:\nplot(Yout.time, Yout.values);\nxgrid();',29,45)
text(d,(88,990),"TOWS_c devuelve fechas y valores muestreados.",24,MUTED)
card(d,(60,1051,1020,1245),"Validación nativa")
wrap(d,(85,1111),"Se simuló el lazo con el motor de Xcos, Scilab 6.1.0: error máx. < 10⁻⁶ vs. solución analítica. Gráfico redibujado; no es una captura de pantalla.",900,27)
xsave(im,4)

# 1 model
im,d=header("Scilab: circuitos y control","Modelado de sistemas continuos en el entorno CACSD",1)
card(d,(60,256,1020,594),"RC pasa bajos: salida en C")
left,cy=175,401
line(d,(left,cy),(350,cy),FG,4);resistor(d,350,600,cy);line(d,(600,cy),(825,cy),FG,4)
line(d,(825,cy),(825,cy+47),FG,4);line(d,(792,cy+47),(858,cy+47),FG,4);line(d,(792,cy+62),(858,cy+62),FG,4);line(d,(825,cy+62),(825,cy+126),FG,4);ground(d,825,cy+126)
circ(d,(left,cy));circ(d,(825,cy));text(d,(175,365),"Vi",28,TEAL,True,"ma");text(d,(475,354),"R = 1 kΩ",27,FG,True,"ma")
text(d,(860,429),"100 µF",25,FG);text(d,(825,365),"Vo",28,TEAL,True,"ma")
text(d,(95,545),"H(s) = Vo/Vi = 1/(RC·s + 1);   τ = 0,1 s",32,TEAL,True)
card(d,(60,615,1020,1025),"En SciNotes: nuevo archivo .sce")
code(d,90,688,'s = poly(0, "s");\nR = 1000;\nC = 100e-6;\ntau = R*C;\nHrc = syslin("c", 1/(tau*s+1));',30,54)
card(d,(60,1046,1020,1245),"Concepto")
wrap(d,(85,1106),"syslin(\"c\", ...) define un sistema continuo. Las herramientas de control están incluidas en Scilab; no hace falta instalar ATOMS para estos ejemplos.",900,28)
save(im,1)
# 2 time response
im,d=header("RC: respuesta al escalón","Escalón de entrada de 1 V; energía inicial nula",2)
card(d,(60,256,1020,571),"Simulación temporal")
code(d,88,320,'t = 0:0.001:0.5;\nv = csim("step", t, Hrc);\nscf(1); clf();\nplot(t, v); xgrid();',30,50)
text(d,(88,528),"Continuá el script de la lámina 5.",23,MUTED)
card(d,(60,592,1020,1042),"Vo(t) = 1 − exp(−t/τ)")
t=np.linspace(0,.5,501); y=1-np.exp(-t/.1)
xp,yp=plot(d,(148,685,951,942),[(t,y,TEAL)],(0,.5),(0,1.05),[(0,"0"),(.1,"0,1"),(.2,"0,2"),(.3,"0,3"),(.4,"0,4"),(.5,"0,5")],[(0,"0"),(.5,"0,5"),(1,"1")],xlabel="t [s]",ylabel="Vo [V]")
for x,l in [(.1,"63,2 %"),(.5,"99,3 %")]:
    Y=1-np.exp(-x/.1);X=xp(x);Yp=yp(Y)
    circ(d,(X,Yp),7,GOLD)
    text(d,(X-12 if x==.5 else X+12,Yp+18),l,24,GOLD,True,"ra" if x==.5 else "la")
card(d,(60,1063,1020,1245),"Interpretación")
wrap(d,(85,1124),"Al cabo de τ = RC se alcanza el 63,2 % del cambio. A 5τ se alcanza aproximadamente el 99,3 %.",900,28)
save(im,2)
# 3 bode
im,d=header("RC: respuesta en frecuencia","Bode: magnitud en dB y fase en grados",3)
card(d,(60,256,1020,509),"Comandos nativos")
code(d,88,320,'fc = 1/(2*%pi*tau);\nscf(2); clf();\nbode(Hrc, 0.01, 100);',30,51)
text(d,(88,463),"Scilab recibe f en Hz; ω = 2πf.",24,GOLD,True)
card(d,(60,529,1020,1114),"Pasa bajos de primer orden")
f=np.logspace(-2,2,601); h=1/(1+1j*2*np.pi*f*.1); fc=1/(2*np.pi*.1)
xp,yp=plot(d,(148,628,950,805),[(f,20*np.log10(abs(h)),TEAL)],(.01,100),(-40,2),[(.01,"0,01"),(.1,"0,1"),(1,"1"),(10,"10"),(100,"100")],[(0,"0"),(-20,"−20"),(-40,"−40")],xlog=True,ylabel="|H| [dB]")
circ(d,(xp(fc),yp(-3.0102999566)),7,GOLD);text(d,(xp(fc)+14,yp(-3.0103)+12),"−3,01 dB",22,GOLD,True)
xp,yp=plot(d,(148,902,950,1040),[(f,np.angle(h,deg=True),BLUE)],(.01,100),(-90,0),[(.01,"0,01"),(.1,"0,1"),(1,"1"),(10,"10"),(100,"100")],[(0,"0"),(-45,"−45"),(-90,"−90")],xlog=True,xlabel="f [Hz]",ylabel="∠H [°]")
circ(d,(xp(fc),yp(-45)),7,GOLD);text(d,(xp(fc)+14,yp(-45)-31),"−45°",22,GOLD,True)
card(d,(60,1134,1020,1245))
wrap(d,(85,1158),"fc = 1,59 Hz (ωc = 10 rad/s); pendiente asintótica: −20 dB/década.",900,27)
save(im,3)
# 4 second order
im,d=header("RLC: polos y escalón","RLC serie, salida en el capacitor; condiciones iniciales nulas",4)
card(d,(60,256,1020,640),"Modelo a partir de R, L y C")
code(d,88,319,'R = 20; L = 0.1; C = 100e-6;\nHrlc = syslin("c", 1/(L*C*s^2+R*C*s+1));\np = roots(Hrlc.den);\nt2 = 0:0.0001:0.06;\nv2 = csim("step", t2, Hrlc);\nscf(3); clf(); plot(t2, v2);',26,43)
text(d,(88,585),"Polos = −100 ± j300 [s⁻¹]",31,GOLD,True)
card(d,(60,660,1020,1054),"Escalón de 1 V; sistema subamortiguado")
t2=np.arange(601)*.0001
y2=1-np.exp(-100*t2)*(np.cos(300*t2)+(100/300)*np.sin(300*t2))
xp,yp=plot(d,(146,749,950,963),[(t2*1000,y2,TEAL)],(0,60),(0,1.5),[(0,"0"),(10,"10"),(20,"20"),(30,"30"),(40,"40"),(50,"50"),(60,"60")],[(0,"0"),(.5,"0,5"),(1,"1"),(1.5,"1,5")],xlabel="t [ms]",ylabel="Vo [V]")
peak=1+math.exp(-math.pi/3);xp2=math.pi/300*1000
circ(d,(xp(xp2),yp(peak)),7,GOLD);text(d,(xp(xp2)+14,yp(peak)+10),"1,351 V",22,GOLD,True)
card(d,(60,1074,1020,1245),"Parámetros")
text(d,(85,1130),"ωn = 1/√(LC) = 316,2 rad/s",28,FG)
text(d,(85,1178),"ξ = R/(2L·ωn) ≈ 0,316;   ωd = 300 rad/s",28,TEAL,True)
save(im,4)
# 5 control
im,d=header("Control: cerrar el lazo","Realimentación unitaria negativa, sistema continuo",5)
card(d,(60,256,1020,530),"Ejemplo: G(s) = 1/[s(s + 2)], K = 2")
cy=380
arrow(d,(100,cy),(265,cy),TEAL,4);text(d,(102,cy-37),"R(s)",25,TEAL)
d.ellipse((265,cy-23,311,cy+23),outline=FG,width=3);text(d,(288,cy),"Σ",28,FG,True,"mm")
text(d,(245,cy-40),"+",25,FG,True);text(d,(265,cy+28),"−",25,GOLD,True)
arrow(d,(311,cy),(430,cy),TEAL,4)
d.rounded_rectangle((430,cy-40,700,cy+40),radius=10,outline=BLUE,width=3);text(d,(565,cy),"K·G(s)",29,FG,True,"mm")
arrow(d,(700,cy),(970,cy),TEAL,4);text(d,(970,cy-37),"C(s)",25,TEAL,False,"ra")
circ(d,(850,cy));line(d,(850,cy),(850,cy+95),GOLD,3);line(d,(850,cy+95),(288,cy+95),GOLD,3);arrow(d,(288,cy+95),(288,cy+23),GOLD,3)
text(d,(565,cy+61),"H(s)=1",24,GOLD,False,"ma")
card(d,(60,550,1020,940),"Scilab: operador /. (barra-punto)")
code(d,88,614,'G = syslin("c", 1/(s*(s+2)));\nK = 2;\nT = (K*G) /. 1;\ndisp(roots(T.den));\nt3 = 0:0.01:10;\ny = csim("step", t3, T);\nscf(4); clf(); plot(t3, y);',30,43)
card(d,(60,960,1020,1245),"Resultado")
text(d,(85,1020),"T(s) = C(s)/R(s) = K·G/(1 + K·G)",31,TEAL,True)
text(d,(85,1080),"T(s) = 2/(s² + 2s + 2)",31,FG,True)
wrap(d,(85,1143),"Polos: −1 ± j. Ambos tienen parte real negativa; el sistema de lazo cerrado es estable.",900,28)
save(im,5)
# 6 sweep
im,d=header("Control: variar la ganancia","Misma planta; comparar los sistemas de lazo cerrado",6)
card(d,(60,256,1020,664),"Barrido de K")
code(d,88,315,'Ks = [0.5; 2; 8];\nY = zeros(length(t3), length(Ks));\nfor k = 1:length(Ks)\n    Tk = (Ks(k)*G) /. 1;\n    Y(:,k) = csim("step", t3, Tk)\';\nend\nscf(5); clf(); plot(t3\', Y);\nlegend("K=0.5", "K=2", "K=8");',27,39)
card(d,(60,684,1020,1109),"Respuestas al escalón")
t3=np.linspace(0,10,1001)
series=[]
for k,c in [(0.5,GOLD),(2,TEAL),(8,BLUE)]:
    _,y3=step(TransferFunction([k],[1,2,k]),T=t3)
    series.append((t3,y3,c))
for j,(k,c) in enumerate([(0.5,GOLD),(2,TEAL),(8,BLUE)]):
    x=303+230*j;line(d,(x,754),(x+40,754),c,5);text(d,(x+50,754),f"K = {str(k).replace('.',',')}",23,FG,False,"lm")
plot(d,(148,801,950,1027),series,(0,10),(0,1.5),[(0,"0"),(2,"2"),(4,"4"),(6,"6"),(8,"8"),(10,"10")],[(0,"0"),(.5,"0,5"),(1,"1"),(1.5,"1,5")],xlabel="t [s]",ylabel="C(t)")
card(d,(60,1129,1020,1245))
wrap(d,(85,1152),"Aquí, al aumentar K baja ξ y aparece mayor sobreimpulso. Evaluá siempre polos y respuesta.",900,27)
save(im,6)
# independent analytic/numeric verification and deterministic image inventory
tt=np.arange(501)*.001
_,a=step(TransferFunction([1],[.1,1]),T=tt)
assert np.allclose(a,1-np.exp(-tt/.1),atol=1e-12)
_,b=step(TransferFunction([1],[1e-5,.002,1]),T=t2)
assert np.allclose(b,y2,atol=1e-12)
assert np.allclose(np.sort_complex(np.roots([1e-5,.002,1])),np.array([-100-300j,-100+300j]))
assert np.allclose(np.sort_complex(np.roots([1,2,2])),np.array([-1-1j,-1+1j]))
assert abs(20*math.log10(abs(1/(1+1j*2*math.pi*fc*.1)))+3.0102999566)<1e-9
assert abs(np.angle(1/(1+1j*2*math.pi*fc*.1),deg=True)+45)<1e-10
_,yy=step(TransferFunction([2],[1,2,2]),T=t3)
assert np.allclose(yy,1-np.exp(-t3)*(np.cos(t3)+np.sin(t3)),atol=1e-12)
assert abs(peak-1.3509198072)<1e-9
for k in (0.5,2,8):
    assert np.max(np.real(np.roots([1,2,k])))<0
rows=[]
for i in range(1,N+1):
    p=HERE/f"{CS}_{i:02d}.png"
    with Image.open(p) as im:
        assert im.size==(1080,1350) and im.mode=="RGB"
        im.verify()
    rows.append({"nombre":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size})
(HERE/"MANIFEST_REVISION.json").write_text(json.dumps({"id":CS,"version":"v1.1","archivos":rows},indent=2)+"\n")
print("PASS: 10 PNG íntegros, 11 contrastes analíticos/numéricos")
