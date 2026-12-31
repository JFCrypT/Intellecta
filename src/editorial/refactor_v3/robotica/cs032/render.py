from pathlib import Path
import os
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, io, json
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
OUT=Path(__file__).resolve().parent
BG='#071A28'; PANEL='#102B3D'; LINE='#234455'; CY='#35E4DE'; AM='#FFC66D'; WH='#F5FAFF'; MUT='#A8BCCB'; RED='#FB8794'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def txt(x,y,t,n=29,c=WH,b=False,anch=None):
    D.text((x,y),t,font=f(n,b),fill=c,anchor=anch)
def mathbox(x,y,s,sz=30,c=WH,maxwidth=940):
    q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=sz),dpi=120,format='png',color=c);q.seek(0);p=Image.open(q).convert('RGBA')
    # math_to_image defaults transparent=False; convert white background to alpha using color channel minimum
    a=np.array(p); rgb=np.array(tuple(bytes.fromhex(c[1:])))
    # Since white background antialiasing against color, recover opacity from strongest contrast channel.
    j=int(np.argmin(rgb)); opacity=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1)
    a[:,:,:3]=rgb; a[:,:,3]=(255*opacity).astype('uint8'); p=Image.fromarray(a)
    if p.width>maxwidth:p=p.resize((maxwidth,int(p.height*maxwidth/p.width)),Image.Resampling.LANCZOS)
    IM.alpha_composite(p,(x,y));return p.height
def rect(box,fill=PANEL,outline=LINE):
    D.rounded_rectangle(box,24,fill=fill,outline=outline,width=2)
def line(a,b,c=LINE,w=3):D.line((a,b),fill=c,width=w)
def dashed(a,b,c=MUT,w=2):
    a=np.array(a);b=np.array(b);v=b-a; length=np.linalg.norm(v)
    if length==0:return
    for s in range(0,int(length),14):line(tuple(a+v*s/length),tuple(a+v*min(s+7,length)/length),c,w)
def arr(a,b,c=CY,w=5,head=17):
    a=np.array(a);b=np.array(b);v=b-a;n=np.linalg.norm(v)
    if n==0:return
    u=v/n;per=np.array([-u[1],u[0]])
    line(tuple(a),tuple(b),c,w)
    D.polygon([tuple(b),tuple(b-u*head+per*head*.42),tuple(b-u*head-per*head*.42)],fill=c)
def dot(p,c=WH,r=8):D.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=c)
def limb(a,b,c,w=12):
    line(a,b,c,w);dot(a,WH,8);dot(b,WH,8)
def arc(center,r,a,b,c=AM,w=4):D.arc((center[0]-r,center[1]-r,center[0]+r,center[1]+r),-b,-a,fill=c,width=w)
def header(n,t,sub):
    global IM,D
    IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
    logo=Image.open(Path(os.environ.get('INTELLECTA_CS032_ORIGINAL', OUT.parent/'source/source/build/CS032/frames/CS032_v1.0_01.png'))).convert('RGBA').crop((60,42,101,89));
    ar=np.array(logo); bg=ar[0,0,:3]; diff=np.max(np.abs(ar[:,:,:3].astype(int)-bg),axis=2); ar[:,:,3]=np.where(diff>25,255,0).astype('uint8'); logo=Image.fromarray(ar).resize((33,38),Image.Resampling.LANCZOS); IM.alpha_composite(logo,(55,36));
    txt(101,42,'INTELLECTA  /  ROBÓTICA MATEMÁTICA',24,CY,True)
    txt(1024,42,f'CS032  •  {n}/4',24,MUT,False,'ra')
    txt(55,100,t,49,WH,True)
    txt(55,169,sub,27,MUT)
    line((55,220),(1025,220),LINE,2)
def footer(t): 
    line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,21,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS032_v3.0_{n:02}.png')
def axes(o,sx=370,sy=280):
    arr((o[0]-45,o[1]),(o[0]+sx,o[1]),MUT,2,12);arr((o[0],o[1]+35),(o[0],o[1]-sy),MUT,2,12)
    txt(o[0]+sx+10,o[1]-9,'x',23,MUT);txt(o[0]-21,o[1]-sy-18,'y',23,MUT)

