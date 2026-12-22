"""EP032: una misma tarea de llenado, programada en LD o en ST."""
from pathlib import Path

from PIL import ImageDraw

from . import plc
from .revision import AMBER, MUTED, TEAL, WHITE, base, caja, cues, linea, progreso, txt

GUION = Path(__file__).resolve().parents[3] / "episodes/EP032/produccion/guion.srt"
CUES = cues(GUION)
DURATION = CUES[-1][1]
MINIMO_ESCENA = 4.8
ST = ("Llenando := NOT NivelAlto AND",
      "            (NivelBajo OR Llenando);",
      "Valvula  := Llenando;")
HEAD = (
    ("El mismo tanque, dos programas", "Dos sensores · una válvula · sin pulsador"),
    ("Tres zonas, dos entradas", "NivelBajo y NivelAlto son bits de condición"),
    ("Ladder · leé la primera red", "NO sigue el bit · NC lo niega"),
    ("Ladder · el mínimo arranca", "La rama superior activa Llenando"),
    ("Ladder · la memoria mantiene", "La rama inferior conserva Llenando"),
    ("Ladder · el máximo corta", "El NC de NivelAlto corta las dos ramas"),
    ("Ladder · la segunda red", "Llenando es memoria; Valvula es una salida"),
    ("ST · escribí la misma lógica", "Dos asignaciones, en este orden"),
    ("ST · serie y paralelo", "NC → NOT  ·  serie → AND  ·  paralelo → OR"),
    ("ST · de memoria a salida", "El lado derecho lee el valor anterior"),
    ("Mismas entradas, mismo estado", "LD y ST dan la misma orden por lectura"),
    ("¿Qué pasa entre los sensores?", "La historia cambia la salida; el nivel no"),
    ("El máximo siempre corta", "Un par incoherente no representa un nivel real"),
)
CASOS = (plc.CASOS[0], plc.CASOS[1], plc.CASOS[2], plc.CASOS[3])


def ejecutar_ld(bajo, alto, anterior):
    """R1 escribe una bobina normal; R2 lee ese bit nuevo."""
    rama_superior, rama_inferior = bool(bajo), bool(anterior)
    nc_nivel_alto = not alto
    memoria = nc_nivel_alto and any((rama_superior, rama_inferior))
    return int(memoria), int(bool(memoria))


def ejecutar_st(bajo, alto, anterior):
    llenando = not alto and (bajo or anterior)
    valvula = llenando
    return int(llenando), int(valvula)


def muestra(i,p):
    """Recortes físicos y secuencia de lecturas del mismo modelo de EP021."""
    if i in (0,1):
        j = 2 if i==0 else 11
        return plc.nivel_tanque(j,p), *plc.estado(j,p)[:4], plc.estado_previo(j,p)
    case = {2:0,3:0,4:1,5:2,6:1,7:0,8:1,9:2,12:2}.get(i)
    if case is None:
        case = min(3,int(p*4)) if i==10 else (1 if p<.5 else 3)
    _, nivel, anterior = CASOS[case]
    if i==3:
        nivel = plc.nivel_tanque(4,p)
    elif i in (4,6,8):
        nivel = plc.nivel_tanque(6,p)
    elif i in (5,9) and p>=.05:
        # Este corte toma la lectura que ya detectó el máximo.
        nivel = max(plc.NIVEL_MAX,plc.nivel_tanque(7,p))
    entradas=plc.sensores(nivel)
    memoria,valvula=ejecutar_ld(*entradas,anterior)
    return nivel,entradas,entradas,memoria,valvula,anterior


def _h(d,a,b,y,color):
    linea(d,[(a,y),(b,y)],color,5)


def _contacto(d,x,y,label,activo,*,nc=False):
    col=TEAL if activo else MUTED
    for dx in (-17,17):
        linea(d,[(x+dx,y-19),(x+dx,y+19)],col,5)
    if nc:
        linea(d,[(x-22,y+24),(x+22,y-24)],col,4)
    txt(d,(x,y-33),label,22,WHITE,True,anchor="mm")


def _bobina(d,x,y,label,activa):
    col=TEAL if activa else MUTED
    d.arc((x-29,y-20,x+29,y+20),119,241,fill=col,width=5)
    d.arc((x-29,y-20,x+29,y+20),299,61,fill=col,width=5)
    txt(d,(x,y-33),label,22,WHITE,True,anchor="mm")


def _panel(d,nombre,bajo,alto,anterior):
    caja(d,(72,868,1000,1376),"#0B202B")
    txt(d,(100,886),nombre,26,TEAL,True)
    txt(d,(100,927),f"NivelBajo = {bajo}     NivelAlto = {alto}     Llenando antes = {anterior}",23,WHITE)


