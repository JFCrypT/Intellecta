"""Propuesta visual EP046 v1.1 TinyML, no producción final.
Ejecutar con el repositorio Intellecta accesible por INTELLECTA_REPO.
"""
from pathlib import Path
import sys,os,math,json,hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(os.environ.get('INTELLECTA_REPO','repo')).resolve()
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import compose,font,place_formula,draw_text,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
from ejemplo import X,y,w,a,x,s_x,s_w,q_x,q_w,acc,z,zq,sigmoid
OUT=Path(__file__).parent
S=[
dict(title='¿IA sin Internet en un ESP32?',definition='TinyML lleva la inferencia de modelos pequeños a microcontroladores.',formula='',application='Ejemplo: clasificar una ventana de gesto ya segmentada en X o Y usando una IMU externa.',voice='¿Puede un ESP32 detectar un gesto sin conectarse a Internet? TinyML ejecuta modelos entrenados directamente en microcontroladores. En este ejemplo didáctico, una ventana de gesto ya segmentada llega desde una unidad inercial externa al ESP treinta y dos S tres. Solo clasificamos el eje predominante X o Y.'), 
dict(title='Del gesto a los números',definition='Restamos la media y usamos el valor RMS de cada eje, normalizado por g₀.',formula=r'x_j=\frac{1}{g_0}\sqrt{\frac{1}{N}\sum_{k=1}^{N}(a_{j,k}-\bar a_j)^2}',application='Datos sintéticos: x=(0,813; 0,237). Ventana ya segmentada; no identifica reposo.',voice='Para distinguir el eje predominante calculamos el valor eficaz de la aceleración de cada eje después de retirar su media y normalizamos por la gravedad estándar. Con cuatro muestras sintéticas de una ventana ya delimitada obtenemos cero coma ochocientos trece y cero coma doscientos treinta y siete. No intentamos distinguir reposo ni otros gestos.'), 
dict(title='Entrenar fuera del dispositivo',definition='Una neurona logística aprende a separar dos clases con muestras etiquetadas.',formula=r'p_X=\sigma(\mathbf{w}^{\mathsf{T}}\mathbf{x}),\quad \sigma(z)=\frac{1}{1+e^{-z}}',application='8 ejemplos separables; 1.000 pasos de gradiente. No implica un óptimo finito.',voice='El entrenamiento ocurre en una computadora. Usamos ocho muestras sintéticas y una neurona logística sin sesgo. Con mil iteraciones de descenso por gradiente aprendemos los pesos. La línea divisoria separa ambas clases. En datos separables sin regularización estos pasos no representan un óptimo finito.'), 
dict(title='Cuantizar a enteros INT8',definition='Representamos pesos y entradas mediante enteros y escalas positivas.',formula=r'q=\operatorname{clip}(\operatorname{round}(r/s),-127,127)',application='Caso simétrico didáctico con punto cero igual a 0. Pesos: 8 bytes FP32 frente a 2 en INT8.',voice='Para desplegar el modelo cuantizamos pesos y entradas con escalas positivas. En este caso simétrico el punto cero vale cero. Los dos pesos ocupan ocho bytes en flotante de treinta y dos bits y dos bytes en enteros de ocho bits. Las escalas también ocupan memoria.'), 
dict(title='Inferencia entera en la MCU',definition='Los productos INT8 se acumulan en INT32; el signo decide la clase.',formula=r'A=\sum_i q_{w,i}q_{x,i}=127\cdot81-127\cdot24=7239',application='Logit reconstruido: s_w·s_x·A ≈ 3,559. Con umbral 0 corresponde a X.',voice='Multiplicamos los pesos enteros por las entradas enteras y acumulamos en treinta y dos bits. El resultado es siete mil doscientos treinta y nueve. Como las escalas son positivas y el sesgo cero, basta el signo del acumulador para elegir el eje X.'), 
dict(title='Lo programamos en C++',definition='El núcleo de clasificación usa dos multiplicaciones, resta y comparación.',formula=r'A\geq 0\Rightarrow X,\quad A<0\Rightarrow Y',application='Entrada ya cuantizada. Núcleo probado en CPU con 65.025 combinaciones; no firmware probado en placa.',voice='Este fragmento de C más más implementa la inferencia para las características ya cuantizadas. No hace falta ejecutar la sigmoide para decidir entre las dos clases. El núcleo fue comprobado en la computadora, no en una placa física.'), 
dict(title='¿Qué cambia al cuantizar?',definition='Comparamos un ejemplo no incluido en las ocho muestras de entrenamiento.',formula=r'z_{\mathrm{FP32}}\approx3{,}597,\quad z_{\mathrm{INT8}}\approx3{,}559',application='Ambos clasifican X. Cerca del umbral puede cambiar la clase. Sin validación real en placa.',voice='En la muestra no usada para entrenar, la puntuación sigmoide pasa de noventa y siete coma treinta y dos a noventa y siete coma veintitrés por ciento. Ambos predicen X. Cerca del umbral puede cambiar la clase. Es una demostración matemática, no una medición de exactitud, consumo o latencia en placa.') 
]
def txt(d,x,y,t,sz=36,c=WHITE,b=False,anchor='lt'):
    d.text((x,y),t,font=font(sz,b),fill=c,anchor=anchor)
