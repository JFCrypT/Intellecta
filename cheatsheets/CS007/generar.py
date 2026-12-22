"""CS007: PLC Ladder/ST y el tanque didáctico EP032. Original verificable."""
from pathlib import Path
import sys
from PIL import ImageFont
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from style import *
CS="CS007"; TOTAL=3
def mkpage(title,sub,idx): return page(CS,title,sub,idx,TOTAL,"AUTOMATIZACIÓN")
def save(im,i):return export(im,CS,i)
def centered(d,xy,s,size=28,color=FG,bold=False):text(d,xy,s,size,color,bold,"mm")
def label(d,x,y,s,size=27,color=MUTED,bold=False):text(d,(x,y),s,size,color,bold)
def source(d,s):label(d,63,1241,s,22,MUTED)
def wire(d,points,c=FG,w=4):
    d.line(points,fill=c,width=w,joint="curve")
def dot(d,x,y,c=FG,r=5):
    d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def contact(d,x,y,name="",nc=False,c=FG,size=26):
    # Short leads end exactly at the two bars.
    wire(d,[(x-48,y),(x-16,y)],c,4);wire(d,[(x+16,y),(x+48,y)],c,4)
    wire(d,[(x-16,y-19),(x-16,y+19)],c,5); wire(d,[(x+16,y-19),(x+16,y+19)],c,5)
    if nc:wire(d,[(x-23,y+24),(x+23,y-24)],c,4)
    if name:centered(d,(x,y-48),name,size,FG,True)
def coil(d,x,y,name="",c=FG,size=26):
    wire(d,[(x-53,y),(x-28,y)],c,4);wire(d,[(x+28,y),(x+53,y)],c,4)
    d.arc((x-28,y-24,x+28,y+24),118,242,fill=c,width=5)
    d.arc((x-28,y-24,x+28,y+24),298,62,fill=c,width=5)
    if name:centered(d,(x,y-48),name,size,FG,True)

def tanque(d):
    # Tank depiction: between sensors, no current sensor condition active.
    x0,x1,top,bottom=120,380,380,591
    d.rounded_rectangle((x0,top,x1,bottom),25,outline=MUTED,width=5,fill=BG)
    d.rounded_rectangle((x0+9,top+92,x1-9,bottom-9),15,fill="#15566B")
    wire(d,[(x0+10,top+92),(x1-10,top+92)],BLUE,4)
    # Upper/lower sensors drawn as solid horizontal pins.
    for y,n,color in [(top+48,"NivelAlto",GOLD),(top+154,"NivelBajo",TEAL)]:
        d.rounded_rectangle((x1-22,y-10,x1+12,y+10),5,fill=color)
    # Inlet: pipe with valve and arrow directed into tank.
    wire(d,[(89,347),(232,347)],MUTED,5)
    wire(d,[(270,347),(300,347),(300,top)],MUTED,5)
    d.polygon([(232,332),(232,362),(251,347)],outline=BLUE,fill=BG)
    d.polygon([(270,332),(270,362),(251,347)],outline=BLUE,fill=BG)
    wire(d,[(251,332),(251,318)],BLUE,4)
    arrow(d,(300,top-16),(300,top+21),BLUE,4,11)
    label(d,89,310,"Válvula",25,BLUE,True)
    label(d,146,545,"Agua",25,FG)
    # PLC
    d.rounded_rectangle((684,362,963,591),16,outline=BLUE,fill="#102A35",width=3)
    d.rounded_rectangle((699,375,948,424),10,fill=BG)
    label(d,714,386,"PLC",31,FG,True)
    for x,c in [(890,TEAL),(921,GOLD)]:dot(d,x,400,c,6)
    for y,txt,c in [(447,"DI1 / Alto",GOLD),(511,"DI0 / Bajo",TEAL),(568,"DO0 / Válvula",BLUE)]:
        d.rounded_rectangle((696,y-18,947,y+18),6,fill="#16414A")
        label(d,711,y-15,txt,22,c,True)
    # Lines: arrows denote logical signal flow; no real wiring.
    wire(d,[(392,428),(520,428),(520,447)],GOLD,3);arrow(d,(520,447),(684,447),GOLD,3,11)
    wire(d,[(392,534),(566,534),(566,511)],TEAL,3);arrow(d,(566,511),(684,511),TEAL,3,11)
    label(d,403,393,"Alto = 0",24,GOLD,True)
    label(d,403,546,"Bajo = 0",24,TEAL,True)
    # Logical DO0 identifies command rather than actual installation wires.
    wire(d,[(963,568),(986,568),(986,330),(251,330)],BLUE,3)
    arrow(d,(251,330),(251,340),BLUE,3,8)
    label(d,405,590,"Orden de válvula según memoria",22,MUTED)

