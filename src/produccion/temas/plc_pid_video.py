"""Renderer EP029: planta térmica simulada y PID discreto en un PLC."""
from pathlib import Path

from PIL import ImageDraw

from .pid_horno import AMBIENTE, CONSIGNA, DURACION, TS, simular
from . import pid_horno_ld as ld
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
    ("Mismas ganancias, otra curva", "Único cambio: integración condicional"),
    ("Ladder · cálculo de P y D", "Redes ejecutadas de arriba hacia abajo"),
    ("Ladder · integral candidata", "Cinco operaciones, todavía sin guardar I"),
    ("Ladder · el anti-windup", "Contactos NO y NC; bobina PuedeIntegrar"),
    ("Ladder · salida y memoria", "La potencia se limita después de sumar"),
    ("ST · inicio, P y D", "Las mismas operaciones como asignaciones"),
    ("ST · condición de integración", "NOT es NC; AND es serie; OR es paralelo"),
    ("ST · salida y memoria", "LIMIT y asignación para cerrar la muestra"),
    ("El modelo no es una protección", "Simulación; validar y proteger un equipo real"),
)
INTERVALOS = ((0,110),(5,75),(4,23),(27,75),(5,30),(12,18),(0,150),
              (4,20),(4,19),(0,23),(8,55),(4,20),(0,23),(8,55),(70,150))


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


def _mini(d,row,lang):
    caja(d,(72,420,1000,515),PANEL)
    txt(d,(99,443),f"SP  {CONSIGNA:.0f} °C",28,AMBER,True)
    txt(d,(341,443),f"PV  {row.temperatura:.1f} °C",28,BLUE,True)
    txt(d,(597,443),f"U  {row.salida:.0f} %",28,TEAL,True)
    txt(d,(969,471),lang,23,WHITE,True,anchor="ra")


def _bloque_ld(d,x,y,w,title,sub,active=False):
    border = TEAL if active else "#496778"
    d.rounded_rectangle((x,y,x+w,y+76),10,fill="#123E4C" if active else "#19313E",
                        outline=border,width=3 if active else 2)
    txt(d,(x+15,y+9),title,27,TEAL if active else WHITE,True)
    txt(d,(x+15,y+43),sub,21,WHITE)


