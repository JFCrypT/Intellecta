from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,io
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
OUT=Path(__file__).resolve().parent
BG='#071A28';PANEL='#102B3D';LINE='#234455';CY='#35E4DE';AM='#FFC66D';WH='#F5FAFF';MUT='#A8BCCB';RED='#FB8794'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def txt(x,y,t,n=29,c=WH,b=False,anch=None):D.text((x,y),t,font=f(n,b),fill=c,anchor=anch)
def matxt(x,y,s,sz=30,c=WH,maxwidth=940):
 q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=sz),dpi=120,format='png',color=c);q.seek(0);p=Image.open(q).convert('RGBA')
 a=np.array(p);rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));alpha=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*alpha).astype('uint8');p=Image.fromarray(a)
 if p.width>maxwidth:p=p.resize((maxwidth,int(p.height*maxwidth/p.width)),Image.Resampling.LANCZOS)
 IM.alpha_composite(p,(x,y))
def rect(box,fill=PANEL,outline=LINE,r=24):D.rounded_rectangle(box,r,fill=fill,outline=outline,width=2)
def line(a,b,c=LINE,w=3):D.line((a,b),fill=c,width=w)
def arrow(a,b,c=CY,w=5,head=16):
 a=np.array(a);b=np.array(b);v=b-a;n=np.linalg.norm(v);u=v/n;per=np.array([-u[1],u[0]]);line(tuple(a),tuple(b),c,w);D.polygon([tuple(b),tuple(b-u*head+per*head*.42),tuple(b-u*head-per*head*.42)],fill=c)
def header(n,t,s):
 global IM,D
 IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
 logo=Image.open(OUT/'source_assets/CS016_01.png').convert('RGBA').crop((60,43,101,91));a=np.array(logo);bg=a[0,0,:3];dif=np.max(np.abs(a[:,:,:3].astype(int)-bg),axis=2);a[:,:,3]=np.where(dif>24,255,0).astype('uint8');IM.alpha_composite(Image.fromarray(a).resize((36,42)),(55,36))
 txt(105,43,'INTELLECTA  /  ELECTRÓNICA',24,CY,True);txt(1025,43,f'CS016  •  {n}/10',24,MUT,False,'ra');txt(55,103,t,42,WH,True);txt(55,170,s,26,MUT);line((55,220),(1025,220),LINE,2)
def footer(t):
 line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,20,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS016_v3.0_{n:02}.png')
def rows(vals,x,y,n=25,c=WH,step=40):
 for i,t in enumerate(vals):txt(x,y+i*step,t,n,c)
def sect(t,y):txt(65,y,t,25,CY,True)
def picture(n,box,x,y,w):
 im=Image.open(OUT/f'source_assets/CS016_{n:02}.png').convert('RGBA').crop(box);im=im.resize((w,round(im.height*w/im.width)),Image.Resampling.LANCZOS);IM.alpha_composite(im,(x,y));return im.height
def wave(x,y,w,h,amp,phase,col):
 pts=[(x+w*k/160,y-phase*amp*h*np.sin(2*np.pi*k/80))for k in range(161)];D.line(pts,fill=col,width=4)
