from pathlib import Path
import sys,json,hashlib,math,os
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
os.environ.setdefault('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter')
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'build/cache'))
from PIL import Image,ImageDraw,ImageFont
from src.produccion.revision_didactica import compose,font,place_formula,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER,draw_text
from cheatsheets import style as cs
D={
'EP079':('DISEÑO PARAMÉTRICO CON FREECAD',[
('De una idea a una pieza','En CAD paramétrico, las dimensiones y relaciones editables gobiernan la geometría.',None,'La IA propone código; vos definís, revisás y verificás el diseño.','workflow','Un soporte sencillo se puede diseñar con parámetros que gobiernan su geometría. No todo CAD es paramétrico. Una IA puede sugerir código, pero las restricciones, dimensiones y comprobaciones son responsabilidad del diseñador.'),
('Definí los parámetros','Las dimensiones nominales gobiernan la geometría del modelo.',r'L=40,\ W=30,\ H=10,\ D=8\;\mathrm{mm}','Ejemplo didáctico: bloque con orificio central pasante.','dims','Diseñamos un bloque de cuarenta por treinta por diez milímetros, perforado en su centro con un orificio de ocho milímetros. Podemos modificar esos parámetros y regenerar la pieza.'),
('Código paramétrico en Python','FreeCAD expone herramientas geométricas mediante el módulo Part.',None,'Ejecutá el bloque en la consola Python de FreeCAD o como macro.','code1','El código importa FreeCAD y Part, define las dimensiones y construye un prisma. Después genera un cilindro centrado con radio igual a la mitad del diámetro.'),
('Restá el cilindro al bloque','Una diferencia booleana recorta el sólido que actúa como herramienta.',r'V=LWH-\pi(D/2)^2H','Volumen teórico: 11 497,345 mm³. El agujero es pasante.','cut','La operación cut resta el cilindro del prisma. El volumen analítico del bloque perforado es aproximadamente once mil cuatrocientos noventa y siete coma trescientos cuarenta y cinco milímetros cúbicos.'),
('Verificá antes de exportar','El kernel geométrico comprueba que el sólido sea válido.',None,'Modelo ejecutado en FreeCAD. La comprobación no garantiza que sea imprimible.','code2','Comprobamos que el modelo es válido, contiene un sólido y coincide con el volumen esperado. Finalmente lo mostramos y exportamos a STL, una malla triangular sin unidades explícitas.'),
('Cambiá una medida y regenerá','Un diseño paramétrico permite variar una dimensión sin redibujar la pieza.',r'D:8\rightarrow10\;\mathrm{mm}','V = 11 214,602 mm³. Parámetros en script: reejecutá, verificá y exportá de nuevo.','variant','Si cambiamos el diámetro a diez milímetros y volvemos a ejecutar el código, obtenemos otra pieza con el mismo ancho, largo y alto. Se repite la validación y se exporta de nuevo. Este script tiene parámetros editables en el código: no es un árbol paramétrico persistente que se actualice automáticamente.')
]),
'EP080':('SLICING EN ORCASLICER',[
('¿Cómo entiende una pieza la impresora?','Un slicer convierte el modelo en capas y trayectorias de fabricación.',None,'La malla describe la forma; el G-code da instrucciones al equipo compatible.','pipeline','OrcaSlicer transforma la malla de nuestro bloque en capas y trayectorias de extrusión, de acuerdo con el perfil de impresora, filamento y proceso seleccionado.'),
('Importá y orientá la malla','La orientación afecta soportes, acabado y resistencia entre capas.',None,'Para este bloque con orificio vertical, la base de 40 × 30 mm es una opción simple.','orient','Importamos el STL, comprobamos sus dimensiones en milímetros y orientamos la cara de cuarenta por treinta sobre la cama. El agujero queda vertical y no requiere un techo horizontal sobre él.'),
('Elegí altura de capa','La altura de capa fija la separación vertical nominal de trayectorias.',r'N=H/h=10/0.2=50','50 capas nominales con altura constante, primera capa incluida.','layers','Con una altura total de diez milímetros y capas uniformes de cero coma dos milímetros, resultan cincuenta capas. Si la primera capa es distinta o activamos capas adaptativas, el conteo puede variar.'),
('Paredes y relleno','Las paredes delimitan el contorno; el relleno ocupa parte del interior.',None,'Ejemplo inicial: boquilla 0,4 mm, ancho 0,45 mm, 3 paredes, relleno 20 %.','infill','Un perfil de ejemplo usa una boquilla de cero coma cuatro milímetros, ancho de línea de cero coma cuarenta y cinco, tres paredes y veinte por ciento de relleno. Son ajustes iniciales, no garantías de resistencia ni recetas universales.'),
('Revisá la vista previa','El slicer calcula recorridos, desplazamientos y ajustes por capa.',None,'Inspeccioná perímetros del orificio, ausencia de huecos y soportes si hacen falta.','preview','Antes de imprimir, revisamos la vista previa capa por capa. Deben verse los perímetros del orificio y del contorno exterior. Las estimaciones de tiempo, material o velocidad dependen del perfil seleccionado.'),
('Exportá instrucciones de fabricación','El G-code contiene comandos interpretados por el firmware de la impresora.',None,'G1 mueve los ejes y puede extruir. Fragmento ilustrativo, no archivo listo para imprimir.','gcode','En un archivo de impresión aparecen desplazamientos mediante comandos como G uno. El contexto incluye unidades, temperatura, extrusión, calibración y perfil de máquina. No enviamos instrucciones genéricas a una impresora sin ese contexto.')
]),
'EP081':('IMPRESIÓN, AJUSTE Y TOLERANCIAS',[
('Nominal no significa medido','El tamaño real puede diferir del CAD por material, máquina y proceso.',r'e_D=D_{med}-D_{nom}','Un orificio de 8 mm diseñado puede no medir exactamente 8 mm al imprimir.','measure','El error dimensional se obtiene restando el valor nominal al medido. La contracción, la extrusión, la temperatura y el recorrido pueden generar desviaciones. Acá usamos ejemplos hipotéticos, no impresiones medidas.'),
('Diseñá la holgura','La holgura diametral es la diferencia entre agujero y eje.',r'C=D_h-D_s=8.2-8.0=0.2\;\mathrm{mm}','Holgura radial nominal: 0,1 mm si ambos son concéntricos.','fit','Un agujero de ocho coma dos milímetros y un eje de ocho tienen dos décimas de holgura diametral. Si comparten centro, hay una décima por lado. Es una decisión de diseño, no una tolerancia de fabricación.'),
('Considerá la variación','La tolerancia define límites dimensionales permitidos.',r'C_{min}=D_{h,min}-D_{s,max}','Agujero 8,2 ± 0,1; eje 8,0 ± 0,1 mm. Cmin = 0: no garantiza ajuste libre.','worst','Si ambas dimensiones varían una décima para cada lado, en el peor caso el agujero mide ocho coma uno y el eje ocho coma uno. La holgura mínima es cero; la máxima es cuatro décimas. En el peor caso hay contacto nominal y no se garantiza un ajuste libre o deslizante.'),
('Probá una placa de calibración','Una probeta compara ajustes antes de fabricar el conjunto completo.',None,'Propuesta: agujeros de 8,0; 8,2; 8,4 y 8,6 mm para un eje de 8 mm.','coupon','Una pequeña probeta con cuatro diámetros permite comprobar el encastre físico usando el material y el perfil reales. Medí cada agujero y el eje con un calibre adecuado y probá el ajuste.'),
('Corregí con mediciones reales','Una corrección dimensional debe partir de una desviación observada.',r'e_D=8.0-8.2=-0.2\;\mathrm{mm}','Ejemplo hipotético: modificar CAD o calibrar compensación XY; repetir y medir.','correct','Si un orificio nominal de ocho coma dos llegara a medir ocho, el error sería menos dos décimas. Podríamos ajustar el CAD o calibrar la compensación de agujeros del slicer, pero hay que volver a medir para validar.'),
('Cerrá el ciclo de ingeniería','Diseñar, fabricar, medir y ajustar es un proceso iterativo.',None,'No extrapoles una tolerancia universal. Verificá material, orientación y equipo.','iterate','La impresión tridimensional se valida físicamente. Se parte del modelo, se imprime una probeta, se mide y se actualizan parámetros hasta lograr el ajuste requerido. No hay una tolerancia única válida para todos los procesos.')
])}
CS=[
('CAD: parámetros y geometría','01 / FreeCAD y diseño verificable',[
('DIMENSIONES NOMINALES',r'L,W,H,D\;[\mathrm{mm}]','Ejemplo: bloque 40×30×10 mm, orificio central D=8 mm.'),('OPERACIÓN BOOLEANA',r'V=LWH-\pi(D/2)^2H','Part.makeBox; Part.makeCylinder; bloque.cut(cilindro).'),('VALIDAR Y EXPORTAR',r'V\approx11497.345\;\mathrm{mm}^3','Forma válida, un sólido; STL aproxima superficie con triángulos.')],'La IA no sustituye la validación geométrica ni la verificación física.'),
('Slicing: del STL al G-code','02 / Parámetros del proceso',[
('CAPAS UNIFORMES',r'N=H/h','Para 10 mm y h=0,2 mm: 50 capas nominales, incluida primera capa.'),('PAREDES Y RELLENO',r'd=0.4,\quad w=0.45\;\mathrm{mm}','Ejemplo: boquilla 0,4 mm, ancho línea 0,45 mm, 3 paredes, relleno 20 %.'),('VISTA PREVIA',r'\mathrm{STL}\longrightarrow\mathrm{Gcode}','Seleccioná máquina y filamento; revisá trayectorias, soportes y dimensiones.')],'Los ajustes son orientativos; las estimaciones dependen del perfil.'),
('Holguras y tolerancias','03 / Diseño de ajustes',[
('HOLGURA DIAMETRAL',r'C=D_h-D_s','Ejemplo: agujero 8,2 mm, eje 8 mm; C=0,2 mm.'),('LÍMITES',r'C_{min}=D_{h,min}-D_{s,max}','Agujero 8,2 ±0,1; eje 8 ±0,1 mm: Cmin=0 mm.'),('MÁXIMO',r'C_{max}=D_{h,max}-D_{s,min}','Para el mismo ejemplo, Cmax=0,4 mm. Holgura radial nominal C/2.')],'Valores nominales, no mediciones. Cmin=0 no garantiza ajuste libre: considerar forma, temperatura y rugosidad.'),
('Medición y calibración','04 / Cerrar el ciclo',[
('ERROR DIMENSIONAL',r'e_D=D_{med}-D_{nom}','Ejemplo hipotético: 8,0−8,2 = −0,2 mm.'),('PROBETA DE AJUSTE',r'D_h=8.0,8.2,8.4,8.6\;\mathrm{mm}','Probar cuatro agujeros y medir con calibre junto con el eje.'),('ITERAR',r'\mathrm{CAD}\to\mathrm{impresion}\to\mathrm{medicion}','Corregir CAD o compensación XY, imprimir de nuevo y comprobar.')],'No se declara impresión física; cada material y equipo requiere validación.')
]
def tx(d,x,y,s,n=33,c=WHITE,b=False,anchor='mt'):
    f=font(n,b)
    assert f.getlength(s)<900,(s,f.getlength(s))
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
def mid(d,y,s,n=33,c=WHITE,b=False):tx(d,510,y,s,n,c,b)
def box(d,rect,col=GRID): d.rounded_rectangle(rect,20,fill=PANEL,outline=col,width=4)
def ar(d,a,b,col=CYAN):
    d.line((a,b),fill=col,width=6);q=math.atan2(b[1]-a[1],b[0]-a[0]);d.polygon((b,(b[0]-20*math.cos(q-.5),b[1]-20*math.sin(q-.5)),(b[0]-20*math.cos(q+.5),b[1]-20*math.sin(q+.5))),fill=col)
