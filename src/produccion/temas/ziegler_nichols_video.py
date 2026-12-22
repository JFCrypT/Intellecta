"""Render educativo EP030; gráficos calculados, sin pruebas en planta real."""
from pathlib import Path
from PIL import ImageDraw
from . import ziegler_nichols as m
from .revision import AMBER,MUTED,DIM,TEAL,WHITE,base,caja,cues,linea,progreso,txt

GUION=Path(__file__).resolve().parents[3]/"episodes/EP030/produccion/guion.srt"
CUES=cues(GUION); DURATION=CUES[-1][1]; MINIMO_ESCENA=5.
AZUL="#67B9FF"; ROJO="#FFA095"; PANEL="#0B202B"
HEAD=(
 ("Ziegler–Nichols: dos métodos","Dos procedimientos de sintonización de PID"),
 ("Método 1 · curva de reacción","LAZO ABIERTO · escalón unitario"),
 ("Método 1 · tangente en la S","LAZO ABIERTO · punto de inflexión"),
 ("Método 1 · ajuste PID","CURVA DE REACCIÓN · Ogata, tabla 8-1"),
 ("Método 1 · ganancias PID","De la forma ideal a la forma paralela"),
 ("Método 2 · sólo proporcional","LAZO CERRADO · Ki = 0, Kd = 0"),
 ("Método 2 · buscar Kᵤ","Aumentar Kp hasta oscilación sostenida"),
 ("Método 2 · medir Tᵤ","Período de oscilación sostenida"),
 ("Método 2 · ajuste PID","GANANCIA ÚLTIMA · Ogata, tabla 8-2"),
 ("Método 2 · ganancias PID","Conversión a forma paralela"),
 ("Método 2 · implementación","Ganancias sintonizadas en el algoritmo PID"),
 ("Dos métodos independientes","Primero lazo abierto; segundo lazo cerrado"),
 ("Punto de partida, no receta","Validar desempeño, límites y seguridad"),
)


def _conectar(d,a,b,color=TEAL):
    x,y=a;u,v=b;linea(d,[a,b],color,4)
    if y==v and x<u:
        linea(d,[(u-10,v-7),(u,v),(u-10,v+7)],color,4)


def _diagrama(d,cerrado):
    caja(d,(72,425,998,672),PANEL)
    txt(d,(97,444),"LAZO CERRADO · SOLO P" if cerrado else "LAZO ABIERTO · ESCALÓN EN EL MANDO",28,TEAL,True)
    if cerrado:
        txt(d,(96,523),"Consigna",25,WHITE,True)
        _conectar(d,(210,545),(276,545))
        d.ellipse((276,525,315,565),outline=TEAL,width=4)
        txt(d,(295,545),"Σ",23,WHITE,True,anchor="mm")
        _conectar(d,(315,545),(365,545))
        caja(d,(365,508,514,583),"#144055")
        txt(d,(439,545),"Sólo P",28,WHITE,True,anchor="mm")
        _conectar(d,(514,545),(601,545))
    else:
        caja(d,(115,508,514,583),"#144055")
        txt(d,(314,545),"Escalón unitario",30,WHITE,True,anchor="mm")
        _conectar(d,(514,545),(601,545))
    caja(d,(602,508,821,583),"#144055")
    txt(d,(712,545),"Planta 2" if cerrado else "Planta 1",27,WHITE,True,anchor="mm")
    _conectar(d,(821,545),(937,545))
    txt(d,(929,502),"Salida y",24,WHITE,True,anchor="ra")
    if cerrado:
        linea(d,[(883,545),(883,607),(296,607),(296,566)],AZUL,4)
        linea(d,[(288,577),(296,566),(304,577)],AZUL,4)
        txt(d,(253,517),"+",21,WHITE,True)
        txt(d,(312,572),"−",23,WHITE,True)
        txt(d,(573,637),"medición · Ki = Kd = 0 en búsqueda",23,AZUL,True,anchor="mm")
    else:
        txt(d,(113,617),"El controlador no corrige durante la medición.",28,MUTED)