# 01
header(1,'Cinemática directa 2R','De los ángulos articulares a la posición del extremo')
rect((55,246,1025,630));o=(208,555);e=(528,555);p=(528,315)
axes(o,550,275)
limb(o,e,CY,16);limb(e,p,AM,16);dashed(p,(208,315));dashed(p,e);dashed((528,315),(528,590))
arc(e,63,0,90,AM,4)
txt(350,515,'L₁ = 0,20 m',26,CY,True,'ma');txt(555,410,'L₂ = 0,15 m',26,AM,True)
txt(591,477,'q₂ = 90°',23,AM);txt(265,576,'q₁ = 0°',23,CY)
txt(518,295,'p = (x, y)',25,WH,True,'rs');dot(p,CY,11);txt(760,330,'Proyecciones',23,MUT,True)
txt(760,365,'x = 0,20 m',25,CY);txt(760,400,'y = 0,15 m',25,AM)
txt(68,649,'MODELO PLANO',24,CY,True)
mathbox(65,688,r'q=(q_1,q_2),\quad \phi=q_1+q_2',31)
txt(65,754,'q₁ se mide desde x; q₂ respecto del primer eslabón.',29,WH)
# La expresión de x suma proyecciones horizontales; y suma verticales.

rect((55,818,1025,1018));mathbox(75,844,r'x=L_1\cos q_1+L_2\cos(q_1+q_2)',27);mathbox(75,929,r'y=L_1\sin q_1+L_2\sin(q_1+q_2)',27)
txt(65,1021,'x, y: suma de proyecciones de ambos eslabones.',22,MUT)
txt(65,1062,'EJEMPLO',24,CY,True);mathbox(65,1098,r'q=(0^\circ,90^\circ)\Rightarrow p=(0.20,0.15)\ \mathrm{m}',29,c=CY)
txt(65,1178,'Cinemática de posición: no calcula dinámica ni torque.',26,MUT)
footer('Modelo ideal de dos articulaciones revolutas  ·  L₁, L₂: longitudes');save(1)

# 02
header(2,'Cinemática inversa 2R','Un mismo objetivo puede tener dos configuraciones')
rect((55,246,1025,701));o=(306,472);S=570
def xy(v):return(o[0]+S*v[0],o[1]-S*v[1])
r=.35*S;ri=.05*S
D.ellipse((o[0]-r,o[1]-r,o[0]+r,o[1]+r),fill='#15434B',outline=CY,width=3)
D.ellipse((o[0]-ri,o[1]-ri,o[0]+ri,o[1]+ri),fill=PANEL,outline=MUT,width=2)
axes(o,230,207)
p=xy((.2,.15));e1=xy((.2,0));q1=math.atan2(.15,.20)+math.atan2(.15,.20);e2=xy((.2*math.cos(q1),.2*math.sin(q1)))
limb(o,e1,CY,11);limb(e1,p,CY,11);limb(o,e2,AM,11);limb(e2,p,AM,11);dot(p,WH,10)
dashed(o,p,WH,2);txt(410,355,'p',24,WH,True)
txt(563,302,'REGIÓN ALCANZABLE',22,MUT,True)
mathbox(563,350,r'0.05\leq r\leq0.35\ \mathrm{m}',23,maxwidth=410)
txt(563,425,'Rama  +',24,CY,True);mathbox(563,462,r'(0^\circ,90^\circ)',23,CY,maxwidth=400)
txt(563,528,'Rama  −',24,AM,True);mathbox(563,565,r'(73.74^\circ,-90^\circ)',23,AM,maxwidth=400)
txt(563,628,'Giro libre ideal',21,MUT)
mathbox(65,722,r'r=\sqrt{x_d^2+y_d^2},\quad |L_1-L_2|\leq r\leq L_1+L_2',23,maxwidth=950)
mathbox(65,807,r'c_2=\frac{r^2-L_1^2-L_2^2}{2L_1L_2},\quad q_2=\pm\arccos(c_2)',27,maxwidth=950)
mathbox(65,930,r'q_1=\mathrm{atan2}(y_d,x_d)-\mathrm{atan2}(L_2\sin q_2,L_1+L_2\cos q_2)',21,maxwidth=950)
txt(65,1028,'Si |c₂| > 1, no existe solución geométrica real.',27,RED,True)
txt(65,1093,'Ambas ramas llegan a p = (0,20; 0,15) m.',27,WH)
txt(65,1153,'Validar con FK; revisar topes y colisiones aparte.',27,MUT)
footer('IK: cinemática inversa  ·  FK: cinemática directa');save(2)

