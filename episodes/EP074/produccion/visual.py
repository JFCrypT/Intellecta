"""Preproducción ciclo 02; no audio, ni producción/publicación. Render reproducible.
INTELLECTA_FONT_DIR=repo/build/fuentes repo/build/venv/bin/python prioritarios/ciclo02/render.py
"""
from pathlib import Path
import sys, json, math, hashlib, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
os.environ.setdefault('INTELLECTA_FONT_DIR',str(ROOT/'build/fuentes'))
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,draw_text,content_pixel_change
from cheatsheets import style as cs
def txt(d,xy,s,size=38,col=WHITE,b=False,anchor='lt'):
    d.text(xy,s,font=font(size,b),fill=col,anchor=anchor)
def mid(d,y,s,size=38,col=WHITE,b=False): txt(d,(512,y),s,size,col,b,'mt')
def box(d,r,accent=GRID,fill=PANEL): d.rounded_rectangle(r,18,fill=fill,outline=accent,width=3)
def arrow(d,p,q,col=CYAN,w=5):
    d.line([p,q],fill=col,width=w);a=math.atan2(q[1]-p[1],q[0]-p[0]);h=17
    d.polygon([q,(q[0]-h*math.cos(a-.5),q[1]-h*math.sin(a-.5)),(q[0]-h*math.cos(a+.5),q[1]-h*math.sin(a+.5))],fill=col)
def multiline(d,s,r,size=34,col=WHITE,b=False):
    draw_text(d,s,r,size,24,b,col,5,'center')