def dim(d,a,b,t,off=(0,-45)):
    ar(d,a,b,AMBER);ar(d,b,a,AMBER);tx(d,(a[0]+b[0])//2+off[0],(a[1]+b[1])//2+off[1],t,33,AMBER,True)
def flow(d,rows):
    for i,(title,sub) in enumerate(rows):
        y=535+i*210
        box(d,(130,y,890,y+162),CYAN if i==len(rows)-1 else GRID)
        mid(d,y+22,title,37,CYAN,True);mid(d,y+85,sub,29)
        if i<len(rows)-1:ar(d,(510,y+162),(510,y+205))
def block(d,x=180,y=720,scale=1,hole=True,D=8):
    # Isometric projection with proportional top ellipse (not orthographic).
    S=lambda p:(x+int(p[0]*scale),y+int(p[1]*scale))
    for q,col in [([(0,0),(390,0),(555,-140),(165,-140)],'#276d77'),([(0,0),(390,0),(390,118),(0,118)],'#15505d'),([(390,0),(555,-140),(555,-22),(390,118)],'#0a3545')]:
        d.polygon([S(p) for p in q],fill=col,outline=CYAN,width=4)
    if hole:
        r=68*(D/8);cx,cy=S((278,-70));d.ellipse((cx-r*scale,cy-r*.43*scale,cx+r*scale,cy+r*.43*scale),fill=BG,outline=AMBER,width=4)
def top(d,x,y,w=600,h=450,D=8):
    d.rounded_rectangle((x,y,x+w,y+h),8,fill='#15505d',outline=CYAN,width=4)
    cx=x+w/2;cy=y+h/2;r=w*D/80
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=BG,outline=AMBER,width=4)
    return cx,cy,r