#03
header(3,'Jacobiano y singularidades','De velocidades articulares a velocidades cartesianas')
rect((55,246,1025,665))
txt(80,274,'CONFIGURACIÓN REGULAR',22,CY,True);txt(570,274,'CONFIGURACIÓN SINGULAR',22,AM,True)
o=(130,559);el=(326,559);p=(326,412)
axes(o,370,217);limb(o,el,CY);limb(el,p,AM);dot(p,WH,10)
# tip velocity contributions in physical proportions, vectors scaled using 3000 pixels per m/s
v1=np.array((-45,-60));v2=np.array((-90,0));p0=np.array(p);pv1=p0+v1;pv2=p0+v2;psum=p0+v1+v2
arr(p,pv1,CY,5);arr(p,pv2,AM,5);dashed(pv1,psum,AM);dashed(pv2,psum,CY);arr(p,psum,WH,6)
txt(280,326,'J₁q̇₁',21,CY);txt(200,427,'J₂q̇₂',21,AM);txt(147,350,'ṗ',26,WH,True)
txt(85,609,'Vectores de velocidad (escala visual)',19,MUT)
line((540,300),(540,640),LINE,2)
ob=(612,530);eb=(806,530);pb=(951,530)
axes(ob,370,170);limb(ob,eb,CY);limb(eb,pb,AM);arr(pb,(951,383),CY,6);arr(pb,(951,610),CY,6);txt(768,346,'Solo vertical',25,CY,True)
txt(580,609,'q₂ = 0° · rango J = 1',21,AM)
mathbox(65,688,r'\dot p=J(q)\dot q,\qquad J_{ij}=\frac{\partial p_i}{\partial q_j}',28)
txt(65,792,'J es 2×2; p=(x,y). Cada columna aporta velocidad.',27,WH)
rect((55,842,1025,972));mathbox(75,872,r'\det J=L_1L_2\sin q_2',29,AM)
txt(75,936,'Singular: q₂ = 0 o π (módulo 2π).',24,WH)
txt(65,992,'EJEMPLO  ·  q=(0°,90°)',25,CY,True)
mathbox(65,1034,r'\dot q_1=0.1,\quad\dot q_2=0.2\ \mathrm{rad/s}',24,CY)
mathbox(610,1034,r'\dot p=(-0.045,0.020)\ \mathrm{m/s}',24,WH,maxwidth=400)
txt(65,1130,'En singularidad no se alcanzan todas las velocidades.',26,WH)
txt(65,1181,'Revisá singularidad y condición antes de invertir J.',25,MUT)
footer('La singularidad del dibujo corresponde al brazo completamente extendido.');save(3)

#04
header(4,'Trayectoria cartesiana','Del segmento en el plano a una secuencia de ángulos')
rect((55,246,1025,677));o=(300,468);S=540
r=.35*S;ri=.05*S;D.ellipse((o[0]-r,o[1]-r,o[0]+r,o[1]+r),fill='#15434B',outline=CY,width=2);D.ellipse((o[0]-ri,o[1]-ri,o[0]+ri,o[1]+ri),fill=PANEL,outline=MUT,width=2)
axes(o,220,200)
L1=.2; L2=.15; A=np.array([.16,.10]);B=np.array([.22,.08])
def ik(p,sgn=1):
    c=(p@p-L1**2-L2**2)/(2*L1*L2); b=sgn*np.arccos(np.clip(c,-1,1)); a=np.arctan2(p[1],p[0])-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b));return np.array([a,b])
def fk(q):
    a,b=q;return np.array([L1*np.cos(a)+L2*np.cos(a+b),L1*np.sin(a)+L2*np.sin(a+b)])