def _contacto(d,x,y,label,nc,on,width=105):
    color=TEAL if on else MUTED
    linea(d,[(x-width//2,y),(x-22,y)],color,4)
    linea(d,[(x+22,y),(x+width//2,y)],color,4)
    for dx in (-22,22):
        linea(d,[(x+dx,y-20),(x+dx,y+20)],color,5)
    if nc:
        linea(d,[(x-27,y+26),(x+27,y-26)],color,4)
    txt(d,(x,y-38),label,20,WHITE,True,anchor="mm")


def _bobina(d,x,y,label,on):
    color=TEAL if on else MUTED
    d.arc((x-38,y-24,x+38,y+24),124,236,fill=color,width=5)
    d.arc((x-38,y-24,x+38,y+24),304,56,fill=color,width=5)
    txt(d,(x,y-42),label,22,WHITE,True,anchor="mm")


def _redes(d, rows, page, p, pre=None, note=None):
    caja(d,(72,540,1000,1350),PANEL)
    txt(d,(102,564),f"LD · REDES {page}",29,TEAL,True)
    items=[*rows]
    if pre is not None:items.insert(0,pre)
    top=700; gap=102 if len(items)<=5 else 87
    rail1,rail2=107,971
    linea(d,[(rail1,615),(rail1,top+(len(items)-1)*gap+88)],MUTED,4)
    linea(d,[(rail2,615),(rail2,top+(len(items)-1)*gap+88)],MUTED,4)
    if pre is not None:
        linea(d,[(rail1,650),(169,650)],TEAL,4)
        d.rounded_rectangle((169,620,405,680),8,fill="#123E4C",outline=TEAL,width=2)
        txt(d,(187,633),"GT     Ts > 0",24,WHITE,True)
        linea(d,[(405,650),(759,650)],TEAL,4)
        _bobina(d,797,650,"MuestraOK",True)
        linea(d,[(835,650),(rail2,650)],TEAL,4)
    else:
        txt(d,(142,630),"MuestraOK habilita las operaciones de la tarea.",26,MUTED)
    k=min(len(items)-1,int(p*len(items)))
    for j,r in enumerate(items):
        y=top+j*gap;on=j==k; color=TEAL if on else DIM
        if r==pre:
            x=384
            linea(d,[(rail1,y+38),(140,y+38)],color,3)
            _contacto(d,185,y+38,"MuestraOK",False,True,90)
            _contacto(d,305,y+38,"Inicializado",True,False,150)
            linea(d,[(380,y+38),(x,y+38)],color,3)
            _bloque_ld(d,x,y,547,"MOVE · MOVE · SET","PV → PVAnterior · 0 → I · Inicializado",on)
            linea(d,[(931,y+38),(rail2,y+38)],color,3)
            continue
        op,*args,dst=r
        linea(d,[(rail1,y+38),(130,y+38)],color,3)
        _contacto(d,188,y+38,"MuestraOK",False,True,116)
        linea(d,[(246,y+38),(259,y+38)],color,3)
        _bloque_ld(d,259,y,499,op,"IN: "+"   ·   ".join(args),on)
        linea(d,[(758,y+38),(rail2,y+38)],color,3)
        _arrow(d,[(758,y+63),(797,y+63)],BLUE if on else DIM,3)
        txt(d,(807,y+51),dst,22,WHITE,True)
    if note:
        for z,line in enumerate(note.split("\\n")):
            txt(d,(103,1245+z*38),line,25,AMBER,True)


def _banderas_ld(d,v):
    caja(d,(72,540,1000,1350),PANEL)
    txt(d,(102,566),"LD · COMPARADORES → BOBINAS BOOL",28,TEAL,True)
    txt(d,(102,612),"El resultado de cada comparación escribe su bandera.",24,WHITE)
    linea(d,[(109,665),(109,1187)],MUTED,4)
    linea(d,[(969,665),(969,1187)],MUTED,4)
    signos={"GT":">","LT":"<"}
    for j,(op,a,b,flag) in enumerate(ld.BANDERAS[1:]):
        y=688+j*121
        color=TEAL if v[flag] else DIM
        linea(d,[(109,y+38),(189,y+38)],color,4)
        _bloque_ld(d,189,y,435,op,f"{a} {signos[op]} {b}",v[flag])
        linea(d,[(624,y+38),(775,y+38)],color,4)
        _bobina(d,813,y+38,flag,v[flag])
        linea(d,[(851,y+38),(969,y+38)],color,4)
    txt(d,(102,1247),"Las redes siguientes leen estos bits con contactos.",25,AMBER,True)


def _ramas_integral(d,v,p):
    caja(d,(72,540,1000,1350),PANEL)
    txt(d,(101,565),"LD · RED DE PERMISO DE INTEGRACIÓN",28,TEAL,True)
    txt(d,(101,611),"NO: lee el bit    ·    NC: niega el bit    ·    ( ): bobina BOOL",24,WHITE)
    names=("Dentro del rango","Salir del límite alto","Salir del límite bajo")
    enabled=v["PuedeIntegrar"]
    rail1,rail2=108,970
    linea(d,[(rail1,676),(rail1,1250)],MUTED,4)
    linea(d,[(rail2,676),(rail2,1250)],MUTED,4)
    linea(d,[(rail1,862),(127,862)],TEAL,4)
    _contacto(d,179,862,"MuestraOK",False,v["MuestraOK"],104)
    linea(d,[(231,862),(273,862)],TEAL,4)
    linea(d,[(273,755),(273,969)],TEAL,4)
    linea(d,[(714,755),(714,969)],TEAL if enabled else DIM,4)
    for j,rama in enumerate(ld.CONTACTOS):
        y=755+j*107
        states=[bool(v[flag])!=nc for flag,nc in rama]
        txt(d,(298,y-68),names[j],20,MUTED,True)
        linea(d,[(273,y),(289,y)],TEAL if states[0] else DIM,4)
        _contacto(d,365,y,rama[0][0],rama[0][1],states[0],152)
        linea(d,[(441,y),(486,y)],TEAL if states[0] else DIM,4)
        _contacto(d,562,y,rama[1][0],rama[1][1],states[1],152)
        linea(d,[(638,y),(714,y)],TEAL if all(states) else DIM,4)
    color=TEAL if enabled else DIM
    linea(d,[(714,862),(803,862)],color,4)
    _bobina(d,841,862,"PuedeIntegrar",enabled)
    linea(d,[(879,862),(rail2,862)],color,4)
    txt(d,(126,1028),f"Bruta = {v['Bruta']:.1f} %    ·    ΔI = {v['DeltaI']:+.1f} %",28,WHITE,True)
    txt(d,(128,1073),"Bobina energizada: habilita MOVE." if enabled
        else "Bobina desenergizada: I conserva su valor.",25,TEAL if enabled else AMBER,True)
    linea(d,[(rail1,1194),(229,1194)],color,4)
    _contacto(d,318,1194,"PuedeIntegrar",False,enabled,178)
    linea(d,[(407,1194),(518,1194)],color,4)
    _bloque_ld(d,518,1155,305,"MOVE","ICandidato → I",enabled)
    linea(d,[(823,1194),(rail2,1194)],color,4)
    txt(d,(101,1290),"La bobina indica permiso; U es el valor numérico.",24,MUTED)


ST_PAGINAS = (
    ("IF NOT Inicializado THEN",
     "    PVAnterior := PV;", "    I := 0.0;",
     "    Inicializado := TRUE;", "END_IF;",
     "E := SP - PV;", "P := Kp * E;", "D := Kd * (PVAnterior - PV) / Ts;"),
    ("LimAlta := Bruta > 100.0;",
     "LimBaja := Bruta < 0.0;",
     "DeltaNeg := DeltaI < 0.0;",
     "DeltaPos := DeltaI > 0.0;",
     "PuedeIntegrar := (NOT LimAlta AND NOT LimBaja) OR",
     "   (LimAlta AND DeltaNeg) OR (LimBaja AND DeltaPos);",
     "IF PuedeIntegrar THEN I := ICandidato; END_IF;"),
    ("U := LIMIT(0.0, P + I + D, 100.0);", "PVAnterior := PV;"),
)


def _st(d,p,page):
    caja(d,(72,540,1000,1350),PANEL)
    txt(d,(104,565),f"ST · BLOQUE PID · {page+1}/3",30,BLUE,True)
    lines=ST_PAGINAS[page]
    k=min(len(lines)-1,int(p*len(lines)))
    for j,l in enumerate(lines):
        y=633+j*66
        if j==k:
            d.rounded_rectangle((92,y-7,977,y+42),7,fill="#17445B")
        txt(d,(106,y),l,29 if len(l)<41 else 25,WHITE,j==k)
    if page==0:
        txt(d,(104,1223),"Una vez al arrancar; P y D se calculan cada muestra.",25,MUTED)
    elif page==1:
        txt(d,(104,1223),"Las tres condiciones son las tres ramas de Ladder.",25,MUTED)
    else:
        for j,(label,explain) in enumerate((("LÍMITE","U queda entre 0 % y 100 %."),
                                           ("MEMORIA","PVAnterior se guarda para calcular D."))):
            y=835+j*133
            caja(d,(102,y,975,y+108),"#123242")
            txt(d,(127,y+16),label,24,BLUE,True)
            txt(d,(127,y+53),explain,27,WHITE)
        txt(d,(104,1234),"El programa completo conserva el mismo Ts positivo.",25,MUTED)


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
    if 7<=i<=13:
        _mini(d,row,"LADDER (LD)" if i<11 else "TEXTO ESTRUCTURADO (ST)")
        if i==7:
            _redes(d,ld.PD,"1–6",p,pre=("INIT",),
                   note="MuestraOK comprueba Ts; la tarea ya es periódica.")
        elif i==8:
            if p<.48:
                _redes(d,ld.CANDIDATA,"CANDIDATO",p/.48,note="ICandidato todavía no se guarda.")
            else:
                prev=CON[k-1] if k else None
                _,v=ld.evaluar_ld(CONSIGNA,row.temperatura,
                                   prev.temperatura if prev else None,prev.i if prev else 0.,traza=True)
                _banderas_ld(d,v)
        elif i==9:
            prev=CON[k-1] if k else None
            _,v=ld.evaluar_ld(CONSIGNA,row.temperatura,
                               prev.temperatura if prev else None,prev.i if prev else 0.,traza=True)
            _ramas_integral(d,v,p)
        elif i==10:
            _redes(d,ld.SALIDA,"13–16",p,note="MOVE guarda la medición recién usada.")
        else:
            _st(d,p,i-11)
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