def flow(d,items,u=1):
    start=540;step=min(185,830//len(items))
    for i,(a,b) in enumerate(items):
        y=start+i*step
        box(d,(150,y,870,y+step-35),CYAN if i<int(math.ceil(u*len(items))) else GRID)
        mid(d,y+16,a,38,CYAN,True);mid(d,y+65,b,29,MUTED)
        if i<len(items)-1:arrow(d,(510,y+step-33),(510,y+step-5),AMBER)
def code(d,ls,title,y=530,sz=31):
    box(d,(92,y,932,y+73+len(ls)*(sz+11)),CYAN)
    txt(d,(118,y+18),title,26,CYAN,True)
    ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',sz)
    for i,l in enumerate(ls):
        assert ff.getlength(l)<790, l
        d.text((120,y+58+i*(sz+11)),l,font=ff,fill=WHITE)
def frame(ep,i,u=1):
    topic,rs=D[ep];a,b,c,e,k,voice=rs[i-1]
    return compose(art(k,u),topic,dict(title=a,definition=b,formula=c or '',application=e),i,len(rs),ep,u)
def plate(cid,i):
    title,subtitle,rows,end=CS[cid][i-1];im,d=cs.page(cid,title,subtitle,i,len(CS[cid]),'SISTEMAS EMBEBIDOS')
    for j,(a,b,c) in enumerate(rows):
        y=260+j*260;cs.box(d,(60,y,1020,y+235),a)
        if b:place_formula(im,b,(90,y+66,990,y+142))
        else:cs.wrapped(d,(90,y+75),c,900,31,cs.FG)
        if b: assert cs.wrapped(d,(90,y+155),c,900,26,cs.MUTED)<y+238
    assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
    return im
D={
'EP073':('MICROCONTROLADOR VS. SBC',[
('¿Qué hay dentro de un equipo?','Un sistema embebido ejecuta una función concreta dentro de otro equipo.',None,'Elegí la plataforma según tiempo de respuesta, consumo, memoria y periféricos.','intro','Un termómetro digital, un controlador de un motor y un equipo con pantalla pueden usar distintos procesadores. Un sistema embebido se diseña para una función específica. La alimentación suministra energía a los bloques; no es una salida del flujo de datos.'),
('CPU, MCU y SBC','Una MCU integra CPU, memoria y periféricos. Una SBC es una computadora en una placa.',None,'CPU = unidad de procesamiento; MCU = microcontrolador; SBC = computadora de placa única.','arch','La CPU ejecuta las instrucciones. Un microcontrolador integra CPU, memoria y periféricos, como temporizadores y convertidores. Una computadora de placa única reúne un sistema de cómputo y memoria, normalmente capaz de ejecutar un sistema operativo.'),
('Arduino UNO R3','Placa con ATmega328P AVR de 8 bits, reloj de 16 MHz y lógica de 5 V.',None,'14 E/S digitales, 6 entradas analógicas, 32 KB Flash y 2 KB SRAM.','uno','El Arduino UNO R3 utiliza un ATmega trescientos veintiocho P, de ocho bits y dieciséis megahertz. Dispone de catorce pines digitales, seis entradas analógicas, treinta y dos kilobytes de Flash y dos de SRAM.'),
('ESP32 DevKitC','Ejemplo clásico: ESP32-WROOM-32, doble núcleo Xtensa a hasta 240 MHz.',None,'Wi-Fi, Bluetooth, ADC 12 bits nominales, lógica 3,3 V. Módulo clásico: NRND.','esp','El ESP32 DevKitC con módulo WROOM treinta y dos incorpora un ESP32 clásico de dos núcleos, conectividad inalámbrica y periféricos. Sus pines usan lógica de tres coma tres volts. Es el módulo clásico, no recomendado para nuevos diseños. Estos datos no aplican a toda la familia ESP32.'),
('Raspberry Pi 5','SBC: BCM2712, cuatro Cortex-A76 de 64 bits a 2,4 GHz.',None,'Ejecuta Linux; GPIO de 3,3 V. Para medir tensión analógica, agregá un ADC externo.','pi','La Raspberry Pi cinco es una computadora de placa única. Su procesador BCM dos siete uno dos tiene cuatro núcleos Cortex A setenta y seis de sesenta y cuatro bits a dos coma cuatro gigahertz. Ejecuta Linux y ofrece pines digitales, pero no un ADC analógico de usuario en el conector.'),
('¿Cuál elegir?','La arquitectura y los requisitos del proyecto pesan más que comparar solo MHz.',None,'UNO: lazo simple. ESP32: nodo conectado. Pi 5: interfaz gráfica y procesamiento.','choose','Para una práctica de control simple, UNO puede alcanzar. Para un nodo con Wi-Fi, ESP32 es atractivo. Para una interfaz con procesamiento intenso y almacenamiento, Raspberry Pi cinco. No hay un ganador universal y Linux de uso general no garantiza tiempo real estricto.')
]),
'EP074':('PERIFÉRICOS Y FIRMWARE EN MCU',[
('¿Cómo mide una MCU?','Los periféricos conectan el programa con señales del entorno.',None,'UNO R3: potenciómetro 10 kΩ entre 5 V y GND, cursor A0, LED integrado D13.','sense','El potenciómetro de diez kiloohms se conecta entre cinco volts y tierra, con su cursor a A cero. El ADC convierte la tensión en un código; el firmware puede decidir si enciende el LED integrado de D trece. Toda la conexión usa referencia de tierra común.'),
('GPIO: leer y escribir','Una entrada digital interpreta niveles; una salida establece un nivel lógico.',None,'En UNO R3: botón activo bajo con INPUT_PULLUP y salida D13.','gpio','Un GPIO es una entrada o salida de propósito general. Configurá el modo del pin antes de utilizarlo. Una entrada con resistencia pull-up interna queda alta en reposo y baja cuando el botón la une a tierra, mientras D13 gobierna el LED integrado.'),
('ADC: resolución','Un ADC de N bits genera 2^N códigos, de 0 a 2^N - 1.',r'\Delta V=V_{ref}/2^N','UNO R3, N=10, Vref=5 V ideal: 4,883 mV por LSB.','adc','El ADC de diez bits del UNO genera mil veinticuatro códigos. Con referencia ideal de cinco volts, el paso es cinco dividido por mil veinticuatro: cuatro coma ochocientos ochenta y tres milivolts. La primera transición ideal del ATmega se sitúa en medio LSB; la resolución no equivale a exactitud.'),
('Medí A0 con Arduino','Leé el código ADC y estimá V con la referencia usada.',r'\widehat{V}=k\,V_{ref}/1024','Ejemplo ideal: lectura 512 → 2,50 V. Calibrá la referencia real.','adc_code','El potenciómetro se conecta entre cinco volts y tierra, con su cursor a A cero. El programa lee analogRead y multiplica por cinco dividido por mil veinticuatro. Una lectura de quinientos doce corresponde a aproximadamente dos coma cinco volts.'),
('Eventos con interrupciones','Una ISR atiende un evento sin sondear continuamente el pin.',None,'UNO R3: D2/D3. ISR breve; contador volatile de 32 bits, copia atómica. Se desborda.','isr','Una interrupción externa en D dos puede ejecutar una rutina corta en cada flanco descendente. Se incrementa un contador volatile. La rutina no imprime ni espera; el bucle principal copia el contador atómicamente. Es acumulativo, se desborda a dos elevado a treinta y dos, y puede perder flancos si llegan demasiado rápido para atenderlos.'),
('Leer, calcular y actuar','El bucle de firmware organiza adquisición, decisión y salida.',None,'Demo: encender D13 con ADC ≥512; informar pulsos de sensor digital en D2.','loop','En cada vuelta el programa lee, compara su código con quinientos doce, conmuta el LED e informa el contador. Luego hace una pausa de cien milisegundos, además del tiempo de ejecución. Los flancos pueden provenir de un sensor digital limpio con niveles UNO compatibles. Si usás un pulsador mecánico, agregá antirrebote.')
]),
'EP075':('DEL ESQUEMÁTICO A LA PCB',[
('¿Cómo pasa un circuito a PCB?','El esquemático define conexiones; la PCB materializa esas redes en cobre.',None,'Ejemplo didáctico: indicador LED pasivo de 5 V. No se fabricó ni midió una placa.','pcb_start','Un prototipo permite verificar la idea de un circuito. Después se documentan sus conexiones, se eligen encapsulados y se diseña la placa de circuito impreso. Vamos a seguir un ejemplo de un LED alimentado a cinco volts.'),
('Definí las conexiones','J1 alimenta la resistencia R1 y el LED D1 conectados en serie.',r'I=(V_{CC}-V_F)/R','5 V, Vf=2 V supuesto, 330 Ω: I=9,09 mA; PR=27,27 mW. Validá datasheet.','schem','En el esquemático, el pin uno del conector entrega cinco volts a la resistencia de trescientos treinta ohms. La resistencia limita corriente y el LED vuelve a tierra. Con caída supuesta de dos volts, la corriente estimada es nueve coma cero nueve miliamperes y la disipación del resistor, veintisiete coma veintisiete miliwatts. Elegimos el resistor y el LED según sus fichas reales.'),
('Símbolos y footprints','Un símbolo describe función y pines; un footprint define huellas físicas.',None,'Asigná footprints desde esquemático. J1: 2,54 mm; R1 axial; LED THT de 5 mm.','foot','En el esquemático elegimos símbolos. En el editor de esquemáticos, con Assign Footprints, asignamos encapsulados según sus dimensiones reales, paso y polaridad. Revisamos ERC antes de actualizar PCB desde el esquemático.'),
('Ubicá y ruteá la placa','Las conexiones se implementan como pistas y planos de cobre según sus redes.',None,'Ruteo ilustrativo: VCC, unión R1–D1 y GND. Verificá polaridad y distancias.','route','Importamos el esquemático al editor de PCB. Ubicamos el conector, la resistencia y el diodo, definimos el borde de la placa y unimos solamente las redes correspondientes. El ancho de pista y el aislamiento dependen de corriente y capacidad de fabricación.'),
('Comprobaciones ERC y DRC','ERC revisa reglas eléctricas del esquema; DRC, reglas físicas y conectividad de PCB.',None,'No garantizan funcionamiento eléctrico. Contrastá con cálculos y datasheets.','check','Antes de fabricar, corré ERC y DRC. El primero detecta ciertas inconsistencias de conexiones, el segundo distancias, cortocircuitos y conexiones faltantes. Ninguno prueba por sí solo que funcione el circuito.'),
('Exportá archivos de fabricación','Gerber describe las capas; los archivos de perforación describen los agujeros.',None,'KiCad: Plot → Gerber, Generate Drill Files; inspeccioná archivos con GerbView.','export','Cuando el diseño esté validado, generá los Gerber de cobre, máscara, serigrafía y contorno, según las capas necesarias. Generá también los archivos de taladros. Revisá los resultados; fabricar es una etapa posterior y no se da por realizada.')
])}
def art(k,u=1):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if k=='intro':
        mid(d,535,'SEÑALES Y ENERGÍA',39,CYAN,True)
        for i,(a,b) in enumerate([('ENTRADA','Sensor o pulsador'),('PROCESO','Firmware y periféricos'),('SALIDA','LED / pantalla / actuador')]):
            yy=640+i*205;box(d,(105,yy,625,yy+144),CYAN if i<int(math.ceil(u*3)) else GRID)
            txt(d,(365,yy+20),a,36,CYAN,True,'mt');txt(d,(365,yy+80),b,27,WHITE,anchor='mt')
            if i<2:arrow(d,(365,yy+145),(365,yy+200),CYAN,5)
        box(d,(680,790,930,1030),AMBER)
        txt(d,(805,815),'ENERGÍA',33,AMBER,True,'mt');txt(d,(805,860),'Fuente',28,WHITE,anchor='mt')
        txt(d,(805,900),'y regulación',26,WHITE,anchor='mt')
        arrow(d,(680,900),(625,900),AMBER,6)
        mid(d,1370,'Cian: datos / control · Dorado: energía',30,MUTED)

    elif k=='arch':
        mid(d,530,'DOS ARQUITECTURAS',42,CYAN,True)
        for j,(lab,desc,col) in enumerate([('MCU','CPU + memoria + periféricos',CYAN),('SBC','SoC + RAM + almacenamiento + E/S',AMBER)]):
            y=630+j*315;box(d,(100,y,930,y+245),col)
            mid(d,y+12,lab,44,col,True);mid(d,y+70,desc,33,WHITE)
            for i,l in enumerate((['CPU','FLASH','RAM','ADC'] if j==0 else ['SoC','RAM','USB','GPIO'])):
                x=135+i*193;box(d,(x,y+130,x+170,y+203),col if i<int(u*4) else GRID);txt(d,(x+85,y+166),l,30,WHITE,True,'mm')
        mid(d,1340,'No son categorías de velocidad',33,MUTED)
    elif k in ('uno','esp','pi'):
        lab,desc,labels,col={'uno':('ARDUINO UNO R3','ATmega328P',['16 MHz','8 bits','5 V','ADC 10 bits'],CYAN),'esp':('ESP32 DEVKITC','ESP32-WROOM-32',['Hasta 240 MHz','32 bits','3,3 V','ADC 12 bits'],AMBER),'pi':('RASPBERRY PI 5','BCM2712',['2,4 GHz','64 bits','3,3 V GPIO','ADC externo'],CYAN)}[k]
        mid(d,525,lab,42,col,True)
        box(d,(220,630,810,1070),col, '#184c4d')
        for y in range(660,1040,38):
            for x in [240,780]:d.ellipse((x-7,y-7,x+7,y+7),fill=AMBER)
        box(d,(375,760,660,920),WHITE,'#061722');txt(d,(517,840),desc,27,WHITE,True,'mm')
        box(d,(270,660,375,730),MUTED,'#889da5')
        if k=='esp':box(d,(375,660,660,735),AMBER,'#b4ae82')
        if k=='pi':
            for x in [685,745]:box(d,(x,750,x+42,840),MUTED,'#afc0c4')
        for i,l in enumerate(labels):
            x=112+(i%2)*415;y=1120+(i//2)*110
            box(d,(x,y,x+385,y+85),col if i<int(u*4) else GRID);txt(d,(x+192,y+42),l,30,WHITE,True,'mm')
        mid(d,1380,'NRND: no recomendado para diseños nuevos' if k=='esp' else 'Esquema conceptual de la placa',28 if k=='esp' else 29,MUTED)
    elif k=='choose':
        for j,(a,b,c) in enumerate([('UNO R3','Lazo sencillo','Sensor → MCU → LED'),('ESP32','Nodo conectado','Sensor → MCU → Wi-Fi'),('PI 5','Interfaz y cómputo','Datos → Linux → pantalla')]):
            y=560+j*260;box(d,(100,y,924,y+210),CYAN if j<int(u*3) else GRID);mid(d,y+18,a,43,CYAN,True);mid(d,y+75,b,35,WHITE);mid(d,y+125,c,31,MUTED)
    elif k=='sense':
        mid(d,530,'MEDICIÓN ANALÓGICA Y SALIDA DIGITAL',33,CYAN,True)
        # Potenciometro conectado entre +5V y GND. Cursor hacia A0.
        box(d,(470,650,925,1120),CYAN)
        txt(d,(697,680),'ARDUINO UNO R3',34,CYAN,True,'mt')
        txt(d,(697,760),'A0 → ADC',31,WHITE,True,'mt')
        txt(d,(697,830),'Firmware',31,WHITE,anchor='mt')
        arrow(d,(697,870),(697,925),CYAN)
        box(d,(530,930,865,1040),GRID)
        txt(d,(697,968),'D13 · LED integrado',27,AMBER,True,'mt')
        x=240;txt(d,(x,630),'+5 V nominal',32,AMBER,True,'mt')
        d.line((x,670,x,755),fill=AMBER,width=5)
        d.rectangle((210,755,270,955),outline=WHITE,width=5)
        txt(d,(135,805),'10 kΩ',29,WHITE,True,'mt')
        d.line((x,955,x,1190),fill=MUTED,width=5)
        d.line((210,1190,270,1190),fill=MUTED,width=5);d.line((220,1210,260,1210),fill=MUTED,width=4);d.line((230,1230,250,1230),fill=MUTED,width=3)
        arrow(d,(370,855),(270,855),CYAN,5);d.line((370,855,405,855,405,760,470,760),fill=CYAN,width=5)
        txt(d,(375,815),'cursor',25,WHITE,anchor='mt')
        d.line((240,1145,697,1145,697,1120),fill=MUTED,width=5)
        mid(d,1320,'GND común · 0 a 5 V nominal en A0',31,MUTED)

    elif k=='gpio':
        mid(d,530,'ENTRADA ACTIVA BAJA',42,CYAN,True)
        # exact conceptual pull-up schematic
        x=340;d.line((x,640,x,690),fill=AMBER,width=5);txt(d,(x,605),'5 V',33,AMBER,True,'mt')
        d.rectangle((310,690,370,820),outline=WHITE,width=5);txt(d,(405,750),'Pull-up interna',32,WHITE)
        d.line((x,820,x,985),fill=CYAN,width=5);d.line((x,885,650,885),fill=CYAN,width=5);box(d,(650,830,915,940),CYAN);txt(d,(780,885),'D2 / INPUT',28,WHITE,True,'mm')
        d.ellipse((330,980,350,1000),fill=WHITE);d.ellipse((330,1100,350,1120),fill=WHITE);d.line((340,995,400 if u<.7 else 340,1090),fill=AMBER,width=7)
        d.line((340,1120,340,1190),fill=MUTED,width=5);d.line((295,1190,385,1190),fill=MUTED,width=5);d.line((310,1210,370,1210),fill=MUTED,width=4);d.line((325,1230,355,1230),fill=MUTED,width=3)
        mid(d,1300,'Abierto = HIGH  |  Cerrado = LOW',32,WHITE,True)
    elif k=='adc':
        mid(d,530,'CUANTIZACIÓN IDEAL',42,CYAN,True)
        x0,y0,w,h=160,1160,700,500
        arrow(d,(x0,y0),(x0+w+28,y0),WHITE);arrow(d,(x0,y0),(x0,y0-h-40),WHITE)
        # Ideal ADC transitions occur at (k+0.5) LSB; saturates at top code.
        for t in range(8):
            xx=x0+w*max(0,t-.5)/8;xe=x0+w*(8 if t==7 else t+.5)/8;yy=y0-h*t/8
            d.line((xx,yy,xe,yy),fill=CYAN if t<int(u*8) else GRID,width=7)
            if t<7:d.line((xe,yy,xe,yy-h/8),fill=GRID,width=4)
        txt(d,(x0-10,y0+20),'0 V',28,MUTED,anchor='lt');txt(d,(x0+w,y0+20),'Vref',28,MUTED,anchor='mt')
        txt(d,(x0-14,y0-h),'código',29,WHITE,anchor='rb')
        mid(d,1280,'N=10 → 1024 niveles',37,AMBER,True);mid(d,1350,'3 bits: primer cambio a 0,5 LSB',30,MUTED)
    elif k=='adc_code':
        code(d,['void setup() {','  Serial.begin(9600);','}','void loop() {','  int k = analogRead(A0);','  float v = k * 5.0 / 1024;','  Serial.println(v, 3);','  delay(100);','}'],'Arduino UNO R3 / ejemplo',560,33)
        mid(d,1120,'A0: cursor del potenciómetro',33,CYAN,True);mid(d,1190,'k=512  →  2,500 V ideal',37,AMBER,True)
    elif k=='isr':
        code(d,['volatile uint32_t pulsos=0;','void cuenta() { pulsos++; }','void setup() {','  pinMode(2, INPUT_PULLUP);','  pinMode(13, OUTPUT);','  Serial.begin(9600);','  attachInterrupt(','    digitalPinToInterrupt(2),','    cuenta, FALLING);','}'],'Fragmento: ISR + inicio',525,30)
        # waveform
        y=1100;x=150;pts=[(x,y),(x+100,y),(x+100,y+60),(x+240,y+60),(x+240,y),(x+370,y),(x+370,y+60),(x+600,y+60)]
        d.line(pts,fill=CYAN,width=6);arrow(d,(x+100,y-55),(x+100,y-3),AMBER);arrow(d,(x+370,y-55),(x+370,y-3),AMBER)
        mid(d,1230,'Contar flancos descendentes',33,AMBER,True);mid(d,1300,'Sensor limpio; si hay exceso de flancos, se pierden',27,MUTED)
    elif k=='loop':
        code(d,['void loop() {','  int k = analogRead(A0);','  digitalWrite(13,k>=512);','  noInterrupts();','  uint32_t n = pulsos;','  interrupts();','  Serial.println(n);','  delay(100);','}'],'Continuación (setup + Serial)',535,33)
        mid(d,1110,'k<512: apagado   |   k≥512: encendido',29,CYAN,True)
        for i,col in enumerate([GRID,AMBER]):
            d.ellipse((310+i*310,1180,410+i*310,1280),fill=col,outline=WHITE,width=3)
        mid(d,1350,'100 ms de pausa; no período exacto',29,MUTED)
    elif k=='pcb_start':
        flow(d,[('ESQUEMÁTICO','Redes y símbolos'),('FOOTPRINTS','Huellas físicas'),('PCB','Ubicación y cobre'),('QA','ERC / DRC / salida')],u)
    elif k=='schem':
        mid(d,530,'INDICADOR LED · 5 V',42,CYAN,True)
        x=650;box(d,(120,670,275,1030),AMBER)
        txt(d,(197,690),'J1',35,AMBER,True,'mt')
        for yy,lab in [(765,'1'),(965,'2')]:
            txt(d,(160,yy),lab,30,WHITE,True,'mm');d.rectangle((235,yy-10,255,yy+10),outline=WHITE,width=4)
            d.line((255,yy,315,yy),fill=CYAN,width=5)
        txt(d,(325,650),'1: +5 V',30,AMBER,True,'lt')
        txt(d,(325,1090),'2: GND',30,MUTED,True,'lt')
        d.line((315,765,315,700,x,700,x,750),fill=CYAN,width=5)
        d.rectangle((620,750,680,870),outline=WHITE,width=5);txt(d,(710,790),'R1 330 Ω',31,WHITE,True)
        d.line((x,870,x,925),fill=CYAN,width=5)
        d.polygon([(600,925),(700,925),(650,1000)],fill=AMBER);d.line((600,1005,700,1005),fill=AMBER,width=6)
        for j in range(2):arrow(d,(705+j*30,950-j*30),(765+j*30,895-j*30),AMBER)
        txt(d,(565,918),'A',29,WHITE,True);txt(d,(565,1003),'K',29,WHITE,True);txt(d,(715,1045),'D1',31,WHITE,True)
        d.line((x,1005,x,1120,315,1120,315,965),fill=CYAN,width=5)
        d.line((315,1120,315,1170),fill=MUTED,width=5);d.line((270,1170,360,1170),fill=MUTED,width=5);d.line((285,1190,345,1190),fill=MUTED,width=4);d.line((300,1210,330,1210),fill=MUTED,width=3)
        mid(d,1300,'R y LED en serie · A / K: polaridad',30,MUTED)
    elif k=='foot':
        mid(d,530,'SÍMBOLO → FOOTPRINT',42,CYAN,True)
        for j,(lab,a,b) in enumerate([('J1','Conector 2 pines','Paso 2,54 mm'),('R1','Resistencia axial','Paso según cuerpo'),('D1','LED THT 5 mm','Ánodo y cátodo')]):
            y=630+j*270;box(d,(130,y,900,y+218),CYAN if j<int(3*u) else GRID)
            txt(d,(165,y+20),lab,40,AMBER,True);txt(d,(255,y+30),a,35,WHITE,True);txt(d,(255,y+82),b,27,MUTED)
            d.ellipse((705,y+145,735,y+175),fill=AMBER);d.ellipse((805,y+145,835,y+175),fill=AMBER);d.line((720,y+160,820,y+160),fill=GRID,width=4)
        mid(d,1460,'KiCad: Esquemático → Assign Footprints',25,MUTED)
    elif k=='route':
        mid(d,530,'PCB CONCEPTUAL · CAPA SUPERIOR',36,CYAN,True)
        box(d,(130,625,900,1290),AMBER,'#205853')
        pads={'J1.1':(225,830),'J1.2':(225,1055),'R1.1':(400,830),'R1.2':(650,830),'D1.A':(750,960),'D1.K':(750,1070)}
        traces=[[(225,830),(400,830)],[(650,830),(750,930),(750,960)],[(750,1070),(630,1175),(345,1175),(225,1055)]]
        for j,tr in enumerate(traces):d.line(tr,fill=AMBER if j<int(3*u) else GRID,width=15,joint='curve')
        for p in pads.values():
            x,y=p;d.ellipse((x-22,y-22,x+22,y+22),fill=AMBER,outline=WHITE,width=2);d.ellipse((x-8,y-8,x+8,y+8),fill=BG)
        box(d,(180,775,270,1110),WHITE,'#193f3d');box(d,(390,790,660,870),WHITE,'#193f3d')
        # redraw pads/copper on top to preserve geometry
        for p in pads.values():
            x,y=p;d.ellipse((x-22,y-22,x+22,y+22),fill=AMBER,outline=WHITE,width=2);d.ellipse((x-8,y-8,x+8,y+8),fill=BG)
        txt(d,(225,730),'J1',30,WHITE,True,'mt');txt(d,(525,730),'R1',32,WHITE,True,'mt');txt(d,(750,900),'D1',32,WHITE,True,'mt')
        for xy,l in [((225,865),'1'),((225,1090),'2'),((400,866),'1'),((650,866),'2'),((790,950),'A'),((790,1060),'K')]:txt(d,xy,l,23,WHITE,True,'mt')
        txt(d,(313,790),'VCC',23,WHITE,True,'mt');txt(d,(755,845),'R1–D1',22,WHITE,True,'mt');txt(d,(490,1210),'GND',23,WHITE,True,'mt')
        mid(d,1360,'Ilustración: no archivo de fabricación',30,MUTED)
    elif k=='check':
        for i,(a,b,c) in enumerate([('ERC','Esquemático','Conexiones / pines / alimentación'),('DRC','PCB','Separación / pistas / redes'),('VERIFICACIÓN','Circuito','Corriente, tensión y polaridad')]):
            y=550+i*265;box(d,(100,y,926,y+220),CYAN if i<int(3*u) else GRID)
            mid(d,y+22,a,45,CYAN,True);mid(d,y+90,b,35,WHITE);mid(d,y+145,c,30,MUTED)
    elif k=='export':
        flow(d,[('PLOT','Gerber por capa'),('DRILL','Archivos de perforación'),('GERBVIEW','Inspección de las salidas'),('FABRICACIÓN','Etapa posterior')],u)
    else:raise ValueError(k)
    return im
CS={'CS028':[
('MCU frente a SBC','01 / Plataformas educativas',[
('UNO R3',None,'ATmega328P, AVR 8 bits, 16 MHz, lógica 5 V. 32 KB Flash; 2 KB SRAM; 10 bits ADC.'),
('ESP32 DEVKITC',None,'WROOM-32 (clásico, NRND), Xtensa 32 bits doble núcleo hasta 240 MHz; 3,3 V; ADC 12 bits nominales.'),
('RASPBERRY PI 5',None,'BCM2712, Cortex-A76 64 bits, 4 núcleos a 2,4 GHz; Linux, GPIO 3,3 V; ADC externo.')],'NRND: no recomendado para diseños nuevos. No conectar 5 V a GPIO de 3,3 V.'),
('Conversión analógica','02 / ADC ideal',[
('CANTIDAD DE CÓDIGOS',r'M=2^N,\quad k=0,\ldots,M-1','N es la resolución nominal en bits; M es la cantidad de niveles.'),
('PASO DE CUANTIZACIÓN',r'\Delta V=V_{ref}/2^N','N=10, Vref=5 V ideal → 4,883 mV por LSB.'),
('ESTIMACIÓN DE TENSIÓN',r'\widehat V=k\,\Delta V','k=512 → 2,5 V; referencia real y errores afectan exactitud.')],'ESP32: atenuación, calibración y no linealidad condicionan rango y exactitud; consultá el datasheet.'),
('GPIO e interrupciones','03 / Firmware',[
('ENTRADA',None,'pinMode(2, INPUT_PULLUP); abierto HIGH, cerrado LOW. Los niveles deben ser compatibles con la placa.'),
('SALIDA',None,'pinMode(13, OUTPUT); digitalWrite(13, HIGH); en UNO R3 controla LED integrado.'),
('INTERRUPCIÓN',None,'attachInterrupt(digitalPinToInterrupt(2), cuenta, FALLING). ISR corta; volatile y acceso atómico al contador.')],'Un pulsador mecánico puede rebotar; no interpretar cada flanco como un evento independiente.'),
('Flujo de diseño PCB','04 / KiCad',[
('ESQUEMÁTICO',None,'Conexiones, símbolos, valores, polaridad y ERC. Asigná footprints de los componentes reales.'),
('PCB',None,'Actualizar desde esquemático. Contorno, ubicación, cobre, pistas, separación y DRC.'),
('SALIDAS',None,'Gerber por capa y archivos de taladros. Inspeccioná en GerbView antes de fabricar.')],'ERC/DRC no sustituyen simulación, cálculos, inspección y prueba de funcionamiento.')
]}
