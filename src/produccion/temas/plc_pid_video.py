"""Renderer EP029: planta térmica simulada y PID discreto en un PLC."""
from pathlib import Path

from PIL import ImageDraw

from .pid_horno import AMBIENTE, CONSIGNA, DURACION, TS, simular
from .revision import (AMBER, DIM, FPS, H, MUTED, TEAL, W, WHITE,
                       base, caja, cues, fuente, linea, progreso, txt)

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
    ("Mismas ganancias, otra curva", "Único cambio: integración condicional"),
    ("Configurá la instancia", "PID_Horno · bloque PID integrado"),
    ("Ladder · armá el permiso", "Contactos NO y NC, bobina HabilitarPID"),
    ("Ladder · ejecutá el bloque", "El contacto HabilitarPID gobierna EN"),
    ("ST · llamá al mismo bloque", "La misma instancia y los mismos parámetros"),
    ("ST · la condición y la salida", "Con permiso: U del PID. Sin permiso: 0 %."),
    ("Una instancia, dos lenguajes", "Elegí Ladder o ST para esta tarea, no ambos"),
    ("El modelo no es una protección", "Simulación; validar y proteger un equipo real"),
)
INTERVALOS = ((0,110),(5,75),(4,23),(27,75),(5,30),(12,18),(0,150),
              (4,20),(4,19),(8,55),(4,20),(8,55),(8,55),(70,150))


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


def _mini(d,row,lang,*,salida=None):
    caja(d,(72,420,1000,515),PANEL)
    txt(d,(99,443),f"SP  {CONSIGNA:.0f} °C",28,AMBER,True)
    txt(d,(341,443),f"PV  {row.temperatura:.1f} °C",28,BLUE,True)
    txt(d,(597,443),f"Potencia  {row.salida if salida is None else salida:.0f} %",28,TEAL,True)
    txt(d,(969,471),lang,23,WHITE,True,anchor="ra")


# Contrato ilustrativo; no es el catálogo de un fabricante.
PID_ENTRADAS = (
    ("SP", "Consigna"), ("PV", "Temperatura"),
    ("Kp", "3.0"), ("Ki", "0.25"), ("Kd", "1.0"), ("Ts", "0.5"),
    ("UMin", "0.0"), ("UMax", "100.0"), ("AntiWindup", "TRUE"),
)
PID_INSTANCIA = "PID_Horno"
PID_ST = ("HabilitarPID := SensorValido AND NOT Paro;",
          "IF HabilitarPID THEN", f"  {PID_INSTANCIA}(",
          *(f"    {pin} := {val}," for pin, val in PID_ENTRADAS),
          "    U => Potencia", "  );", "ELSE", "  Potencia := 0.0;", "END_IF;")


def permiso_pid(sensor_valido: bool, paro: bool) -> bool:
    """R1: contacto NO SensorValido y NC Paro en serie."""
    return sensor_valido and not paro


def _contacto(d,x,y,etiqueta,*,nc=False,conduce=True):
    color=TEAL if conduce else MUTED
    for a in (-22,22):
        linea(d,[(x+a,y-28),(x+a,y+28)],color,6)
    if nc:
        linea(d,[(x-28,y+30),(x+28,y-30)],color,5)
    txt(d,(x,y-47),etiqueta,28,WHITE,True,anchor="mm")