header(1,'MOSFET: pequeña señal','Punto Q · condiciones de linealización')
rect((55,245,1025,625));txt(75,262,'NMOS DE ENRIQUECIMIENTO · SATURACIÓN',23,CY,True)
# Large transfer curve and true tangent at Q (k=8mA/V²).
x0,y0=125,565;xx=lambda v:x0+385*v/1.5;yy=lambda i:y0-245*i/3
line((x0,y0),(xx(1.52),y0),MUT,3);line((x0,y0),(x0,yy(3.05)),MUT,3)
D.line([(xx(v),yy(4*max(v-.7,0)**2))for v in np.linspace(0,1.5,160)],fill=CY,width=6)
line((xx(1.0),yy(.2)),(xx(1.4),yy(1.8)),AM,4);D.ellipse((xx(1.2)-8,yy(1)-8,xx(1.2)+8,yy(1)+8),fill=AM);txt(xx(1.2)-15,yy(1)-37,'Q',22,AM,True);txt(80,309,'ID (mA)',22,MUT);txt(410,582,'VGS (V)',22,MUT)
matxt(555,339,r'V_{OV}=V_{GSQ}-V_t>0',25,WH,maxwidth=425);matxt(555,409,r'V_{DSQ}\geq V_{OV}',25,AM,maxwidth=425);rows(['Corte: VGS ≤ Vt','Triodo: VOV>0 y','0≤VDS<VOV.'],555,491,24,WH,34)
sect('MODELO CUADRÁTICO IDEAL',650);matxt(65,692,r'I_{DQ}=\frac{k_n^\prime}{2}\frac{W}{L} V_{OV}^2,\quad g_m=\frac{\partial I_D}{\partial V_{GS}}=\frac{2I_{DQ}}{V_{OV}}',25)
matxt(65,795,r'g_m=k_n^\prime\frac{W}{L} V_{OV},\quad r_d=\left(\frac{\partial I_D}{\partial V_{DS}}\right)^{-1}\simeq\frac{1}{\lambda I_{DQ}}',24,CY)
matxt(65,885,r'y_{os}=1/r_d,\quad\lambda=0\Rightarrow r_d\to\infty',27,AM)
sect('PREPARAR EQUIVALENTE DE CA',980);rows(['Fuentes ideales de tensión DC: corto (VDD a masa de CA).','Fuentes ideales de corriente DC: abrir. Acople y bypass:','cortocircuitar si su reactancia es despreciable.'],65,1024,25,WH,42)
footer('No confundir la saturación MOS con la saturación BJT.');save(1)
header(2,'Modelo incremental','Puerta aislada · corriente de entrada ideal nula')
rect((55,245,1025,770));picture(2,(80,285,1001,700),75,260,930)
sect('FUENTE CONTROLADA + RESISTENCIA',798);matxt(65,838,r'i_d=g_mv_{gs}+\frac{v_{ds}}{r_d}',32,CY)
rows(['rd modela la pendiente finita. Banda media; cuerpo unido','a fuente. Se omiten capacitancias internas.'],65,955,25,WH,42)
sect('EJEMPLO NUMÉRICO',1050);matxt(65,1092,r'I_{DQ}=1\ \mathrm{mA},\quad V_{OV}=0.5\ \mathrm{V},\quad\lambda=0.02\ \mathrm{V^{-1}}',25)
matxt(65,1170,r'g_m=4\ \mathrm{mS},\quad r_d\simeq50\ \mathrm{k\Omega}',30,AM)
footer('Entrada ideal abierta. El modelo es diferencial alrededor de Q.');save(2)
def topo(n,t,s,form,imp,extra,ex,phase,ampl):
 header(n,t,s);rect((55,245,1025,753));picture(n,(80,331,1002,704),75,265,930)
 # Curves show relative phase, exact scale where relevant separate textual gain.
 line((95,688),(985,688),LINE,2);wave(95,686,400,42,.7,1,CY);wave(540,686,400,42,.7,phase,AM)
 txt(95,632,'vi',21,CY,True);txt(540,632,'vo (fase)',21,AM,True)
 sect('GANANCIA DE TENSIÓN',779);matxt(65,823,form,28,CY)
 matxt(65,920,imp,27,WH)
 sect(extra[0],1014);rows(extra[1:],65,1054,25,WH,39)
 txt(65,1217,ex,25,AM,True);footer('Banda media · cuerpo a fuente · polarización y RL no dibujadas.');save(n)
