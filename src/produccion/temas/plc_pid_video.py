"""Renderer EP029: planta térmica simulada y PID discreto en un PLC."""
from pathlib import Path

from PIL import ImageDraw

from .pid_horno import AMBIENTE, CONSIGNA, DURACION, TS, simular
from .revision import (AMBER, DIM, FPS, H, MUTED, TEAL, W, WHITE,
                       base, caja, cues, linea, progreso, txt)

GUION = Path(__file__).resolve().parents[3] / "episodes/EP029/produccion/guion.srt"
CUES = cues(GUION)
DURATION = len(CUES) * 6
MINIMO_ESCENA = 5.
CON, SIN = simular(), simular(anti=False)
RED, BLUE, PANEL = "#FF8583", "#6ED4FF", "#0B202B"
HEAD = (
    ("¿Cómo mantiene la temperatura?", "Horno industrial · control con realimentación"),
    ("De la consigna al horno", "Medir → comparar → actuar → volver a medir"),
    ("P · Responde al error actual", "e[k] = consigna − temperatura"),
    ("I · Acumula el error", "I cand. = I anterior + Ki · e[k] · Ts"),
    ("D · Observa la pendiente", "D = −Kd · (T[k] − T[k−1]) / Ts"),
    ("Un cálculo por muestra", "Ts = 0,5 s en este modelo didáctico"),
    ("La potencia tiene límites", "0 % ≤ pedido de potencia ≤ 100 %"),
    ("Anti-windup", "Pausa I si empuja más hacia la saturación"),
    ("Mismas ganancias, otra curva", "Único cambio: integración condicional"),
    ("Ladder: un bloque PID", "Bloque conceptual; la interfaz depende del equipo"),
    ("Texto estructurado", "Las mismas operaciones de la simulación"),
    ("El modelo no es una protección", "Simulación; validar y proteger un equipo real"),
)
INTERVALOS = ((0, 110), (5, 75), (4, 23), (27, 75), (5, 30), (12, 18),
              (0, 23), (0, 34), (0, 150), (27, 70), (8, 75), (70, 150))


def _arrow(d, pts, color, width=5):
    linea(d, pts, color, width)
    (x0,y0),(x1,y1)=pts[-2:]
    dx,dy=x1-x0,y1-y0
    norm=(dx*dx+dy*dy)**.5
    ux,uy=dx/norm,dy/norm
    d.polygon([(x1,y1),(x1-15*ux+7*uy,y1-15*uy-7*ux),(x1-15*ux-7*uy,y1-15*uy+7*ux)],fill=color)


def _led(d,x,y,on):
    d.ellipse((x-7,y-7,x+7,y+7), fill=TEAL if on else "#50616C", outline="#E0F1F3", width=1)


def _plc(d,x,y,u,stage):
    # PLC industrial genérico, sin marcas ni conexiones de hardware real.
    d.rounded_rectangle((x-20,y+69,x+262,y+112),6,fill="#5D7480",outline="#A5B9BE",width=2)
    d.polygon([(x,y+15),(x+18,y),(x+228,y),(x+245,y+15)],fill="#BDC9CE",outline="#F1F5F6")
    d.polygon([(x+228,y+14),(x+245,y+15),(x+245,y+151),(x+228,y+166)],fill="#627780")
    d.rounded_rectangle((x,y+14,x+228,y+166),12,fill="#94A9B0",outline="#D9E6E9",width=2)
    for lb, xx in (("AI",x+31),("CPU",x+112),("OUT",x+195)):
        ww=29 if lb!="CPU" else 44
        d.rounded_rectangle((xx-ww,y+35,xx+ww,y+149),7,fill="#18333E",outline="#557683")
        txt(d,(xx,y+55),lb,22,WHITE,True,anchor="mm")
        if lb!="CPU":
            for k in (0,1):
                d.ellipse((xx-8,y+99+k*22,xx+8,y+115+k*22),fill="#46616D",outline="#ABBABF")
            _led(d,xx,y+82,u>0 if lb=="OUT" else True)
    for k,tag in enumerate(("PWR","RUN","ERR")):
        xx=x+84+k*28
        _led(d,xx,y+97,k!=2)
        txt(d,(xx,y+120),tag,10,WHITE,True,anchor="mm")
    txt(d,(x+112,y+137),"PLC",15,WHITE,True,anchor="mm")
    if stage is not None:
        txt(d,(x+113,y+186),stage,21,TEAL,True,anchor="mm")