def _logica_ld(d,p,row):
    caja(d,(72,540,1000,1372),PANEL)
    sensor,paro=True,p>=.63
    permiso=permiso_pid(sensor,paro)
    paso=TEAL if permiso else MUTED
    corte=MUTED if permiso else TEAL
    txt(d,(104,565),"LD · REDES BOOLEANAS DEL PROGRAMA",30,TEAL,True)
    txt(d,(104,619),f"SensorValido = 1   ·   Paro = {int(paro)}",29,WHITE,True)
    # R1: red de permiso con una bobina normal no retenida.
    for x in (108,969):
        linea(d,[(x,700),(x,1196)],MUTED,6)
    txt(d,(140,707),"01   PERMISO DEL PID",24,TEAL,True)
    for a,b,c in ((108,231,TEAL),(275,442,TEAL),(486,772,paso),(849,969,paso)):
        linea(d,[(a,836),(b,836)],c,6)
    _contacto(d,253,836,"SensorValido")
    _contacto(d,464,836,"Paro",nc=True,conduce=not paro)
    d.arc((770,805,851,867),116,244,fill=paso,width=6)
    d.arc((770,805,851,867),296,64,fill=paso,width=6)
    txt(d,(810,787),"HabilitarPID",28,WHITE,True,anchor="mm")
    txt(d,(253,890),"NO · lee el bit",22,MUTED,anchor="mm")
    txt(d,(464,890),"NC · niega el bit",22,MUTED,anchor="mm")
    txt(d,(810,890),"Bobina BOOL",22,MUTED,anchor="mm")
    txt(d,(140,946),"02   LLAMADA AL BLOQUE · VER SIGUIENTE ESCENA",22,WHITE,True)
    # R3: sólo cuando R2 no se ejecuta da una orden cero.
    txt(d,(140,1003),"03   SIN PERMISO, ORDEN CERO",24,TEAL,True)
    for a,b,c in ((108,303,TEAL),(347,571,corte),(880,969,corte)):
        linea(d,[(a,1125),(b,1125)],c,6)
    _contacto(d,325,1125,"HabilitarPID",nc=True,conduce=not permiso)
    caja(d,(571,1062,880,1183),"#123242")
    txt(d,(596,1079),"MOVE",29,WHITE,True)
    txt(d,(596,1125),"0.0 → Potencia",26,TEAL if not permiso else WHITE,True)
    txt(d,(104,1238),f"HabilitarPID = {int(permiso)}   ·   Potencia = {row.salida if permiso else 0:.0f} %",31,WHITE,True)
    txt(d,(104,1303),"Paro lógico ilustrativo: no es una función de seguridad.",26,MUTED)




def _config(d,p):
    caja(d,(72,540,1000,1372),PANEL)
    txt(d,(105,570),"PID_Horno  ·  INSTANCIA CON MEMORIA",30,TEAL,True)
    rows=(("TAREA PERIÓDICA","0,5 s · una ejecución por muestra"),
          ("GANANCIAS P / I / D","3,0 / 0,25 / 1,0 · solo para este modelo"),
          ("SALIDA REAL","0–100 % · no es un bit ni una bobina"),
          ("ANTI-WINDUP ACTIVO","Integración condicional en esta simulación"))
    active=min(3,int(p*4))
    for j,(a,b) in enumerate(rows):
        y=680+134*j
        caja(d,(99,y,973,y+112),"#17445B" if active==j else "#123242")
        txt(d,(122,y+15),a,23,TEAL,True)
        txt(d,(122,y+54),b,26,WHITE)
    txt(d,(105,1260),"Interfaz genérica: cada fabricante define su bloque.",26,MUTED)
    txt(d,(105,1304),"I y PV anterior quedan dentro de la misma instancia.",26,MUTED)


def _rung(d,p):
    caja(d,(72,540,1000,1372),PANEL)
    txt(d,(104,565),"LD · RED 02 · TAREA PERIÓDICA 0,5 s",30,TEAL,True)
    txt(d,(104,614),"PID_Horno : FB_PID (interfaz didáctica)",28,WHITE,True)
    caja(d,(404,675,733,1235),"#123242")
    # Rieles y ejecución separados de los cables de datos.
    linea(d,[(105,681),(105,1238)],MUTED,5)
    linea(d,[(969,681),(969,1238)],MUTED,5)
    linea(d,[(105,713),(207,713)],TEAL,5)
    _contacto(d,229,713,"HabilitarPID")
    linea(d,[(251,713),(404,713)],TEAL,5)
    linea(d,[(733,713),(969,713)],TEAL,5)
    txt(d,(419,699),"EN",22,TEAL,True)
    txt(d,(717,699),"ENO",22,TEAL,True,anchor="ra")
    for j,(pin,val) in enumerate(PID_ENTRADAS):
        y=771+48*j
        c=AMBER if (j<2 if p<.55 else j>=2) else BLUE
        txt(d,(348,y-13),val,23,c,True,anchor="ra")
        _arrow(d,[(356,y),(402,y)],c,3)
        txt(d,(416,y-13),pin,23,WHITE,True)
    txt(d,(713,757),"U",24,WHITE,True,anchor="ra")
    _arrow(d,[(733,771),(775,771)],TEAL,3)
    txt(d,(788,758),"Potencia",23,TEAL,True)
    txt(d,(788,792),"REAL · %",20,WHITE)
    txt(d,(104,1260),"El contacto NO conduce cuando HabilitarPID = 1.",26,MUTED)
    txt(d,(104,1304),"U es REAL. La red 03 escribe cero si no hay permiso.",24,MUTED)


