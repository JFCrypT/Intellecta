"""FET: guía de pequeña señal, NMOS y referencia JFET del integrador."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/"CS015"))
import generar as shared
from generar import output,pi,top
shared.ROOT=ROOT
def fet():
    cs="CS016";N=10
    output(cs,1,N,"MOSFET: pequeña señal","Linealización en torno al punto Q",[
      ("1. Determinar operación NMOS",["VOV = VGSQ − Vt; para amplificación VOV > 0 y VDSQ ≥ VOV.","Corte: VGS ≤ Vt. Tríodo: VOV > 0 y 0 ≤ VDS < VOV."]),
      ("2. Corriente de saturación",["Modelo cuadrático ideal: IDQ = (k'n/2)(W/L)VOV².","gm = ∂ID/∂VGS = k'n(W/L)VOV = 2 IDQ/VOV."]),
      ("3. Resistencia dinámica",["rd = (∂ID/∂VDS)⁻¹ ≈ 1/(λ IDQ); yos = 1/rd.","Si se desprecia modulación del canal (λ = 0), rd → ∞."]),
      ("4. Preparar equivalente de CA",["Cortocircuitar fuentes ideales de tensión DC (VDD a masa de CA); abrir fuentes ideales de corriente DC. Acople y bypass en corto si su reactancia es despreciable."])])
    output(cs,2,N,"MOSFET: modelo incremental","Puerta aislada: corriente de entrada ideal nula",[
      ("Fuente controlada y resistencia",["id = gm vgs + vds/rd. rd modela pendiente finita.","Válido en banda media, cuerpo unido a fuente; se omiten capacitancias internas."]),
      ("Ejemplo numérico",["IDQ = 1 mA; VOV = 0,5 V; λ = 0,02 V⁻¹.","gm = 4 mS; rd ≈ 50 kΩ; entrada ideal abierta."])],lambda d:pi(d,True))
    output(cs,3,N,"Fuente común (CS)","Entrada G; salida D; source en tierra de CA",[
      ("Ganancia de tensión",["R'D = RD || RL || rd; Av = −gm R'D.","Zi ≈ RG; Zo = RD || rd sin RL."]),
      ("Sin bypass de RS, rd → ∞",["Av ≈ −gm(RD || RL)/(1 + gm RS).","La degeneración de fuente reduce ganancia y mejora linealidad."])],lambda d:top(d,True,("in","out","gnd")))
    output(cs,4,N,"Puerta común (CG)","Entrada S; salida D; gate a tierra de CA",[
      ("Ganancia no inversora",["Con rd → ∞: Av = +gm(RD || RL); Zi ≈ 1/gm.","Si hay RS en la entrada, Zi ≈ RS || (1/gm)."]),
      ("Impedancia y aplicación",["Zo ≈ RD con rd → ∞. Alta frecuencia; baja impedancia de entrada."])],lambda d:top(d,True,("gnd","out","in")))
    output(cs,5,N,"Drenador común (CD)","Seguidor de fuente: entrada G; salida S",[
      ("Ganancia",["R'S = RS || RL || rd; Av = gm R'S/(1 + gm R'S). No invierte.","Zi ≈ RG. Zo ≈ RS || rd || (1/gm), sin RL."]),
      ("Ejemplo",["gm = 4 mS; R'S = 1 kΩ; Av = 0,8.","Alta impedancia de entrada y baja de salida."])],lambda d:top(d,True,("in","gnd","out")))
    output(cs,6,N,"JFET y MOSFET de deplexión","Mismo equivalente gm vgs y rd, distinta polarización",[
      ("JFET de canal N: Shockley",["En saturación, VGS(off) ≤ VGS ≤ 0: ID = IDSS(1 − VGS/VGS(off))².","gm0 = 2IDSS/|VGS(off)|; gm = gm0(1−VGS/VGS(off))."]),
      ("MOSFET de deplexión (D-MOS)",["Canal presente con VGS = 0; puede empobrecerse o enriquecerse. El punto Q fija gm y rd."]),
      ("MOSFET de enriquecimiento (E-MOS)",["Canal inducido cuando VGS supera Vt. No usar Shockley con IDSS si es E-MOS."]),
      ("Conexión de etapas JFET–BJT",["Un seguidor de fuente puede excitar un seguidor de emisor: no inversores, adaptación de impedancias. Evaluar carga de la segunda etapa."])])
    output(cs,7,N,"Modelo equivalente de Thévenin","Seguidor FET con drenador a tierra de CA",[
      ("Transformar la salida",["μ = gm·rds; rds = rd. Con drenador a tierra: vTH = μ·vgd/(μ+1).","RTH = rds/(μ+1) = rds || (1/gm)."]),
      ("Con carga R'L",["vo = vTH R'L/(RTH + R'L); R'L = RS || RL.","Equivale a Av = gm(RS || RL || rd)/(1 + gm(RS || RL || rd))."]),
      ("Si excita otro transistor",["La impedancia incremental de la etapa siguiente carga el seguidor FET.","Ejemplo: si μ = 200, rd = 50 kΩ y R'L = 10 kΩ, RTH ≈ 249 Ω y Av ≈ 0,971."]),
      ("Uso del modelo",["Representación alternativa del mismo circuito incremental. No reemplaza el análisis DC ni implica que la ganancia sea exactamente uno."])])
    output(cs,8,N,"Polarización y cálculo en CA","Procedimiento de resolución de ejercicios",[
      ("Divisor de puerta NMOS",["VG = VDD R2/(R1+R2) porque IG ≈ 0.","VGSQ = VG − IDQ RS; VDSQ = VDD − IDQ(RD+RS)."]),
      ("Hallar Q",["Resolver la ecuación de corriente con la polarización. Elegir raíz física y comprobar región de operación.","Luego hallar gm y rd; no confundir la resistencia de canal en tríodo con rd en saturación."]),
      ("Impedancias y ganancias",["Av = vo/vi; Zi = vi/ii; Zo = vp/ip con RL retirada y entrada independiente anulada.","Ai = Av Zi/RL para carga resistiva y Zi finita. La corriente de puerta intrínseca ideal es cero, no una corriente de entrada finita."]),
      ("En canal P",["Se invierten las polaridades y sentidos de corriente respecto del modelo de canal N. Usar magnitudes coherentes."])])
    output(cs,9,N,"Seguidor JFET y seguidor BJT","Dos etapas y modelo híbrido h",[
      ("1. Equivalente de la primera etapa",["Drenador y colector a tierra en CA. vgd = vi.","vTH = μ·vi/(μ+1); RTH = rds/(μ+1).","Salida JFET al puerto de base; hre = hoe = 0. RE es la carga del emisor; sin derivaciones adicionales."]),
      ("2. Malla y ganancia de tensión",["vTH = ib[RTH + hie + (hfe+1)RE].","ve = (hfe+1)ib RE.","Av = μ(hfe+1)RE / [rds + (μ+1)(hie + (hfe+1)RE)]."]),
      ("3. Impedancia de salida",["Retirar RE, anular vi e inyectar ip en el emisor.","Ro = [rds + (μ+1)hie]/[(μ+1)(hfe+1)].","Es la impedancia de ambas etapas desde el puerto de emisor."])])

    # Modelo de dos etapas del ejercicio, redibujado en forma incremental.
    from style import page,box,text,arrow,FG,TEAL,GOLD,MUTED,export,ImageDraw
    from generar import wire,resistor,ground,source,node
    im,d=page(cs,"Equivalente del amplificador","Thévenin de JFET y modelo h de BJT",10,N,"ELECTRÓNICA")
    box(d,(60,260,1020,890),"Esquema de pequeña señal (banda media)")
    # Generador vTH y RTH en serie hasta la base; corriente de entrada ib.
    y=430; bot=805
    d.ellipse((105,585,185,665),outline=FG,width=3)
    text(d,(145,599),"+",25,FG,True,"mm");text(d,(145,650),"−",25,FG,True,"mm")
    wire(d,[(145,585),(145,y),(210,y)])
    linecolor=FG
    d.rectangle((245,y-12,350,y+12),outline=FG,width=3);wire(d,[(210,y),(245,y)]);wire(d,[(350,y),(560,y)])
    text(d,(297,y-43),"RTH",27,GOLD,True,"mm");text(d,(102,550),"vTH",26,TEAL,True)
    arrow(d,(392,y-32),(490,y-32),TEAL,3);text(d,(442,y-62),"ib",23,TEAL,True,"mm")
    node(d,560,y);text(d,(560,y-50),"B",27,GOLD,True,"mm")
    resistor(d,560,y,245,"hie",side=-1)
    # Current source from collector (AC ground) to E.
    source(d,840,490,185,"hfe ib",side=-1)
    wire(d,[(840,490),(925,490),(925,515)]);ground(d,925,515)
    wire(d,[(560,675),(840,675)]);node(d,560,675);node(d,840,675)
    resistor(d,560,675,130,"RE");ground(d,560,805)
    wire(d,[(145,665),(145,805),(560,805)]);node(d,560,805)
    text(d,(875,675),"ve = vo",25,TEAL,True);text(d,(600,643),"E",26,GOLD,True)
    text(d,(85,851),"hre = hoe = 0; colector conectado a tierra de CA.",24,MUTED)
    box(d,(60,912,1020,1252),"Lectura del circuito")
    from style import wrapped
    wrapped(d,(85,988),"La primera etapa se reemplaza por vTH y RTH. La resistencia hie y la carga reflejada (hfe+1)RE fijan ib. La salida es ve sobre RE; para hallar Ro, retirar RE, anular vi e inyectar corriente de prueba.",900,30,FG)
    export(im,cs,10,ROOT)
if __name__=="__main__":fet()