topo(3,'Fuente común (CS)','Entrada G · salida D · fuente a masa de CA',r"R_D'=R_D\parallel R_L\parallel r_d,\quad A_v=-g_mR_D'",r'Z_i\simeq R_G,\quad Z_o=R_D\parallel r_d\quad(\mathrm{sin}\ R_L)',('SIN BYPASS DE RS · rd → ∞','Av ≈ −gm(RD ∥ RL)/(1 + gm RS).','Degeneración: reduce ganancia y mejora linealidad.'),'Invierte. Ejemplo: −20 V/V sin carga y rd → ∞.',-1,20)
topo(4,'Puerta común (CG)','Entrada S · salida D · puerta a masa de CA',r'A_v=+g_m(R_D\parallel R_L),\quad r_d\to\infty',r'Z_i=1/g_m,\quad Z_o=R_D\quad(r_d\to\infty)',('IMPEDANCIA Y APLICACIÓN','Con RS de entrada: Zi = RS ∥ (1/gm).','Alta frecuencia; baja impedancia de entrada.'),'No invierte. Ejemplo: +20 V/V; Zi≈250 Ω.',1,20)
topo(5,'Drenador común (CD)','Seguidor · entrada G · salida S',r"R_S'=R_S\parallel R_L\parallel r_d,\quad A_v=\frac{g_mR_S'}{1+g_mR_S'}",r'Z_i\simeq R_G,\quad Z_o=R_S\parallel r_d\parallel(1/g_m)\quad(\mathrm{sin}\ R_L)',('EJEMPLO','gm = 4 mS; R′S = 1 kΩ; Av = 0,8.','Alta impedancia de entrada y baja de salida.'),'No invierte. |Av| < 1 (modelo mostrado).',1,.8)
header(6,'JFET y MOSFET de deplexión','Mismo equivalente gm vgs y rd · distinta polarización')
rect((55,245,1025,625));txt(77,266,'JFET CANAL N · SHOCKLEY',23,CY,True)
x0,y0=105,570;xx=lambda v:x0+395*(v+1);yy=lambda i:y0-235*i
line((x0,y0),(xx(.04),y0),MUT,3);line((x0,y0),(x0,yy(1.03)),MUT,3);D.line([(xx(v),yy((1+v)**2))for v in np.linspace(-1,0,150)],fill=CY,width=6);txt(90,579,'VGS(off)',20,MUT);txt(465,580,'0',21,MUT);txt(130,307,'ID / IDSS',21,MUT);rows(['Canal presente a VGS=0.','VGS(off) ≤ VGS ≤ 0','Solo en saturación.'],560,348,25,WH,43)
matxt(65,662,r'I_D=I_{DSS}(1-V_{GS}/V_{GS(off)})^2',27,CY);matxt(65,746,r'g_{m0}=2I_{DSS}/|V_{GS(off)}|,\quad g_m=g_{m0}(1-V_{GS}/V_{GS(off)})',24)
sect('D-MOS · DEPLEXIÓN',844);rows(['Canal presente para VGS=0; puede empobrecerse o','enriquecerse. El punto Q determina gm y rd.'],65,883,25,WH,39)
sect('E-MOS · ENRIQUECIMIENTO',988);rows(['Canal inducido cuando VGS supera Vt. No usar Shockley','con IDSS para este dispositivo.'],65,1027,25,WH,39)
sect('CONEXIÓN JFET–BJT',1121);rows(['Seguidor de fuente → seguidor de emisor: no inversores,','adaptación de impedancias. Evaluar carga de segunda etapa.'],65,1160,24,WH,39)
footer('Las leyes DC son distintas, aunque el modelo incremental se parezca.');save(6)
header(7,'Equivalente de Thévenin','Seguidor FET · drenador a masa de CA')
rect((55,245,1025,592));txt(76,265,'DEL MODELO NORTON A THÉVENIN',24,CY,True)
# Conceptual transformation, not an electrical schematic.
for x,t,sub,c in [(280,'NORTON','gₘvgs  ∥  rd',CY),(803,'THÉVENIN','VTH  +  RTH',AM)]:
 rect((x-165,355,x+165,470),BG,c,16);txt(x,385,t,27,c,True,'mm');txt(x,435,sub,23,WH,False,'mm')
