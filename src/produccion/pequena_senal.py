"""Diagramas originales de pequeña señal; base de CS015 y nuevos ejemplos."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'cheatsheets'/'CS015'))
import generar as cs
from src.produccion.revision_didactica import draw_text, BG, WHITE, CYAN, AMBER
def source_frame(i,u=1,fet=False):
    im=Image.new('RGB',(1080,1920),BG)
    d=ImageDraw.Draw(im)
    def label(y,s,color=WHITE,start=39):
        draw_text(d,s,(90,y,930,y+110),start,30,True,color,3,align='center')
    def diagram(fn,y,h=480):
        a=Image.new('RGB',(1080,1350),cs.BG); fn(ImageDraw.Draw(a))
        b=a.crop((60,264,1021,761))
        b=b.resize((890,round(b.height*890/b.width)),Image.Resampling.LANCZOS)
        im.paste(b,(65,y))
    def dc(d2):
        cs.box(d2,(60,264,1020,760),'Circuito equivalente de continua')
        # Fuente común de tensión DC, resistores y dispositivo.
        x=660; b=390; y=360; top=335; z=580

        # Alimentación VCC/VDD de continua referida a tierra.
        ps=145
        cs.wire(d2,[(ps,top),(x,top)])
        cs.wire(d2,[(ps,top),(ps,413)])
        d2.ellipse((ps-29,413,ps+29,471),outline=cs.FG,width=3)
        cs.text(d2,(ps,424),"+",22,cs.FG,True,"mm")
        cs.text(d2,(ps,460),"−",22,cs.FG,True,"mm")
        cs.wire(d2,[(ps,471),(ps,665)]);cs.ground(d2,ps,665)
        if not fet: cs.node(d2,b,top)
        cs.text(d2,(x,top-22),'10 V',28,cs.GOLD,True,'mm')
        cs.resistor(d2,x,top,120,'RD=5 kΩ' if fet else 'RC=5 kΩ')
        cs.wire(d2,[(x,455),(x,470)])
        if fet:
            # VG de continua por fuente ideal, terminal B=G.
            cs.wire(d2,[(300,530),(540,530)])
            cs.wire(d2,[(300,530),(300,560)])
            d2.ellipse((271,560,329,618),outline=cs.FG,width=3)
            cs.text(d2,(300,572),"+",22,cs.FG,True,"mm");cs.text(d2,(300,607),"−",22,cs.FG,True,"mm")
            cs.wire(d2,[(300,618),(300,665)]);cs.ground(d2,300,665)
            cs.line(d2,(540,490),(540,570),cs.FG,4)
            cs.line(d2,(590,490),(590,570),cs.FG,5)
            cs.wire(d2,[(590,490),(x,470)])
            cs.wire(d2,[(590,570),(x,600)])
            # Cuerpo unido a fuente; flecha de cuerpo p hacia canal n.
            cs.arrow(d2,(635,530),(590,530),cs.FG,3,8)
            cs.wire(d2,[(635,530),(x,530),(x,600)]);cs.node(d2,x,600)
            cs.text(d2,(310,488),'VG=1,2 V',28,cs.TEAL,True)
            cs.text(d2,(540,470),'G',25,cs.GOLD)
            cs.text(d2,(x+30,470),'D',25,cs.GOLD)
            cs.text(d2,(x+30,600),'S',25,cs.GOLD)
        else:
            cs.resistor(d2,b,top,195,'RB=930 kΩ',side=-1)
            cs.wire(d2,[(b,530),(545,530)])
            cs.line(d2,(545,470),(545,590),cs.FG,5)
            cs.wire(d2,[(545,500),(x,470)])
            cs.arrow(d2,(545,560),(x,600),cs.FG,4,15)
            cs.text(d2,(510,500),'B',25,cs.GOLD)
            cs.text(d2,(x+30,470),'C',25,cs.GOLD)
            cs.text(d2,(x+30,600),'E',25,cs.GOLD)
        cs.wire(d2,[(x,600),(x,665)]);cs.ground(d2,x,665)
        cs.text(d2,(80,708),'Acoples abiertos; entrada de CA anulada.',27,cs.FG)
    if i==1:
        for j,(a,b) in enumerate([('1. Continua','Abrir capacitores y hallar Q'),('2. Alterna','Anular fuentes DC y linealizar'),('3. Configuración','Identificar entrada, salida y común'),('4. Parámetros','Av, Ai, Zi, Zo')]):
            y=500+j*220
            d.rounded_rectangle((80,y,940,y+180),radius=22,fill='#0b2b3c',outline=CYAN if j<=int(4*u)-1 else '#285264',width=3)
            label(y+25,a,CYAN);label(y+90,b,WHITE,34)
    elif i==2:
        diagram(dc,490)
        label(1010,'VOV = 0,5 V; VDSQ = 5 V' if fet else 'IBQ = 10 μA; ICQ = 1 mA',AMBER)
        label(1135,'Saturación: VDSQ ≥ VOV' if fet else 'VCEQ = 5 V; región activa',CYAN)
        label(1260,'Modelo DC: λ = 0' if fet else 'Modelo DC: β = 100, VBE = 0,7 V',WHITE,34)
    elif i==3:
        diagram(lambda dd:cs.pi(dd,fet),490)
        if fet:
            label(1010,'Norton: gm·vgs en paralelo con rd',CYAN)
            label(1130,'Thévenin en drenador común:',AMBER)
            label(1250,'vTH = μ·vgd/(μ+1); RTH = rd/(μ+1)',WHITE,34)
        else:
            diagram(cs.hdiagram,965)
            label(1434,'hie ≈ rπ; hfe ≈ β · si hre = hoe = 0',AMBER,32)
            # h schematic bottom within crop; formula panel provides pi and T parameters.
    else:
        typ={4:('in','out','gnd'),5:('gnd','out','in'),6:('in','gnd','out')}[i]
        diagram(lambda dd:cs.top(dd,fet,typ),490)
        label(1005,("R′S = RS || RL" if i==6 and fet else "R′E = RE || RL" if i==6 else "R′D = RD || RL" if fet else "R′C = RC || RL") + "; ro, rd → ∞",AMBER,35)
        if i==6 and not fet: label(1110,'Zo ≈ RE || [re + (RB || Rg)/(β+1)]',WHITE,33)
        else:label(1110,'Ai = Av·Zi/RL (carga resistiva)',WHITE,33)
        label(1240,'Zo: retirar RL, anular entrada, fuente de prueba',CYAN,34)
    return im