def planta(d,row,p,stage=None):
    caja(d,(72,423,1000,827),PANEL)
    # Comando y lectura se dibujan por caminos distintos, sin sugerir cableado.
    txt(d,(104,450),"CONSIGNA",27,WHITE,True)
    txt(d,(104,489),f"{CONSIGNA:.0f} °C",38,AMBER,True)
    _arrow(d,[(234,518),(304,518),(304,541),(358,541)],AMBER)
    _plc(d,360,510,row.salida,stage)
    txt(d,(767,474),"HORNO INDUSTRIAL",28,WHITE,True,anchor="mm")
    txt(d,(695,510),f"u = {row.salida:.0f} %",25,TEAL,True,anchor="mm")
    _arrow(d,[(604,583),(650,583),(650,548),(741,548)],TEAL if row.salida else DIM)
    d.polygon([(742,546),(764,528),(929,528),(952,546)],fill="#91A4AD",outline="#D1DCE1")
    d.polygon([(930,545),(953,547),(953,693),(930,714)],fill="#506C79",outline="#88A9B4")
    d.rounded_rectangle((736,544,931,715),15,fill="#36515F",outline="#BCCBD0",width=3)
    d.rounded_rectangle((751,568,914,686),9,fill="#101E28",outline="#718F9A",width=3)
    heat=min(1,max(0,(row.temperatura-AMBIENTE)/(CONSIGNA-AMBIENTE)))
    d.rounded_rectangle((759,579,906,676),9,fill=(int(26+87*heat),int(34+19*heat),39))
    sx=771+int(8*(p%1))
    for j,y in enumerate((610,626,643)):
        xx=sx if j%2==0 else 782
        linea(d,[(xx,y),(890,y)],AMBER if row.salida>0 else MUTED,3)
    d.ellipse((856,595,870,609),fill=BLUE,outline=WHITE,width=2)
    _arrow(d,[(863,610),(863,740),(299,740),(299,648),(358,648)],BLUE)
    txt(d,(120,658),"Sensor",27,BLUE,True)
    txt(d,(120,695),f"{row.temperatura:4.1f} °C",35,WHITE,True)
    txt(d,(551,775),"Temperatura medida que vuelve al PLC",25,BLUE,anchor="mm")


def _grafico(d,t, *, contra=False, largo=False, sampling=False):
    y0, y1 = 865, 1349 if largo else 1285
    caja(d,(72,y0,1000,y1),PANEL)
    txt(d,(103,y0+26),"RESPUESTA SIMULADA" if contra else "SEÑALES DEL LAZO",30,TEAL,True)
    txt(d,(103,y0+70),"Consigna",23,AMBER,True)
    txt(d,(260,y0+70),"Temperatura",23,BLUE,True)
    txt(d,(518,y0+70),"Sin anti-windup" if contra else "Potencia u [%]",23,RED if contra else TEAL,True)
    xa,xb=170,952; ta,tb=y0+121,y0+258; pa,pb=tb+45,y1-47
    def X(s): return xa+(xb-xa)*s/DURACION
    def Y(T): return tb-(tb-ta)*(T-20)/90
    def P(u): return pb-(pb-pa)*u/100
    for v in (0,30,60,90,120,150):
        x=X(v);linea(d,[(x,ta),(x,pb)],DIM,2)
        txt(d,(x,pb+20),str(v),19,MUTED,anchor="mm")
    txt(d,(958,pb+20),"s",18,MUTED)
    for v in (20,50,80,110):
        y=Y(v);linea(d,[(xa,y),(xb,y)],DIM,2)
        txt(d,(157,y),str(v),18,MUTED,anchor="rm")
    for v in (0,100):
        y=P(v);linea(d,[(xa,y),(xb,y)],DIM,2)
        txt(d,(157,y),str(v),18,MUTED,anchor="rm")
    txt(d,(104,ta-17),"°C",20,BLUE,True)
    txt(d,(104,pa-17),"%",20,TEAL,True)
    linea(d,[(xa,Y(CONSIGNA)),(xb,Y(CONSIGNA))],AMBER,3)
    k=min(len(CON)-1,round(t/TS))
    data=CON[:k+1]
    if k:
        linea(d,[(X(v.t),Y(v.temperatura)) for v in data],BLUE,5)
        power=[(X(data[0].t),P(data[0].salida))]
        for prev,v in zip(data,data[1:]):
            power.extend(((X(v.t),P(prev.salida)),(X(v.t),P(v.salida))))
        linea(d,power,TEAL,4)
        if contra:
            linea(d,[(X(v.t),Y(v.temperatura)) for v in SIN[:k+1]],RED,5)
    x=X(data[-1].t); yy=Y(data[-1].temperatura)
    d.ellipse((x-6,yy-6,x+6,yy+6),fill=BLUE,outline=WHITE,width=2)
    if sampling:
        for v in data[max(0,len(data)-8):]:
            x=X(v.t);d.ellipse((x-4,pa-4,x+4,pa+4),fill=AMBER)
    if contra:
        txt(d,(950,y0+28),"Con anti-windup: azul",22,BLUE,True,anchor="ra")