def _plot(d,title,ymin,ymax,xmax,xticks,yticks,lines, cursor=None):
    caja(d,(72,702,998,1208),PANEL)
    txt(d,(94,723),title,27,WHITE,True)
    x0,x1,y0,y1=162,958,1110,798
    def xy(x,y):return x0+(x1-x0)*x/xmax, y0-(y0-y1)*(y-ymin)/(ymax-ymin)
    for x,s in xticks:
        X,_=xy(x,ymin)
        linea(d,[(X,y1),(X,y0)],DIM,1)
        txt(d,(X,y0+25),s,22,MUTED,anchor="mm")
    for y,s in yticks:
        _,Y=xy(0,y)
        linea(d,[(x0,Y),(x1,Y)],DIM,1)
        txt(d,(152,Y),s,23,MUTED,anchor="rm")
    for points,color,width in lines:
        clipped=[xy(x,y) for x,y in points if 0<=x<=xmax and ymin<=y<=ymax]
        if len(clipped)>1:linea(d,clipped,color,width)
    if cursor:
        x,y,col=cursor;X,Y=xy(x,y)
        d.ellipse((X-6,Y-6,X+6,Y+6),fill=col,outline=WHITE,width=1)
    txt(d,(953,1170),"Tiempo [s]",23,MUTED,anchor="ra")
    return xy


def _f(v,n=2): return f"{v:.{n}f}".replace(".",",")

def _abierto(d,p,tangente):
    end=10 if tangente else max(.1,10*p)
    seq=[(end*j/220,m.escalon(end*j/220)) for j in range(221)]
    items=[(seq,AZUL,5), ([(0,1),(10,1)],AMBER,2)]
    if tangente: items.append(([(m.L,0),(m.L+m.T,1)],TEAL,3))
    xy=_plot(d,"Respuesta normalizada y(t)",0,1.13,10,
             [(0,"0"),(m.L,"L" if tangente else "0,8"),(m.L+m.T,"L+T" if tangente else "4,5"),(6,"6"),(8,"8"),(10,"10")],
             [(0,"0"),(.5,"0,5"),(1,"1")],items,(end,m.escalon(end),AZUL))
    if tangente:
        for a,b,s,col in ((0,m.L,"L",AMBER),(m.L,m.L+m.T,"T",TEAL)):
            x,y=xy(a,0);xx,_=xy(b,0)
            linea(d,[(x,y-19),(xx,y-19)],col,5)
            for X in (x,xx):linea(d,[(X,y-26),(X,y-12)],col,3)
            txt(d,((x+xx)/2,y-42),s,26,col,True,anchor="mm")
        X,Y=xy(m.INFLEXION,m.escalon(m.INFLEXION));d.ellipse((X-8,Y-8,X+8,Y+8),fill=TEAL,outline=WHITE)
        txt(d,(X+12,Y+18),"Inflexión",21,TEAL,True)
        _nota(d,f"L = {_f(m.L)} s · T = {_f(m.T)} s","Cortes de la tangente: y = 0 e y = 1.")
    else:
        _nota(d,"G₁(s) = 1/(s + 1)³","Ganancia unitaria. Escalón en lazo abierto.")

P6=m.muestreo(6,12)
P10=m.muestreo(10,12)