arrow((445,415),(638,415),AM)
matxt(65,625,r'\mu=g_mr_{ds},\quad r_{ds}=r_d',27)
matxt(65,706,r'V_{TH}=\frac{\mu}{\mu+1}v_{gd},\quad R_{TH}=\frac{r_{ds}}{\mu+1}=r_{ds}\parallel1/g_m',25,CY)
matxt(65,811,r"R_L'=R_S\parallel R_L,\quad v_o=V_{TH}\frac{R_L'}{R_{TH}+R_L'}",27)
matxt(65,920,r"A_v=\frac{g_m(R_S\parallel R_L\parallel r_d)}{1+g_m(R_S\parallel R_L\parallel r_d)}",28,AM)
rows(['Si μ=200, rd=50 kΩ y R′L=10 kΩ: RTH≈249 Ω,','Av≈0,971. La etapa siguiente carga al seguidor FET.','No sustituye el análisis de DC ni implica Av=1.'],65,1070,26,WH,42)
footer('Representación alternativa del mismo circuito incremental.');save(7)
header(8,'Polarización y cálculo en CA','Procedimiento para resolver ejercicios')
sect('1 · DIVISOR DE PUERTA NMOS',252);matxt(65,294,r'V_G=V_{DD}\frac{R_2}{R_1+R_2}\quad (I_G\simeq0)',28,CY);matxt(65,410,r'V_{GSQ}=V_G-I_{DQ}R_S,\quad V_{DSQ}=V_{DD}-I_{DQ}(R_D+R_S)',24)
sect('2 · HALLAR Q',499);rows(['Resolver la ecuación de corriente con la polarización.','Elegir raíz física; comprobar la región de operación.','Calcular gm y rd. rd no es resistencia de canal en triodo.'],65,540,25,WH,41)
rect((55,700,1025,960));txt(80,720,'3 · IMPEDANCIAS Y GANANCIAS',25,CY,True)
matxt(80,766,r'A_v=v_o/v_i,\quad Z_i=v_i/i_i,\quad Z_o=v_p/i_p',28)
matxt(80,843,r'A_i=A_vZ_i/R_L\quad(\mathrm{carga\ resistiva},\ Z_i\ \mathrm{finita})',24,AM)
rows(['Zo: retirar RL, anular entrada independiente e inyectar','fuente de prueba. Puerta intrínseca ideal: i_g = 0.'],65,991,25,WH,41)
sect('CANAL P',1110);rows(['Invertir polaridades y sentidos de corriente respecto','del modelo canal N. Usar magnitudes coherentes.'],65,1151,25,WH,40)
footer('La definición de Ai requiere una corriente de entrada finita.');save(8)
header(9,'Seguidor JFET + seguidor BJT','Dos etapas · modelo híbrido h')
rect((55,245,1025,500));txt(75,266,'DRENADOR Y COLECTOR A MASA DE CA',23,CY,True)
for x,t,sub,c in [(275,'JFET','VTH, RTH',CY),(805,'BJT','base → emisor',AM)]:
 rect((x-175,355,x+175,450),BG,c,16);txt(x,381,t,28,c,True,'mm');txt(x,420,sub,22,WH,False,'mm')
arrow((450,401),(630,401),WH)
matxt(65,535,r'v_{gd}=v_i,\quad V_{TH}=\frac{\mu v_i}{\mu+1},\quad R_{TH}=\frac{r_{ds}}{\mu+1}',26)
rows(['Salida JFET al puerto base; hre=hoe=0. RE es carga','del emisor, sin derivaciones adicionales.'],65,655,25,WH,39)
sect('MALLA Y GANANCIA',750);matxt(65,789,r'V_{TH}=i_b[R_{TH}+h_{ie}+(h_{fe}+1)R_E]',25)
matxt(65,864,r'v_e=(h_{fe}+1)i_bR_E',25,CY)
matxt(65,932,r'A_v=\frac{\mu(h_{fe}+1)R_E}{r_{ds}+(\mu+1)[h_{ie}+(h_{fe}+1)R_E]}',28,AM)
sect('IMPEDANCIA DE SALIDA',1065);matxt(65,1105,r'R_o=\frac{r_{ds}+(\mu+1)h_{ie}}{(\mu+1)(h_{fe}+1)}',30,CY)
txt(65,1232,'Retirar RE, anular vi e inyectar ip en emisor.',24,WH)
footer('Ro de ambas etapas desde el puerto de emisor.');save(9)
header(10,'Equivalente del amplificador','Thévenin de JFET + modelo h de BJT')
rect((55,245,1025,813));picture(10,(80,290,1003,765),75,265,930)
sect('LECTURA DEL CIRCUITO',847);rows(['hre = hoe = 0; colector a masa de CA. Primera etapa:','vTH y RTH. La resistencia hie y la carga reflejada','(hfe+1)RE fijan ib. La salida es ve sobre RE.'],65,889,25,WH,41)
matxt(65,1043,r'i_b=V_{TH}/[R_{TH}+h_{ie}+(h_{fe}+1)R_E]',25,CY)
rows(['Para hallar Ro: retirar RE, anular vi e inyectar una','corriente de prueba en el emisor.'],65,1143,25,WH,41)
footer('Modelo lineal de pequeña señal en banda media.');save(10)
thumb=Image.new('RGB',(5*216,2*270),BG)
for i,p in enumerate(sorted(OUT.glob('CS016_v3.0_*.png'))):
 im=Image.open(p);thumb.paste(im.resize((216,270),Image.Resampling.LANCZOS),((i%5)*216,(i//5)*270))
thumb.save(OUT/'CS016_contact.jpg',quality=94)