def _st_ascii(d, pos, cadena, tam, color, bold=False):
    """Dibuja = y > por separado: evita la ligadura tipográfica de Inter."""
    if "=>" not in cadena:
        txt(d,pos,cadena,tam,color,bold)
        return
    x,y=pos
    izq,der=cadena.split("=>",1)
    f=fuente(tam,bold)
    for tramo in (izq,"=",">",der):
        txt(d,(x,y),tramo,tam,color,bold)
        x+=f.getlength(tramo)


def _st(d,p,page):
    caja(d,(72,540,1000,1372),PANEL)
    txt(d,(104,565),"ST · LLAMADA EN TAREA PERIÓDICA 0,5 s",30,TEAL,True)
    txt(d,(104,614),"PID_Horno : FB_PID (interfaz didáctica)",28,WHITE,True)
    for j,line in enumerate(PID_ST):
        y=675+j*33
        active=(2<=j<=13) if page==0 else j in (0,1,12,14,15,16)
        if active:
            d.rounded_rectangle((94,y-2,958,y+30),6,fill="#17445B")
        _st_ascii(d,(115,y),line,27,WHITE,active)
    _st_ascii(d,(104,1257),"  :=  asigna entradas   ·   =>  asocia la salida",26,MUTED)
    txt(d,(104,1302),"Elegí esta llamada o la red Ladder, no las dos.",24,MUTED)


def _comparar(d):
    caja(d,(72,540,1000,1372),PANEL)
    for j,(a,b,c) in enumerate((
        ("LD","Contactos y bobina para el permiso","Contacto NO llama; NC pone Potencia a cero"),
        ("ST","IF con el mismo permiso booleano","Llama PID_Horno o asigna Potencia := 0.0"),
        ("MISMA INSTANCIA","Integral y medición previa persistentes","Fórmulas ejecutadas dentro del bloque"),
    )):
        y=624+216*j
        caja(d,(105,y,969,y+167),"#123242")
        txt(d,(130,y+16),a,26,TEAL,True)
        txt(d,(130,y+59),b,30,WHITE,True)
        _st_ascii(d,(130,y+112),c,26,MUTED)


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
    k=min(len(CON)-1,round(clock/TS)); row=CON[k]
    im=base("EP. 029","29 / AUTOMATIZACIÓN",*HEAD[i],CUES[i][2])
    d=ImageDraw.Draw(im)
    if 7<=i<=12:
        _mini(d,row,("CONFIGURACIÓN","LADDER (LD)","LADDER (LD)",
                     "TEXTO ESTRUCTURADO (ST)","TEXTO ESTRUCTURADO (ST)","LD ↔ ST")[i-7],
              salida=0. if (i==8 and p>=.63) or i==11 else None)
        if i==7:
            _config(d,p)
        elif i==8:
            _logica_ld(d,p,row)
        elif i==9:
            _rung(d,p)
        elif i in (10,11):
            _st(d,p,i-10)
        else:
            _comparar(d)
    else:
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
        else:
            _grafico(d,clock,contra=i==6,largo=True,sampling=i==5)
    progreso(d,t,DURATION)
    return im