def _critico(d,p,escena):
    if escena==5:
        _plot(d,"Salida ante escalón · control P",0,1.8,12,
              [(0,"0"),(3,"3"),(6,"6"),(9,"9"),(12,"12")],[(0,"0"),(1,"1")],
              [([(float(x),float(y)) for x,y in zip(*P6) if x<=max(.1,12*p)],AZUL,5)])
        _nota(d,"Ki = 0 · Kd = 0  (Ti = ∞ · Td = 0)","Ejemplo 2: G₂(s) = 6/[(s+1)(s+2)(s+3)].")
        return
    if escena==6:
        end=max(.1,12*(p-.2)/.8)
        rows=[([(float(x),float(y)) for x,y in zip(*P6)],AZUL,4)]
        if p>=.2:
            rows.append(([(float(x),float(y)) for x,y in zip(*P10) if x<=end],AMBER,5))
        _plot(d,"Respuesta con acción proporcional",0,1.85,12,
              [(0,"0"),(3,"3"),(6,"6"),(9,"9"),(12,"12")],[(0,"0"),(1,"1")],rows)
        txt(d,(100,765),"Kp = 6: amortiguada",25,AZUL,True)
        if p>=.2: txt(d,(518,765),"Kp = 10: sostenida",25,AMBER,True)
        _nota(d,"Kᵤ = 10 · en la frontera" if p>=.8 else "Ensayos con Kp creciente","Sólo se aumenta Kp; Ki y Kd permanecen en cero.")
        return
    xmax=12.
    seq=[(float(x),float(y)) for x,y in zip(m.TS,m.YS) if x<=xmax]
    # Cinco puntos detectados en muestras de la respuesta simulada.
    xy=_plot(d,"Oscilación sostenida · 5 picos",0,2.05,xmax,
         [(0,"0"),(3,"3"),(6,"6"),(9,"9"),(12,"12")],[(0,"0"),(1,"1"),(2,"2")],[(seq,AMBER,4)])
    for j,i in enumerate(m.PICOS):
        X,Y=xy(m.TS[i],m.YS[i]);d.ellipse((X-6,Y-6,X+6,Y+6),fill=TEAL,outline=WHITE)
        txt(d,(X,Y-15),f"t{j+1}",24,TEAL,True,anchor="ms")
    a,_=xy(m.TS[m.PICOS[0]],0);b,_=xy(m.TS[m.PICOS[-1]],0)
    linea(d,[(a,1060),(a,1050),(b,1050),(b,1060)],TEAL,4)
    txt(d,((a+b)/2,1042),"4 ciclos",25,TEAL,True,anchor="mb")
    _nota(d,f"Tᵤ = (t5 − t1)/4 = {_f(m.TU_MEDIDO,3)} s","Muestras del modelo cada 5 ms; no son datos físicos.")


def _nota(d,a,b):
    caja(d,(72,1225,998,1375),PANEL)
    txt(d,(100,1248),a,33,TEAL,True)
    txt(d,(100,1306),b,24,MUTED)


def _receta(d,metodo):
    # Las reglas se presentan en fotogramas exclusivos, nunca en una tabla fusionada.
    if metodo==1:
        nombre="CURVA DE REACCIÓN"
        entrada=f"L = {_f(m.L)} s   T = {_f(m.T)} s   K = 1"
        formulas=("Kp = 1,2 T/L","Ti = 2 L","Td = 0,5 L")
        r=m.CURVA
    else:
        nombre="GANANCIA ÚLTIMA"
        entrada=f"Kᵤ = {_f(m.KU)}    Tᵤ = {_f(m.TU_MEDIDO,3)} s"
        formulas=("Kp = 0,6 Kᵤ","Ti = Tᵤ/2","Td = Tᵤ/8")
        r=m.ULTIMA
    caja(d,(72,426,998,625),PANEL)
    txt(d,(100,450),f"MÉTODO {metodo} · {nombre}",31,TEAL,True)
    txt(d,(100,515),"Parámetros obtenidos",29,MUTED)
    txt(d,(100,567),entrada,35,WHITE,True)
    for j,(formula,valor) in enumerate(zip(formulas,
        (_f(r.kp,3),f"{_f(r.ti,3)} s",f"{_f(r.td,3)} s"))):
        y=660+j*187
        caja(d,(72,y,998,y+160),PANEL)
        txt(d,(101,y+29),formula,46,WHITE,True)
        txt(d,(101,y+100),"= "+valor,35,AZUL,True)
    _nota(d,"Ajuste PID en forma ideal","Tres parámetros; no garantiza robustez.")


