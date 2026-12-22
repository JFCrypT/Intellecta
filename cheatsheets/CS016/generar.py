"""FET: guía de pequeña señal, NMOS y referencia JFET del integrador."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/"CS015"))
import generar as shared
from generar import output,pi,top
shared.ROOT=ROOT
def fet():
    cs="CS016";N=8
    output(cs,1,N,"MOSFET: pequeña señal","Linealización en torno al punto Q",[
      ("1. Determinar operación NMOS",["VOV = VGSQ − Vt; para amplificación VOV > 0 y VDSQ ≥ VOV.","Corte: VGS ≤ Vt. Tríodo: 0 ≤ VDS < VOV."]),
      ("2. Corriente de saturación",["Modelo cuadrático ideal: IDQ = (k'n/2)(W/L)VOV².","gm = ∂ID/∂VGS = k'n(W/L)VOV = 2 IDQ/VOV."]),
      ("3. Resistencia dinámica",["rd = (∂ID/∂VDS)⁻¹ ≈ 1/(λ IDQ); yos = 1/rd.","Si se desprecia modulación del canal (λ = 0), rd → ∞."]),
      ("4. Preparar equivalente de CA",["Tensiones DC a tierra de CA; acoples y bypass en corto en banda media. Calcular Av, Zi y Zo."])])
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
      ("JFET de canal N: Shockley",["ID = IDSS(1 − VGS/VGS(off))².","gm0 = 2IDSS/|VGS(off)|; gm = gm0(1−VGS/VGS(off))."]),
      ("MOSFET de deplexión (D-MOS)",["Canal presente con VGS = 0; puede empobrecerse o enriquecerse. El punto Q fija gm y rd."]),
      ("MOSFET de enriquecimiento (E-MOS)",["Canal inducido cuando VGS supera Vt. No usar Shockley con IDSS si es E-MOS."]),
      ("Conexión JFET–BJT del integrador",["Un seguidor de fuente puede excitar un seguidor de emisor: no inversores, adaptación de impedancias. Evaluar carga de la segunda etapa."])])
    output(cs,7,N,"Modelo equivalente de Thévenin","Seguidor FET con drenador a tierra de CA",[
      ("Transformar la salida",["μ = gm rd; con entrada vg ideal: vTH = μ vg/(μ+1).","RTH = rd/(μ+1) = rd || (1/gm)."]),
      ("Con carga R'L",["vo = vTH R'L/(RTH + R'L); R'L = RS || RL.","Equivale a Av = gm(RS || RL || rd)/(1 + gm(RS || RL || rd))."]),
      ("Si excita otro transistor",["La impedancia incremental de la etapa siguiente carga el seguidor FET.","Ejemplo: si μ = 200, rd = 50 kΩ y ZL = 10 kΩ, RTH ≈ 249 Ω y Av ≈ 0,971."]),
      ("Uso del modelo",["Representación alternativa del mismo circuito incremental. No reemplaza el análisis DC ni implica que la ganancia sea exactamente uno."])])
    output(cs,8,N,"Polarización y cálculo en CA","Procedimiento de resolución de ejercicios",[
      ("Divisor de puerta NMOS",["VG = VDD R2/(R1+R2) porque IG ≈ 0.","VGSQ = VG − IDQ RS; VDSQ = VDD − IDQ(RD+RS)."]),
      ("Hallar Q",["Resolver la ecuación de corriente con la polarización. Elegir raíz física y comprobar región de operación.","Luego hallar gm y rd; no confundir la resistencia de canal en tríodo con rd en saturación."]),
      ("Impedancias y ganancias",["Av = vo/vi; Zi = vi/ii; Zo = vp/ip con RL retirada y entrada independiente anulada.","Ai = Av Zi/RL para carga resistiva y Zi finita. La corriente de puerta intrínseca ideal es cero, no una corriente de entrada finita."]),
      ("En canal P",["Se invierten las polaridades y sentidos de corriente respecto del modelo de canal N. Usar magnitudes coherentes."])])
if __name__=="__main__":fet()