def _pid_bloque(d,p):
    caja(d,(72,879,1000,1335),PANEL)
    txt(d,(103,907),"LD · LLAMADA CONCEPTUAL",30,TEAL,True)
    x1,x2,yy=344,710,1104
    linea(d,[(123,1000),(123,1229)],MUTED,5)
    linea(d,[(950,1000),(950,1229)],MUTED,5)
    _arrow(d,[(123,yy),(x1,yy)],TEAL)
    _arrow(d,[(x2,yy),(950,yy)],TEAL)
    d.rounded_rectangle((x1,994,x2,1183),15,fill="#174153",outline=TEAL,width=3)
    txt(d,(527,1035),"PID",56,WHITE,True,anchor="mm")
    txt(d,(377,1106),"SP  ·  PV",29,WHITE,True)
    txt(d,(675,1106),"U %",29,WHITE,True,anchor="ra")
    txt(d,(527,1152),"Instancia con memoria",23,MUTED,anchor="mm")
    txt(d,(103,1253),"La tarea periódica llama al bloque cada Ts.",32,WHITE)
    txt(d,(103,1292),"Nombres y configuración: según fabricante.",24,MUTED)


def _st(d,p):
    caja(d,(72,875,1000,1350),PANEL)
    txt(d,(101,898),"ST · EL MISMO PID, EN TEXTO",32,TEAL,True)
    lines=("E := SP - PV;",
           "D := -Kd * (PV - PVAnterior) / Ts;",
           "ICandidato := I + Ki * E * Ts;",
           "IF puede_integrar THEN I := ICandidato; END_IF;",
           "U := LIMIT(0.0, Kp * E + I + D, 100.0);")
    active=min(4,int(p*5))
    for j,l in enumerate(lines):
        y=957+j*57
        if j==active:
            d.rounded_rectangle((91,y-5,974,y+38),7,fill="#1C4C4C")
        txt(d,(104,y),l,29 if len(l)<41 else 25,WHITE,j==active)
    txt(d,(102,1263),"puede_integrar: sin saturación o deshace el límite.",25,AMBER)
    txt(d,(102,1305),"PVAnterior se actualiza al concluir la muestra.",23,MUTED)


def _terminos(d,row):
    for j,(label,val,color) in enumerate((("P · error",row.p,AMBER),
         ("I · acumulación",row.i,TEAL),("D · pendiente",row.d,BLUE))):
        x=72+j*314
        caja(d,(x,864,x+297,960),PANEL)
        txt(d,(x+15,882),label,23,color,True)
        txt(d,(x+283,913),f"{val:+.1f} %",28,WHITE,True,anchor="ra")


def frame(t):
    t=max(0.,float(t)); i=min(len(CUES)-1,int(t//6)); p=min(.99999,t/6-i)
    a,b=INTERVALOS[i]; clock=a+(b-a)*p
    row=CON[min(len(CON)-1,round(clock/TS))]
    im=base("EP. 029","29 / AUTOMATIZACIÓN",*HEAD[i],CUES[i][2])
    d=ImageDraw.Draw(im)
    phase=("Lee", "Calcula", "Actualiza")[min(2,int(p*3))] if i==5 else None
    planta(d,row,p,phase)
    if i in (2,3,4):
        _terminos(d,row)
        txt(d,(86,1032),("Más diferencia → más acción P.",
                         "La integral guarda la corrección.",
                         "Si sube rápido, D reduce la salida.")[i-2],39,WHITE,True)
        txt(d,(86,1107),("P, I y D aportan puntos de potencia.",
                         "Solo acumula cuando ayuda.",
                         "Se resta el cambio de la medición.")[i-2],33,MUTED)
    elif i==9:
        _pid_bloque(d,p)
    elif i==10:
        _st(d,p)
    else:
        _grafico(d,clock,contra=i==8,largo=True,sampling=i==5)
        if i in (6,7):
            txt(d,(109,1360),
                "I pausada: la propuesta empuja el límite." if i==7 and row.i_pausada
                else "La salida solo puede pedir 0–100 %.",24,AMBER,True)
    progreso(d,t,DURATION)
    return im