def _conversion(d,metodo):
    r=m.CURVA if metodo==1 else m.ULTIMA
    caja(d,(72,442,998,660),PANEL)
    txt(d,(100,470),"Separá tiempos de ganancias",34,TEAL,True)
    txt(d,(100,555),"C(s) = Kp + Ki/s + Kd·s",43,WHITE,True)
    for j,(formula,resultado) in enumerate((
        ("Ki = Kp/Ti",f"{_f(r.ki,3)} s⁻¹"),
        ("Kd = Kp · Td",f"{_f(r.kd,3)} s"))):
        y=700+240*j
        caja(d,(72,y,998,y+205),PANEL)
        txt(d,(100,y+32),formula,48,WHITE,True)
        txt(d,(100,y+121),"= "+resultado,38,AZUL,True)
    _nota(d,f"Kp = {_f(r.kp,3)} · ejemplo {metodo}","Variables normalizadas; Ti y Td se miden en segundos.")

def _implementacion(d):
    r=m.ULTIMA
    caja(d,(72,442,998,1120),PANEL)
    txt(d,(100,478),"Pseudocódigo: sintonización y PID",30,TEAL,True)
    for j,line in enumerate(("Kp = 0.6 * Ku;","Ti = Tu / 2;","Td = Tu / 8;","Ki = Kp / Ti;","Kd = Kp * Td;","","u = Kp*e + Ki*I + Kd*D;")):
        txt(d,(100,555+74*j),line,39,WHITE if line else MUTED,True)
    _nota(d,f"Kp = {_f(r.kp)}  Ki = {_f(r.ki,3)}  Kd = {_f(r.kd,3)}","I: integral del error · D: derivada del error.")

def _introduccion(d):
    for j,(titulo,sub,detalle,color) in enumerate((
        ("1 · CURVA DE REACCIÓN","Lazo abierto","Escalón → L, T → ajuste PID",AZUL),
        ("2 · GANANCIA ÚLTIMA","Lazo cerrado, sólo P","Oscilación → Kᵤ, Tᵤ → ajuste PID",AMBER))):
        y=462+j*365
        caja(d,(72,y,998,y+300),PANEL)
        txt(d,(100,y+43),titulo,41,color,True)
        txt(d,(100,y+133),sub,38,WHITE,True)
        txt(d,(100,y+221),detalle,31,MUTED)
    _nota(d,"Dos procedimientos independientes","Cada método tiene su propio ensayo y sus fórmulas.")


def _cierre(d):
    for j,(a,b) in enumerate((
        ("NO ES UNA OPTIMIZACIÓN","El ajuste puede dar mucho sobreimpulso."),
        ("SI NO HAY OSCILACIÓN SOSTENIDA","El segundo método no se puede aplicar."),
        ("CAMBIÁ EL CRITERIO SI HACE FALTA","En una planta real importan márgenes y límites."))):
        y=482+226*j
        caja(d,(72,y,998,y+185),PANEL)
        txt(d,(103,y+35),a,29,AMBER,True)
        txt(d,(103,y+108),b,28,WHITE)
    _nota(d,"Sin oscilaciones provocadas en planta","Un ejemplo simulado no garantiza seguridad ni estabilidad.")


def frame(t):
    t=max(0.,float(t));i=min(len(CUES)-1,int(t//6));p=min(.9999,t/6-i)
    im=base("EP. 030","30 / CONTROL",*HEAD[i],CUES[i][2]);d=ImageDraw.Draw(im)
    if i in (0,11):
        _introduccion(d)
    elif i in (1,2):
        _diagrama(d,False);_abierto(d,p,i==2)
    elif i in (3,8):
        _receta(d,1 if i==3 else 2)
    elif i in (4,9):
        _conversion(d,1 if i==4 else 2)
    elif i in (5,6,7):
        _diagrama(d,True);_critico(d,p,i)
    elif i==10:
        _implementacion(d)
    else:
        _cierre(d)
    progreso(d,t,DURATION);return im