for v,cl in ((A,MUT),(B,AM)):
    a,b=ik(v); e=xy((L1*np.cos(a),L1*np.sin(a))); pp=xy(v);limb(o,e,cl,8);limb(e,pp,cl,8)
for t in np.linspace(0,1,100):dot(xy((1-t)*A+t*B),WH,2)
pa,pb=xy(A),xy(B);arr(pa,pb,CY,7,12);dot(pa,WH,6);dot(pb,AM,7)
txt(pa[0]-12,pa[1]-34,'A',22,WH,True);txt(pb[0]+12,pb[1]-11,'B',22,AM,True)
txt(560,282,'SIMULACIÓN: 100 MUESTRAS',21,CY,True)
mathbox(560,335,r'p_A=(0.16,0.10)\ \mathrm{m}',24,maxwidth=405)
mathbox(560,395,r'p_B=(0.22,0.08)\ \mathrm{m}',24,maxwidth=405)
txt(560,467,'Rama + continua',27,WH,True)
ss=np.linspace(0,1,100); ps=np.array([(1-t)*A+t*B for t in ss]);qs=np.array([ik(p) for p in ps]); err=max(np.linalg.norm(fk(q)-p) for p,q in zip(ps,qs));dets=L1*L2*np.sin(qs[:,1])
txt(560,515,'Error de cierre máximo:',23,MUT);mathbox(560,555,r'e<10^{-15}\ \mathrm{m}',28,CY,maxwidth=405)
mathbox(65,704,r'p(s)=(1-s)p_A+sp_B,\quad 0\leq s\leq1',27)
txt(65,780,'s es adimensional; todo el tramo debe estar al alcance.',26,WH)
mathbox(65,833,r'q(s)=\mathrm{IK}(p(s))',30,CY)
txt(65,907,'Conservar rama, revisar det J y respetar topes físicos.',26,WH)
rect((55,969,1025,1085));mathbox(75,997,r'e=\max_i\|\mathrm{FK}(q(s_i))-p(s_i)\|_2',28)
txt(65,1120,'La comprobación es geométrica, no valida control,',27,MUT);txt(65,1163,'motores ni precisión mecánica real.',27,MUT)
footer('Segmento cartesiano  ·  ilustración de los extremos A y B');save(4)

# numerical QA on original examples
def J(q):
    a,b=q;return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],[L1*np.cos(a)+L2*np.cos(a+b),L2*np.cos(a+b)]])
q=np.array([0,np.pi/2]); p=fk(q); branches=[ik(p,s) for s in (1,-1)]
checks={}
for s in (1,-1):
    qlist=np.array([ik(v,s) for v in ps]);errs=[np.linalg.norm(fk(q)-v) for v,q in zip(ps,qlist)];checks[str(s)]={'max_error_m':float(max(errs)),'min_abs_detJ':float(min(np.abs([np.linalg.det(J(q)) for q in qlist]))),'max_adjacent_joint_delta_rad':float(max(np.linalg.norm(np.diff(qlist,axis=0),axis=1)))}
qa={'FK_m':p.tolist(),'IK_branches_deg':[np.rad2deg(b).tolist() for b in branches],'J_at_example':J(q).tolist(),'tip_velocity_m_s':(J(q)@np.array([.1,.2])).tolist(),'singular_rank':int(np.linalg.matrix_rank(J([0,0]))),'trajectory_100_samples':checks,'minimum_segment_radius_m':float(min(np.linalg.norm(ps,axis=1))),'maximum_segment_radius_m':float(max(np.linalg.norm(ps,axis=1))),'sources':['https://modernrobotics.northwestern.edu/nu-gm-book-resource/inverse-kinematics-of-open-chains/','https://modernrobotics.northwestern.edu/nu-gm-book-resource/velocity-kinematics-and-statics/','https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/']}
(OUT/'qa.json').write_text(json.dumps(qa,indent=2))
contact=Image.new('RGB',(1080,1350),BG)
for i in range(4):
    im=Image.open(OUT/f'CS032_v3.0_{i+1:02}.png').resize((540,675),Image.Resampling.LANCZOS);contact.paste(im,((i%2)*540,(i//2)*675))
contact.save(OUT/'contact.jpg',quality=95)
print(json.dumps(qa,indent=2))