def cent(d,y,t,sz=36,c=WHITE,b=False):
    txt(d,512,y,t,sz,c,b,'mt')
def box(d,rect,col=GRID,fill=PANEL):
    d.rounded_rectangle(rect,20,fill=fill,outline=col,width=4)
def arrow(d,p,q,c=CYAN,w=6):
    d.line([p,q],fill=c,width=w)
    th=math.atan2(q[1]-p[1],q[0]-p[0]); h=19
    d.polygon([q,(q[0]-h*math.cos(th-.5),q[1]-h*math.sin(th-.5)),(q[0]-h*math.cos(th+.5),q[1]-h*math.sin(th+.5))],fill=c)
def lines(d,t,r,sz=32,c=WHITE,b=False):
    return draw_text(d,t,r,sz,26,b,c,3,'center')
def code(d,ls,y=580,sz=32,title=''):
    box(d,(90,y,934,y+85+len(ls)*(sz+14)),CYAN)
    txt(d,116,y+20,title,28,CYAN,True)
    mono=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',sz)
    for ix,l in enumerate(ls):
        assert mono.getlength(l)<785,l
        d.text((116,y+60+ix*(sz+14)),l,font=mono,fill=WHITE)
def art(i):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if i==1:
        cent(d,535,'SENSOR → INFERENCIA → ACCIÓN',36,CYAN,True)
        # IMU (schematic), axes and MCU PCB as conceptual component
        box(d,(115,620,424,935),CYAN,'#103d40')
        box(d,(205,700,333,820),WHITE,'#081921');txt(d,269,760,'IMU',35,WHITE,True,'mm')
        for k in range(5):
            yy=690+k*35;d.rectangle((180,yy,204,yy+9),fill=AMBER);d.rectangle((335,yy,359,yy+9),fill=AMBER)
        arrow(d,(190,858),(360,858),CYAN);arrow(d,(190,858),(190,680),AMBER)
        txt(d,368,838,'X',30,CYAN,True);txt(d,160,647,'Y',30,AMBER,True)
        txt(d,269,900,'IMU externa',27,WHITE,True,'mm')
        arrow(d,(431,778),(552,778),WHITE);txt(d,494,723,'I²C',30,MUTED,True,'mt')
        box(d,(555,620,885,935),CYAN,'#125447')
        box(d,(630,690,810,840),WHITE,'#0a2734')
        txt(d,720,746,'ESP32-S3',29,WHITE,True,'mm')
        txt(d,720,788,'TinyML',29,CYAN,True,'mm')
        for k in range(7):
            yy=660+k*36;d.ellipse((573,yy,592,yy+19),fill=AMBER);d.ellipse((848,yy,867,yy+19),fill=AMBER)
        arrow(d,(720,935),(720,1015))
        box(d,(545,1020,886,1160),CYAN)
        txt(d,715,1045,'GESTO X',42,CYAN,True,'mt');txt(d,715,1100,'LED / salida',30,WHITE,anchor='mt')
        # local offline
        box(d,(117,1020,425,1160),GRID)
        txt(d,270,1045,'NUBE',35,MUTED,True,'mt')
        d.line((165,1117,377,1051),fill=AMBER,width=8)
        txt(d,269,1130,'no requerida',25,MUTED,anchor='mt')
        cent(d,1240,'El modelo entrenado vive en la MCU.',34,WHITE,True)
        cent(d,1300,'Esquema conceptual · sin medición física',28,MUTED)
    elif i==2:
        cent(d,540,'VENTANA ILUSTRATIVA · 4 MUESTRAS',35,CYAN,True)
        for j,(co,amp,lab) in enumerate([(CYAN,.813,'a_x / g_0'),(AMBER,.237,'a_y / g_0')]):
            top=640+j*320; base=top+120
            box(d,(100,top-30,923,top+270),GRID)
            txt(d,225,top-10,lab,33,co,True)
            d.line((175,base,861,base),fill=GRID,width=4)
            coords=[(245+k*174,base-v*96) for k,v in enumerate(a[:,j])]
            d.line(coords,fill=co,width=5)
            for k,(xx,yy) in enumerate(coords):
                d.ellipse((xx-8,yy-8,xx+8,yy+8),fill=co)
                txt(d,xx,top+244,str(k+1),24,MUTED,anchor='mt')
            txt(d,889,top+15,f'RMS {amp:.3f}'.replace('.',','),30,co,True,'rt')
            txt(d,150,base-96,'+1',24,MUTED,anchor='rm');txt(d,150,base+96,'−1',24,MUTED,anchor='rm')
        place_formula(im,r'g_0=9{,}80665\,\mathrm{m/s^2}',(125,1310,900,1375))
        cent(d,1400,'RMS no distingue el signo del movimiento.',30,AMBER,True)
    elif i==3:
        cent(d,540,'ENTRENAMIENTO SINTÉTICO · PYTHON',34,CYAN,True)
        x0,y0=215,1150; width=525
        arrow(d,(x0,y0),(x0+width+40,y0),WHITE);arrow(d,(x0,y0),(x0,y0-width-40),WHITE)
        for k in range(1,5):
            q=k/4;xx=x0+width*q;yy=y0-width*q
            d.line((xx,y0,xx,y0-width),fill=GRID,width=2);d.line((x0,yy,x0+width,yy),fill=GRID,width=2)
        d.line((x0,y0,x0+width,y0-width),fill=MUTED,width=4)
        for point,lab in zip(X,y):
            px=x0+width*point[0];py=y0-width*point[1];co=CYAN if lab==1 else AMBER
            d.ellipse((px-13,py-13,px+13,py+13),fill=co,outline=WHITE,width=2)
        txt(d,850,1200,'x_1 (RMS X)',27,CYAN,True,'rt')
        txt(d,244,600,'x_2 (RMS Y)',27,AMBER,True,'lt')
        txt(d,292,698,'Clase Y (0)',32,AMBER,True);txt(d,550,1026,'Clase X (1)',30,CYAN,True)
        txt(d,207,1168,'0',26,MUTED,anchor='rt')
        txt(d,740,1168,'1',26,MUTED,anchor='mt');txt(d,200,625,'1',26,MUTED,anchor='rm')
        cent(d,1250,'w ≈ (6,2447; −6,2447)',36,WHITE,True)
        place_formula(im,r'\mathbf{w}\leftarrow\mathbf{w}-\eta\mathbf{X}^{\mathsf{T}}(\mathbf{p}-\mathbf{y})/8',(110,1300,915,1365))
        cent(d,1380,'η = 0,2  |  b = 0',28,MUTED)
    elif i==4:
        cent(d,540,'CUANTIZACIÓN SIMÉTRICA DEL MODELO',34,CYAN,True)
        for j,(lab,src,dst,scale) in enumerate([('ENTRADAS','[ 0,813   0,237 ]','[ 81   24 ]','s_x = 0,01'),('PESOS','[ 6,2447  −6,2447 ]','[ 127   −127 ]','s_w ≈ 0,04917065')]):
            top=625+j*355
            box(d,(110,top,914,top+310),CYAN if j==0 else AMBER)
            txt(d,140,top+19,lab,30,CYAN if j==0 else AMBER,True)
            cent(d,top+80,src,38,WHITE,True)
            arrow(d,(512,top+130),(512,top+179),AMBER)
            cent(d,top+188,dst,42,CYAN,True)
            cent(d,top+250,scale,33,MUTED)
        cent(d,1350,'Escalas: metadatos adicionales',31,AMBER,True)
    elif i==5:
        cent(d,540,'PRODUCTO ESCALAR CUANTIZADO',36,CYAN,True)
        for j,(lab,aa,bb,prod,col) in enumerate([('EJE X','127','81','10287',CYAN),('EJE Y','−127','24','−3048',AMBER)]):
            top=635+j*225;box(d,(110,top,914,top+190),col)
            txt(d,140,top+22,lab,31,col,True)
            txt(d,212,top+100,aa,45,WHITE,True,'mm');txt(d,340,top+100,'×',37,MUTED,True,'mm')
            txt(d,450,top+100,bb,45,WHITE,True,'mm');txt(d,560,top+100,'=',37,MUTED,True,'mm')
            txt(d,741,top+100,prod,43,col,True,'mm')
        arrow(d,(512,1052),(512,1115),AMBER)
        box(d,(170,1120,854,1295),CYAN)
        cent(d,1145,'SUMA · INT32',31,MUTED,True);cent(d,1195,'7239  →  X',52,CYAN,True)
        cent(d,1350,'Sesgo cero · escalas positivas',29,MUTED)
    elif i==6:
        cent(d,540,'C++ · NÚCLEO DE INFERENCIA',36,CYAN,True)
        code(d,['#include <cstdint>','','char clasificar(int8_t x,','                int8_t y) {','  int32_t acc = 127 * int32_t(x)','              - 127 * int32_t(y);',"  return acc >= 0 ? 'X' : 'Y';",'}'],615,29,'Entrada: características cuantizadas')
        box(d,(110,1135,914,1335),GRID)
        cent(d,1160,'clasificar(81, 24) → X',44,CYAN,True)
        cent(d,1225,'clasificar(24, 81) → Y',44,AMBER,True)
        cent(d,1290,'Pruebas host C++17: PASS',30,MUTED)
    elif i==7:
        cent(d,540,'COMPARACIÓN · MISMA MUESTRA SINTÉTICA',33,CYAN,True)
        for j,(lab,zz,pp,col) in enumerate([('FP32',z,sigmoid(z)*100,CYAN),('INT8',zq,sigmoid(zq)*100,AMBER)]):
            top=625+j*300;box(d,(110,top,914,top+270),col)
            txt(d,145,top+24,lab,35,col,True)
            txt(d,880,top+25,f'z ≈ {zz:.3f}'.replace('.',','),32,WHITE,True,'rt')
            txt(d,145,top+85,'Puntuación sigmoide de X',31,MUTED)
            d.rounded_rectangle((145,top+140,880,top+193),12,fill=GRID)
            d.rounded_rectangle((145,top+140,145+int(735*pp/100),top+193),12,fill=col)
            txt(d,512,top+218,f'{pp:.2f} %'.replace('.',','),37,WHITE,True,'mt')
        box(d,(160,1245,864,1350),CYAN)
        cent(d,1270,'MISMA CLASE: X',42,CYAN,True)
        cent(d,1380,'Cerca del umbral: x=(0,501; 0,504)',29,MUTED,True)
        cent(d,1424,'FP32 → Y  |  INT8 [50,50] → X (empate)',28,AMBER)
    return im
if __name__=='__main__':
    reports=[]
    for i,scene in enumerate(S,1):
        im,report=compose(art(i),'TINYML · IA EMBEBIDA',scene,i,len(S),'EP046',1,return_report=True)
        f=OUT/'frames'/f'EP046_TinyML_v1.1_{i:02}.png';im.save(f)
        reports.append(dict(scene=i,file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),report=report))
    (OUT/'storyboard.json').write_text(json.dumps(dict(episode='EP046',version='TinyML-v1.1-propuesta',status='PENDING_VISUAL_APPROVAL',scenes=S,frames=reports),ensure_ascii=False,indent=2)+'\n')
    ims=[Image.open(OUT/'frames'/f['file']).convert('RGB') for f in reports]
    ims[0].save(OUT/'EP046_TinyML_Fotogramas_v1.1.pdf',save_all=True,append_images=ims[1:],resolution=150)
    # Montage for quick overview, plus full-size PDF.
    montage=Image.new('RGB',(4*360,2*640),BG)
    for j,im in enumerate(ims):montage.paste(im.resize((360,640),Image.Resampling.LANCZOS),(j%4*360,j//4*640))
    montage.save(OUT/'EP046_TinyML_Vista_general.png')
    print('Rendered',len(ims),'frames')
