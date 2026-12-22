"""Render educativo EP030; gráficos calculados, sin pruebas en planta real."""
from pathlib import Path
from PIL import ImageDraw
from . import ziegler_nichols as m
from .revision import AMBER,MUTED,DIM,TEAL,WHITE,base,caja,cues,linea,progreso,txt

GUION=Path(__file__).resolve().parents[3]/"episodes/EP030/produccion/guion.srt"
CUES=cues(GUION); DURATION=CUES[-1][1]; MINIMO_ESCENA=5.
AZUL="#67B9FF"; ROJO="#FFA095"; PANEL="#0B202B"
CUR=m.respuesta(m.CURVA); ULT=m.respuesta(m.ULTIMA)
VC,TC=m.mediciones(CUR); VU,TU=m.mediciones(ULT)
HEAD=(
 ("Ziegler–Nichols: dos caminos","Sintonizar PID · misma planta térmica simulada"),
 ("Método 1 · respuesta al escalón","Lazo abierto: realimentación desconectada"),
 ("Primero, la ganancia de planta","Δy final / Δu · unidades importan"),
 ("Medí el retardo y el tiempo","Tangente inicial derecha del modelo"),
 ("Primer ajuste: curva de reacción","Regla clásica en forma ideal no interactiva"),
 ("Método 2 · ganancia última","Lazo cerrado con P; integral y derivada apagadas"),
 ("La frontera de estabilidad","Modo sostenido: ni decrece ni crece"),
 ("Medí entre picos consecutivos","Período Pᵤ y ganancia proporcional Kᵤ"),
 ("Parámetros y ganancias","Ti y Td son tiempos; Ki y Kd son ganancias"),
 ("Compará los dos ajustes","Mismo paso de consigna: +1 °C"),
 ("Dos respuestas agresivas","Sobreimpulso y asentamiento no son la misma medida"),
 ("Punto de partida, no receta","La simulación no reemplaza protecciones"),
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
        txt(d,(314,545),"+5 puntos de mando",30,WHITE,True,anchor="mm")
        _conectar(d,(514,545),(601,545))
    caja(d,(602,508,821,583),"#144055")
    txt(d,(712,545),"Planta térmica",27,WHITE,True,anchor="mm")
    _conectar(d,(821,545),(937,545))
    txt(d,(929,502),"ΔT",24,WHITE,True,anchor="ra")
    if cerrado:
        linea(d,[(883,545),(883,607),(296,607),(296,566)],AZUL,4)
        linea(d,[(288,577),(296,566),(304,577)],AZUL,4)
        txt(d,(253,517),"+",21,WHITE,True)
        txt(d,(312,572),"−",23,WHITE,True)
        txt(d,(573,637),"medición",23,AZUL,True,anchor="mm")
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


def _abierto(d,p,escena):
    end=22 if escena>=2 else max(.1,22*p)
    seq=[(22*j/180,m.escalon(22*j/180)) for j in range(181) if 22*j/180<end]
    seq.append((end,m.escalon(end)))
    items=[(seq,AZUL,5), ([(0,10),(22,10)],AMBER,2)]
    if escena==3:
        items.append(([(m.L,0),(m.L+m.T,10)],TEAL,3))
    xy=_plot(d,"Temperatura incremental ΔT [°C]",0,11,22,
             [(0,"0"),(1,"L" if escena==3 else "1"),(6,"L+T" if escena==3 else "6"),(12,"12"),(18,"18"),(22,"22")],
             [(0,"0"),(5,"5"),(10,"10")],items,(end,m.escalon(end),AZUL))
    if escena==3:
        for a,b,s,col in ((0,m.L,"L",AMBER),(m.L,m.L+m.T,"T",TEAL)):
            x,y=xy(a,0);xx,_=xy(b,0)
            linea(d,[(x,y-19),(xx,y-19)],col,5)
            for X in (x,xx):linea(d,[(X,y-26),(X,y-12)],col,3)
            txt(d,((x+xx)/2,y-42),s,26,col,True,anchor="mm")
        X,Y=xy(m.L+m.T,10);d.ellipse((X-7,Y-7,X+7,Y+7),fill=TEAL,outline=WHITE)
        _nota(d,"L = 1 s · T = 5 s","Pendiente inicial: ΔT final / T.")
    elif escena==2:
        _nota(d,"K = 10 °C / 5 puntos = 2 °C/pto","K es de la planta; no es la ganancia del controlador.")
    else:
        _nota(d,"Escalón: +5 puntos de mando","Salida inicial 0 °C incremental; final 10 °C.")


def _critico(d,p,marca):
    xmax=2.53*m.PU
    end=xmax if marca else xmax*max(.05,p)
    seq=[(end*j/220,m.oscilacion(end*j/220)) for j in range(221)]
    xy=_plot(d,"Modo crítico analítico · amplitud normalizada",-1.15,1.2,xmax,
             [(0,"0"),(m.PU,f"{m.PU:.2f}"),(2*m.PU,f"{2*m.PU:.2f}")], [(-1,"−1"),(0,"0"),(1,"1")],
             [(seq,AZUL,5)],(end,m.oscilacion(end),AZUL))
    if marca:
        a,y=xy(m.PU,1);b,_=xy(2*m.PU,1)
        linea(d,[(a,y),(a,y-22),(b,y-22),(b,y)],TEAL,4)
        txt(d,((a+b)/2,y-27),"Pᵤ · pico a pico",24,TEAL,True,anchor="mb")
        _nota(d,f"Kᵤ = {m.KU:.2f} pto/°C   ·   Pᵤ = {m.PU:.2f} s","Ajuste 2: Kp = 0,6 Kᵤ · Ti = Pᵤ/2 · Td = Pᵤ/8")
    else:
        _nota(d,"En la frontera: Kp = Kᵤ","Cálculo del modelo: fase −180°, sin recorte de salida.")


def _nota(d,a,b):
    caja(d,(72,1225,998,1375),PANEL)
    txt(d,(100,1248),a,33,TEAL,True)
    txt(d,(100,1306),b,24,MUTED)


def _recetas(d,completa):
    rows=[("Curva de reacción", "Kp = 1,2 T/(K L)    Ti = 2 L    Td = L/2",m.CURVA)]
    if completa: rows.append(("Ganancia última","Kp = 0,6 Kᵤ    Ti = Pᵤ/2    Td = Pᵤ/8",m.ULTIMA))
    for n,(title,formula,r) in enumerate(rows):
        y=446+n*258
        caja(d,(72,y,998,y+227),PANEL)
        txt(d,(100,y+28),title,34,TEAL,True)
        txt(d,(100,y+91),formula,31,WHITE,True)
        txt(d,(100,y+160),f"Kp = {r.kp:.2f} pto/°C    Ti = {r.ti:.2f} s    Td = {r.td:.2f} s",27,AZUL,True)
    caja(d,(72,992,998,1375),PANEL)
    if completa:
        txt(d,(100,1024),"Forma paralela equivalente",34,WHITE,True)
        txt(d,(100,1104),"Ki = Kp/Ti    Kd = Kp · Td",40,TEAL,True)
        txt(d,(100,1182),"Ki: pto/(°C·s)   ·   Kd: pto·s/°C",31,WHITE)
        txt(d,(100,1282),"No copiar a ciegas a una implementación serie.",25,MUTED)
    else:
        txt(d,(100,1027),"Planta del ejemplo",34,WHITE,True)
        txt(d,(100,1110),"K = 2 °C/pto    L = 1 s    T = 5 s",39,TEAL,True)
        txt(d,(100,1220),"Ajuste inicial, no prueba de robustez.",28,MUTED)


def _comparacion(d,p,mostrar_metricas):
    xmax=17.; fin=xmax if mostrar_metricas else max(2.,xmax*p)
    _plot(d,"Cambio de temperatura ΔT [°C]",0,1.82,xmax,
          [(0,"0"),(2,"2"),(5,"5"),(10,"10"),(15,"15"),(17,"17")],
          [(0,"0"),(.5,"0,5"),(1,"1,0"),(1.5,"1,5")],
          [([(0,1),(xmax,1)],MUTED,2)]+[
              ([(j*.005,y) for j,y in enumerate(val) if j%12==0 and j*.005<fin],col,5)
              for val,col in ((CUR,AZUL),(ULT,AMBER))])
    txt(d,(100,775),"Curva de reacción",24,AZUL,True)
    txt(d,(387,775),"Ganancia última",24,AMBER,True)
    txt(d,(672,775),"Consigna",24,MUTED,True)
    if mostrar_metricas:
        _nota(d,f"Picos: +{100*(VC-1):.0f} % y +{100*(VU-1):.0f} %",
              f"Asentamiento en ±2 %: {TC:.2f} s y {TU:.2f} s, respectivamente.")
    else:
        _nota(d,"Misma planta, distinta sintonía",
              "Derivada filtrada sobre medición · sin saturación.")


def _cierre(d):
    for j,(a,b) in enumerate((
        ("NO ES UNA OPTIMIZACIÓN","El ajuste puede dar mucho sobreimpulso."),
        ("NO ES UNA PRUEBA EN EQUIPO","Este ejemplo no usa mediciones físicas."),
        ("CAMBIÁ EL CRITERIO SI HACE FALTA","En una planta real importan márgenes y límites."))):
        y=482+226*j
        caja(d,(72,y,998,y+185),PANEL)
        txt(d,(103,y+35),a,29,AMBER,True)
        txt(d,(103,y+108),b,28,WHITE)
    _nota(d,"Sin oscilaciones provocadas en planta","Un ejemplo simulado no garantiza seguridad ni estabilidad.")


def frame(t):
    t=max(0.,float(t));i=min(len(CUES)-1,int(t//6));p=min(.9999,t/6-i)
    im=base("EP. 030","30 / CONTROL",*HEAD[i],CUES[i][2]);d=ImageDraw.Draw(im)
    if i<=3:
        _diagrama(d,False);_abierto(d,p,i)
    elif i in (4,8):
        _recetas(d,i==8)
    elif i in (5,6,7):
        _diagrama(d,True);_critico(d,p,i==7)
    elif i in (9,10):
        _diagrama(d,True)
        d.rectangle((85,431,980,486),fill=PANEL)
        txt(d,(97,444),"LAZO CERRADO · PID CON DERIVADA FILTRADA",28,TEAL,True)
        caja(d,(365,508,514,583),"#144055")
        txt(d,(439,545),"PID",28,WHITE,True,anchor="mm")
        _comparacion(d,p,i==10)
    else:
        _cierre(d)
    progreso(d,t,DURATION);return im