def page1():
    im,d=mkpage("PLC: Ladder y ST","Una lógica industrial; dos lenguajes de programación",1)
    box(d,(60,258,1020,635),"PROCESO DIDÁCTICO: LLENADO AUTOMÁTICO")
    tanque(d)
    box(d,(60,655,1020,985),"ELEMENTOS DE LADDER (LD)")
    # Three symbols as cards and their logic
    for x,y,name,nc,typ,cond in [
        (245,823,"NO",False,"contact","Pasa si A = 1"),
        (540,823,"NC",True,"contact","Pasa si A = 0"),
        (835,823,"Bobina",False,"coil","Escribe Q = red")]:
        d.rounded_rectangle((x-132,714,x+132,921),14,fill=BG,outline=BORDER,width=2)
        centered(d,(x,743),name,30,TEAL,True)
        if typ=="contact":contact(d,x,y,"A",nc=nc,c=FG,size=20)
        else:coil(d,x,y,"Q",c=FG,size=20)
        centered(d,(x,877),cond,23,FG)
    wrapped(d,(85,935),"NO/NC describen aquí la evaluación del bit, no el cableado físico.",890,25,GOLD,True)
    box(d,(60,1005,1020,1228),"CICLO DE EJECUCIÓN DEL EJEMPLO")
    for x,n,ti,co in [(85,"1","Leer entradas",BLUE),(395,"2","Evaluar redes",TEAL),(705,"3","Actualizar salida",GOLD)]:
        d.rounded_rectangle((x,1063,x+290,1177),12,fill=BG,outline=BORDER,width=2)
        centered(d,(x+145,1090),n,31,co,True)
        centered(d,(x+145,1140),ti,25,FG,True)
    arrow(d,(375,1120),(395,1120),MUTED,2,9);arrow(d,(685,1120),(705,1120),MUTED,2,9)
    centered(d,(540,1200),"Se repite; la memoria conserva el estado entre ciclos.",24,MUTED)
    source(d,"IEC 61131-3; CODESYS Ladder y ST; ejemplo EP032.")
    return save(im,1)

def ladder(d):
    xL,xR=100,980; y1=403; y2=515; y3=655
    for x in (xL,xR):wire(d,[(x,344),(x,700)],MUTED,6)
    # Rung 01 left: NC NivelAlto then two branch contacts parallel.
    contact(d,253,y1,"NivelAlto",True,GOLD,25)
    wire(d,[(xL,y1),(205,y1)],FG,4);wire(d,[(301,y1),(382,y1)],FG,4)
    # upper and lower branches
    contact(d,535,y1,"NivelBajo",False,TEAL,25)
    contact(d,535,y2,"Llenando",False,TEAL,25)
    wire(d,[(382,y1),(487,y1)],FG,4)
    wire(d,[(382,y1),(382,y2),(487,y2)],FG,4)
    wire(d,[(583,y1),(682,y1)],FG,4)
    wire(d,[(583,y2),(682,y2),(682,y1)],FG,4)
    dot(d,382,y1);dot(d,682,y1)
    coil(d,827,y1,"Llenando",TEAL,25)
    wire(d,[(682,y1),(774,y1)],FG,4);wire(d,[(880,y1),(xR,y1)],FG,4)
    label(d,111,320,"01",22,MUTED,True)
    label(d,111,581,"02",22,MUTED,True)
    contact(d,535,y3,"Llenando",False,TEAL,25)
    coil(d,827,y3,"Valvula",BLUE,25)
    wire(d,[(xL,y3),(487,y3)],FG,4)
    wire(d,[(583,y3),(774,y3)],FG,4)
    wire(d,[(880,y3),(xR,y3)],FG,4)
    label(d,86,727,"Red 01: Llenando es una memoria.   Red 02: Valvula es DO0.",24,MUTED)