def code(d,ls,title):
    box(d,(100,545,920,545+90+56*len(ls)))
    tx(d,125,568,title,33,CYAN,True,'lt')
    ff=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',30)
    for i,l in enumerate(ls):
        assert ff.getlength(l)<770,(l,ff.getlength(l))
        d.text((125,620+56*i),l,font=ff,fill=MUTED if l.startswith('#') else WHITE)
def art(k):
    im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
    if k=='workflow':
        flow(d,[('REQUISITOS','Medidas y restricciones'),('IA / CÓDIGO','Borrador de geometría'),('FREECAD','Modelo paramétrico'),('VERIFICACIÓN','Sólido válido y medidas')])
    elif k=='dims':
        cx,cy,r=top(d,210,680,600,450)
        dim(d,(210,630),(810,630),'40 mm');dim(d,(155,680),(155,1130),'30 mm',off=(0,-60));dim(d,(cx-r,cy),(cx+r,cy),'Ø8 mm',off=(0,85))
        block(d,250,1300,.7)
        tx(d,780,1310,'H = 10 mm',30,AMBER,True)
    elif k=='code1':
        code(d,['import FreeCAD as App, Part','import math','L,W,H,D = 40,30,10,8','base = Part.makeBox(L,W,H)','centro = App.Vector(L/2,W/2,0)','agujero = Part.makeCylinder(','    D/2,H,centro)'],'Consola Python / bloque 1')
        block(d,270,1170,.8,False);mid(d,1330,'Prisma base + cilindro central',32,CYAN,True)
    elif k=='cut':
        block(d,130,710,.65,False);tx(d,325,850,'Base',34,CYAN,True)
        d.rectangle((650,625,810,805),fill='#795932',outline=AMBER,width=3);d.ellipse((650,585,810,665),fill='#a77b43',outline=AMBER,width=3);d.ellipse((650,765,810,845),fill='#795932',outline=AMBER,width=3);tx(d,730,855,'Cilindro',32,AMBER,True)
        ar(d,(485,905),(485,1000));block(d,230,1200,.95);mid(d,1340,'Resultado de base.cut(agujero)',32,CYAN,True)
    elif k=='code2':
        code(d,['pieza = base.cut(agujero)','V = L*W*H-math.pi*(D/2)**2*H','assert pieza.isValid()','assert len(pieza.Solids)==1','assert abs(pieza.Volume-V)<1e-6','Part.show(pieza)','pieza.exportStl("bloque.stl")'],'Consola Python / bloque 2')
        mid(d,1120,'Resultado: un sólido válido',34,CYAN,True);block(d,250,1300,.8);mid(d,1415,'STL: revisar escala al importar',30,MUTED)
    elif k=='variant':
        top(d,125,650,350,262,8);top(d,545,650,350,262,10);tx(d,300,590,'Ø8 mm',38,CYAN,True);tx(d,720,590,'Ø10 mm',38,AMBER,True)
        tx(d,300,965,'11 497,345',33,WHITE,True);tx(d,720,965,'11 214,602',33,WHITE,True)
        mid(d,1070,'Volúmenes en mm³',32,MUTED);ar(d,(310,1180),(710,1180));mid(d,1255,'Mismo bloque; cambia el orificio',32,CYAN,True)
    elif k=='pipeline':
        flow(d,[('STL','Malla triangular'),('ORCASLICER','Perfil y orientación'),('CAPAS','Trayectorias por altura'),('G-CODE','Instrucciones de máquina')])
    elif k=='orient':
        d.polygon([(105,900),(565,755),(920,910),(460,1060)],fill='#143c4d',outline=GRID,width=4)
        block(d,225,910,.88);mid(d,580,'Base ancha apoyada en cama',36,CYAN,True)
        ar(d,(750,760),(750,590),AMBER);tx(d,810,590,'Z',40,AMBER,True);mid(d,1200,'Orificio vertical; sin techo sobre él',32,MUTED)
    elif k=='layers':
        for i in range(10):
            y=730+i*45;d.rounded_rectangle((200,y,820,y+35),8,fill=CYAN if i==4 else '#15505d',outline=GRID,width=2)
        dim(d,(135,730),(135,1170),'H',off=(0,-40));dim(d,(867,730),(867,765),'h',off=(0,-60));mid(d,570,'Vista lateral esquemática',35,CYAN,True);mid(d,1260,'10 capas dibujadas; 50 en el ejemplo',31,MUTED)
    elif k in ('infill','preview'):
        # Actual conceptual trajectories around circular cavity.
        x0,y0,x1,y1=155,680,865,1130;cx,cy=510,905
        d.rectangle((x0,y0,x1,y1),fill=BG)
        for n in range(3):
            o=n*15;d.rounded_rectangle((x0+o,y0+o,x1-o,y1-o),8,outline=CYAN,width=7);r=70+n*15;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=AMBER,width=7)
        for yy in range(y0+55,y1-50,36):
            if abs(yy-cy)<121:
                dx=math.sqrt(121**2-(yy-cy)**2);d.line((x0+53,yy,cx-dx,yy),fill=GRID,width=6);d.line((cx+dx,yy,x1-53,yy),fill=GRID,width=6)
            else:d.line((x0+53,yy,x1-53,yy),fill=GRID,width=6)
        mid(d,570,'CAPA INTERIOR / ESQUEMA',38,CYAN,True)
        mid(d,1205,'Contorno exterior · orificio · relleno',32,WHITE,True)
        mid(d,1290,'No es una captura ni trayectoria exportada',28,MUTED)
    elif k=='gcode':
        code(d,['; Fragmento ilustrativo','G21        ; unidades mm','G90        ; XYZ absolutos','M83        ; extrusion relativa','G1 X10 Y10 Z0.2 F1200','G1 X30 Y10 E0.70 F900'],'G-code / comandos de ejemplo')
        ar(d,(225,1200),(800,1200));mid(d,1280,'X: 10 → 30 mm; E relativo a cada orden',30,CYAN,True)
    elif k=='measure':
        cx,cy,r=top(d,230,680,560,420)
        d.line((cx-r,cy-140,cx-r,cy+20),fill=AMBER,width=10);d.line((cx+r,cy-140,cx+r,cy+20),fill=AMBER,width=10);d.line((cx-r,cy-140,cx+r,cy-140),fill=AMBER,width=10)
        mid(d,580,'Medición del diámetro (esquema)',34,CYAN,True);mid(d,1180,'CAD: 8,000 mm · real: medir',33,WHITE,True);mid(d,1260,'No hay medición física en esta propuesta',28,MUTED)
    elif k=='fit':
        cx,cy=510,900;R=240;r=180
        d.ellipse((cx-R,cy-R,cx+R,cy+R),fill='#15505d',outline=CYAN,width=5);d.ellipse((cx-r-25,cy-r-25,cx+r+25,cy+r+25),fill=BG,outline=AMBER,width=5);d.ellipse((cx-r,cy-r,cx+r,cy+r),fill='#829eaa')
        mid(d,565,'HOLGURA EXAGERADA PARA VERLA',30,AMBER,True);tx(d,510,870,'EJE Ø8,0',37,BG,True);mid(d,1190,'Agujero Ø8,2 · holgura total 0,2 mm',32,CYAN,True);mid(d,1290,'0,1 mm por lado (concéntricos)',31,WHITE)
    elif k=='worst':
        mid(d,560,'Intervalos dimensionales [mm]',37,CYAN,True)
        X=lambda v: 180+660*(v-7.8)/.6
        for v in (7.8,7.9,8,8.1,8.2,8.3,8.4):
            xx=X(v);d.line((xx,700,xx,1150),fill=GRID,width=2);tx(d,xx,1165,f'{v:.1f}',28,MUTED)
        for y,name,a,b,col in [(825,'Eje',7.9,8.1,AMBER),(1030,'Agujero',8.1,8.3,CYAN)]:
            tx(d,175,y-78,name,34,col,True,'lt');d.line((X(a),y,X(b),y),fill=col,width=26)
        mid(d,1270,'Coinciden en 8,1 → holgura mínima 0',32,WHITE,True);mid(d,1340,'Máxima: 8,3 − 7,9 = 0,4 mm',31,CYAN)
    elif k=='coupon':
        box(d,(125,770,895,1040),CYAN)
        for i,v in enumerate([8,8.2,8.4,8.6]):
            x=225+i*190;r=46* v/8;d.ellipse((x-r,895-r,x+r,895+r),fill=BG,outline=AMBER,width=4);tx(d,x,1070,f'{v:.1f} mm',30,WHITE,True)
        mid(d,570,'PROBETA PROPUESTA / NO IMPRESA',34,CYAN,True);mid(d,1270,'Medir agujeros y eje real; probar ajuste',32,MUTED)
    elif k=='correct':
        flow(d,[('NOMINAL','8,2 mm'),('MEDIDO (HIPOTÉTICO)','8,0 mm'),('ERROR','−0,2 mm'),('CORRECCIÓN','Calibrar y repetir la medición')])
    elif k=='iterate':
        flow(d,[('DISEÑAR','Definir medidas y ajuste'),('FABRICAR','Probeta con perfil elegido'),('MEDIR','Calibre y prueba de encastre'),('AJUSTAR','Actualizar y repetir')])
    else:raise ValueError(k)
    return im

def frame(ep,i):
    topic,rows=D[ep];a,b,c,e,k,_=rows[i-1]
    return compose(art(k),topic,dict(title=a,definition=b,formula=c or '',application=e),i,len(rows),ep)
def card(i):
    a,b,rows,end=CS[i-1];im,d=cs.page('CS030',a,b,i,len(CS),'CAD–IMPRESIÓN')
    for j,(title,formula,desc) in enumerate(rows):
        y=260+j*260;cs.box(d,(60,y,1020,y+233),title);place_formula(im,formula,(90,y+62,990,y+138));assert cs.wrapped(d,(90,y+155),desc,900,26,cs.MUTED)<y+235
    assert cs.wrapped(d,(77,1070),end,935,32,cs.TEAL,True)<1260
    return im