def _ladder(d,bajo,alto,anterior,memoria,i):
    _panel(d,"LADDER (LD)  ·  REDES EN ORDEN",bajo,alto,anterior)
    permiso=not alto
    c0=TEAL if permiso else MUTED
    cb=TEAL if permiso and bajo else MUTED
    ca=TEAL if permiso and anterior else MUTED
    cv=TEAL if memoria else MUTED
    x0,x1=127,951
    for x in (x0,x1):
        linea(d,[(x,969),(x,1308)],MUTED,5)
    y=1038; lower=1128
    txt(d,(147,977),"01",22,TEAL,True)
    _h(d,x0,275,y,TEAL); _contacto(d,292,y,"NivelAlto",permiso,nc=True)
    _h(d,309,556,y,c0); _contacto(d,573,y,"NivelBajo",permiso and bajo)
    _h(d,590,729,y,cb); _h(d,729,807,y,cv); _bobina(d,836,y,"Llenando",memoria); _h(d,865,x1,y,cv)
    linea(d,[(407,y),(407,lower),(556,lower)],c0,5)
    _contacto(d,573,lower,"Llenando",permiso and anterior)
    linea(d,[(590,lower),(729,lower),(729,y)],ca,5)
    for x,c in ((407,c0),(729,cv)):
        d.ellipse((x-5,y-5,x+5,y+5),fill=c)
    y=1265
    txt(d,(147,1182),"02",22,TEAL,True)
    _h(d,x0,556,y,TEAL); _contacto(d,573,y,"Llenando",memoria)
    _h(d,590,807,y,cv); _bobina(d,836,y,"Valvula",memoria); _h(d,865,x1,y,cv)
    txt(d,(100,1320),("La red 01 actualiza memoria; la 02 comanda DO0." if i!=6 else
                      "Llenando nuevo alimenta la bobina de salida Valvula."),25,WHITE)


def _st(d,bajo,alto,anterior,memoria,i):
    _panel(d,"TEXTO ESTRUCTURADO (ST)  ·  MISMAS DOS REDES",bajo,alto,anterior)
    for k,line in enumerate(ST):
        y=988+k*67
        if (k==2)==(i==9):
            d.rounded_rectangle((94,y-7,976,y+47),8,fill="#17445B")
        txt(d,(113,y),line,33,WHITE,True)
    txt(d,(105,1230),f"Llenando nuevo = {memoria}     Valvula / DO0 = {memoria}",27,TEAL,True)
    txt(d,(105,1304),"En la primera línea, la derecha lee Llenando anterior.",23,MUTED)


def _tabla(d,bajo,alto,anterior,memoria,i):
    _panel(d,("LD Y ST  ·  MISMA LECTURA" if i!=12 else "ALCANCE DEL MODELO"),bajo,alto,anterior)
    rows = (("LD   →",ejecutar_ld(bajo,alto,anterior)[1]),("ST   →",ejecutar_st(bajo,alto,anterior)[1]))
    for k,(nombre,val) in enumerate(rows):
        y=992+k*87
        caja(d,(104,y,968,y+69),"#123242")
        txt(d,(123,y+15),nombre,32,WHITE,True)
        txt(d,(295,y+18),"Valvula abierta" if val else "Valvula cerrada",28,TEAL if val else WHITE,True)
    if i==12:
        txt(d,(105,1190),"NivelBajo = 1 y NivelAlto = 1 no es un nivel físico.",25,AMBER,True)
        txt(d,(105,1239),"En el modelo ese par ordena cerrar. No es diagnóstico",24,MUTED)
        txt(d,(105,1281),"ni reemplaza protecciones independientes.",24,MUTED)
    elif i==11:
        txt(d,(104,1210),"Nivel entre sensores: ambos bits están en 0.",26,WHITE,True)
        txt(d,(104,1275),"Si Llenando era 0, sigue 0. Si era 1, sigue 1.",26,MUTED)
    else:
        txt(d,(104,1210),"Mismo estado previo y mismas entradas.",27,WHITE,True)
        txt(d,(104,1275),"Se ejecuta un programa o el otro, no ambos.",25,MUTED)


def frame(t):
    t=max(0.,float(t)); i=min(len(CUES)-1,int(t//6)); p=min(.9999,t/6-i)
    nivel,fisico,(bajo,alto),memoria,valvula,anterior=muestra(i,p)
    im=base("EP. 032","32 / AUTOMATIZACIÓN",*HEAD[i],CUES[i][2])
    d=ImageDraw.Draw(im)
    plc.banco(d,fisico,valvula,nivel,p)
    if 2<=i<=6:
        _ladder(d,bajo,alto,anterior,memoria,i)
    elif 7<=i<=9:
        _st(d,bajo,alto,anterior,memoria,i)
    else:
        _tabla(d,bajo,alto,anterior,memoria,i)
    progreso(d,t,DURATION)
    return im