def page2():
    im,d=mkpage("Ladder y ST equivalentes","Llenado sin pulsador; el sensor superior tiene prioridad",2)
    box(d,(60,258,1020,785),"LADDER: DOS REDES EN ORDEN")
    ladder(d)
    box(d,(60,804,1020,1069),"STRUCTURED TEXT: LAS MISMAS ASIGNACIONES")
    mono=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",30)
    d.rounded_rectangle((85,856,995,1002),14,fill=BG)
    for i,t in enumerate(["Llenando := NOT NivelAlto AND","            (NivelBajo OR Llenando);","Valvula  := Llenando;"]):
        assert d.textlength(t,font=mono)<886
        d.text((102,871+39*i),t,font=mono,fill=FG)
    label(d,85,1018,"Primera línea: la derecha lee Llenando del ciclo anterior.",24,MUTED)
    box(d,(60,1089,1020,1228),"EQUIVALENCIAS BOOLEANAS")
    for x,a,b in [(90,"NC","NOT"),(400,"Serie","AND"),(730,"Paralelo","OR")]:
        label(d,x,1139,a,25,FG)
        label(d,x,1172,b,31,TEAL,True)
    source(d,"LD y ST describen un único programa alternativo, no ambos a la vez.")
    return save(im,2)

def logic(bajo,alto,prev):return int((not alto) and (bajo or prev))

def page3():
    im,d=mkpage("Memoria del tanque","La salida depende del nivel actual y del estado anterior",3)
    box(d,(60,258,1020,520),"LECTURAS DEL PROCESO")
    # three zones and status cards
    for i,(ttl,bits,note,c) in enumerate([
        ("Bajo mínimo","B=1  A=0","Inicia llenado",TEAL),
        ("Entre sensores","B=0  A=0","Conserva memoria",BLUE),
        ("En máximo","B=0  A=1","Corta llenado",GOLD)]):
        x=85+308*i
        d.rounded_rectangle((x,315,x+290,481),15,outline=BORDER,width=2,fill=BG)
        centered(d,(x+145,352),ttl,26,FG,True)
        centered(d,(x+145,394),bits,25,c,True)
        centered(d,(x+145,442),note,22,FG)
    label(d,85,487,"B: NivelBajo; A: NivelAlto; M: Llenando; Q: Valvula.",23,MUTED)
    box(d,(60,539,1020,1072),"TABLA DE TRANSICIÓN: UN CICLO DEL PLC")
    heads=["B","A","M antes","M nueva","Q / DO0"]
    x0=85;x1=995; widths=(110,110,228,228,234)
    edges=[x0]
    for w in widths:edges.append(edges[-1]+w)
    assert edges[-1]==x1
    cy=601;rh=45
    d.rounded_rectangle((x0,cy,x1,cy+rh),10,fill="#164249")
    for j,h in enumerate(heads):centered(d,((edges[j]+edges[j+1])/2,cy+rh/2),h,25,TEAL,True)
    rows=[(b,a,m,logic(b,a,m),logic(b,a,m)) for b in (0,1) for a in (0,1) for m in (0,1)]
    for i,r in enumerate(rows):
        y=cy+rh*(i+1)
        if r[:2]==(1,1):
            d.rounded_rectangle((x0,y,x1,y+rh),9,fill="#372F21")
        elif r[:2]==(0,0):
            d.rounded_rectangle((x0,y,x1,y+rh),9,fill="#142F40")
        for j,z in enumerate(r):
            centered(d,((edges[j]+edges[j+1])/2,y+rh/2),str(z),28,GOLD if r[:2]==(1,1) else FG if j<3 else TEAL,j>=3)
        line(d,(x0,y+rh),(x1,y+rh),BORDER,2)
    label(d,86,1024,"B=A=1: incoherente para este tanque; la orden se cierra.",24,GOLD,True)
    box(d,(60,1090,1020,1228),"DETALLE IMPORTANTE")
    wrapped(d,(85,1154),"La memoria intermedia mantiene el llenado. El modelo no diagnostica averías ni sustituye protecciones independientes.",895,27,FG,False,7)
    source(d,"M nueva = NOT A AND (B OR M antes); Q = M nueva.")
    return save(im,3)

def main():
    for p in (page1(),page2(),page3()):print(p)
if __name__=="__main__":main()
