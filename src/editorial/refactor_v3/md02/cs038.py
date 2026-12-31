from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np, math, io
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
OUT=Path(__file__).resolve().parent
BG='#071A28'; PANEL='#102B3D'; LINE='#234455'; CY='#35E4DE'; AM='#FFC66D'; WH='#F5FAFF'; MUT='#A8BCCB'; RED='#FB8794'
fonts='/usr/share/fonts/truetype/dejavu/'
def f(n,b=False):return ImageFont.truetype(fonts+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def txt(x,y,t,n=29,c=WH,b=False,anch=None):D.text((x,y),t,font=f(n,b),fill=c,anchor=anch)
def matxt(x,y,s,sz=30,c=WH,maxwidth=940):
    q=io.BytesIO();math_to_image('$'+s+'$',q,prop=FontProperties(size=sz),dpi=120,format='png',color=c);q.seek(0);p=Image.open(q).convert('RGBA')
    a=np.array(p);rgb=np.array(tuple(bytes.fromhex(c[1:])));j=int(np.argmin(rgb));opacity=np.clip((255-a[:,:,j].astype(float))/(255-rgb[j]),0,1);a[:,:,:3]=rgb;a[:,:,3]=(255*opacity).astype('uint8');p=Image.fromarray(a)
    if p.width>maxwidth:p=p.resize((maxwidth,int(p.height*maxwidth/p.width)),Image.Resampling.LANCZOS)
    IM.alpha_composite(p,(x,y))
def rect(box,fill=PANEL,outline=LINE):D.rounded_rectangle(box,24,fill=fill,outline=outline,width=2)
def line(a,b,c=LINE,w=3):D.line((a,b),fill=c,width=w)
def circle(p,r=22,c=MUT):D.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=BG,outline=c,width=4)
def arrow(a,b,c,w=5,head=16):
    a=np.array(a);b=np.array(b);v=b-a;n=np.linalg.norm(v);u=v/n;per=np.array([-u[1],u[0]]);line(tuple(a),tuple(b),c,w)
    D.polygon([tuple(b),tuple(b-u*head+per*head*.42),tuple(b-u*head-per*head*.42)],fill=c)
def header(n,t,sub):
    global IM,D
    IM=Image.new('RGBA',(1080,1350),BG);D=ImageDraw.Draw(IM)
    # Existing source identity mark (transparent crop).
    logo=Image.open(OUT.parent/'source/output/MD02/frames/CS038_01.png').convert('RGBA').crop((55,69,107,127))
    a=np.array(logo); bg=a[0,0,:3];diff=np.max(np.abs(a[:,:,:3].astype(int)-bg),axis=2);a[:,:,3]=np.where(diff>24,255,0).astype('uint8');logo=Image.fromarray(a).resize((36,40),Image.Resampling.LANCZOS);IM.alpha_composite(logo,(55,36))
    txt(105,42,'INTELLECTA  /  MATEMÁTICA DISCRETA',24,CY,True);txt(1024,42,f'CS038  •  {n}/4',24,MUT,False,'ra')
    txt(55,100,t,45,WH,True);txt(55,169,sub,27,MUT);line((55,220),(1025,220),LINE,2)
def footer(t):line((55,1286),(1025,1286),LINE,2);txt(55,1300,t,21,MUT)
def save(n):IM.convert('RGB').save(OUT/f'CS038_v3.0_{n:02}.png')
V=list(range(1,6));E=[(1,3),(2,3),(2,1),(3,4),(4,5),(5,5)]
A=np.zeros((5,5),int);B=np.zeros((5,6),int);O=B.copy()
for k,(a,b) in enumerate(E):A[a-1,b-1]=A[b-1,a-1]=1;B[a-1,k]=B[b-1,k]=1;O[a-1,k]-=1;O[b-1,k]+=1
A2=A@A;R=sum(np.linalg.matrix_power(A,k) for k in range(5))
P={1:(112,345),2:(112,503),3:(254,424),4:(385,424),5:(515,424)}
def graph(P,E,labels=False,directed=False,cols=None):
    cols=cols or {};labelpos={0:(180,368),1:(181,492),2:(79,422),3:(320,390),4:(451,390),5:(551,350)}
    for k,(a,b) in enumerate(E):
        c=cols.get((a,b),CY)
        if a==b:
            x,y=P[a];box=(x-3,y-83,x+75,y-5);D.arc(box,145,477,fill=c,width=6)
            if directed:arrow((x+35,y-10),(x+18,y-5),c,6,14)
        else:
            pa,pb=np.array(P[a]),np.array(P[b]);u=(pb-pa)/np.linalg.norm(pb-pa)
            x=tuple(pa+u*23);y=tuple(pb-u*23)
            if directed:arrow(x,y,c,6)
            else:line(x,y,c,6)
        if labels:txt(*labelpos[k],f'e{k+1}',22,AM,True,'mm')
    for a,p in P.items():circle(p,22,MUT);txt(*p,str(a),25,WH,True,'mm')
def matrix(vals,x,y,dx=63,dy=52,col=None,label='A',highlight=None):
    nr,nc=vals.shape;col=col or [str(i+1) for i in range(nc)];highlight=highlight or []
    for i in range(nr+1):
        for j in range(nc+1):
            px=x+j*dx;py=y+i*dy
            if i==j==0:txt(px,py,label,26,CY,True,'mm')
            elif i==0:txt(px,py,col[j-1],21,MUT,True,'mm')
            elif j==0:txt(px,py,str(i),21,MUT,True,'mm')
            else:
                c=CY if (i-1,j-1) in highlight else LINE
                D.rounded_rectangle((px-dx/2+3,py-dy/2+3,px+dx/2-3,py+dy/2-3),8,fill=('#1A4A4E' if c==CY else BG),outline=c,width=2)
                v=int(vals[i-1,j-1]);txt(px,py,str(v).replace('-','−'),24,WH if v else MUT,False,'mm')
def rows(lines,x,y,n=26,c=WH,step=43):
    for i,t in enumerate(lines):txt(x,y+i*step,t,n,c)
header(1,'Adyacencia y alcanzabilidad','Vecinos, matrices y paseos · grafo de cinco vértices')
rect((55,246,1025,625));graph(P,E);matrix(A,632,294,70,55,label='A',highlight=[(0,1),(1,0),(4,4)])
txt(75,555,'5 vértices · 6 aristas (un lazo)',23,MUT,True)
txt(65,654,'LISTA DE ADYACENCIA',24,CY,True);txt(65,695,'Vecinos: 1:[2,3], 2:[1,3], 3:[1,2,4],',27,WH);txt(65,737,'4:[3,5], 5:[4,5]. En digrafo: sucesores.',27,WH)
txt(65,800,'MATRIZ A · n × n',24,CY,True)
rows(['Fila origen, columna destino. No dirigido: A=Aᵀ.','En multigrafos se cuentan las aristas, no solo 0 o 1.'],65,839,26)
txt(65,946,'POTENCIAS Y ALCANCE',24,CY,True)
matxt(65,982,r'(A^k)_{ij}:\ \mathrm{paseos\ de}\ k\ \mathrm{aristas}',27)
txt(65,1038,'Pueden repetirse vértices. Ej.: 1–2–1 y 1–3–1.',26,WH)
matxt(65,1085,r'(A^2)_{11}=2,\quad R=I+A+\cdots+A^{n-1}',26,CY)
txt(65,1146,'Rᵢⱼ > 0  ⇔  j alcanzable desde i, incluida longitud cero.',25,WH)
txt(65,1195,'En este caso n=5 y R es positiva: grafo conexo.',25,MUT)
footer('Orden de vértices: 1, 2, 3, 4, 5  ·  Guardá para repasar');save(1)
header(2,'Incidencia no dirigida','Una columna por arista, una fila por vértice')
rect((55,246,1025,625));graph(P,E,labels=True);matrix(B,596,294,64,55,col=['e'+str(i+1) for i in range(6)],label='B',highlight=[(0,0),(2,0),(4,5)])
txt(75,555,'Aristas e1–e6: orden explícito',23,MUT,True)
txt(65,654,'LISTAS DE INCIDENCIA',24,CY,True);rows(['1:[e1,e3]    2:[e2,e3]    3:[e1,e2,e4]','4:[e4,e5]    5:[e5,e6]'],65,695,27)
rect((55,814,1025,984))
matxt(75,842,r'B\in\{0,1\}^{n\times m},\quad b_{ie}=1\ \mathrm{si}\ e\ \mathrm{incide\ en}\ i',25)
txt(75,916,'Sin lazos: dos unos por columna; suma por fila = grado.',25,WH)
txt(65,1016,'ATENCIÓN AL LAZO e6',24,AM,True)
rows(['La columna e6 contiene un solo 1 (presencia).','En el grado, el lazo cuenta 2. Aquí grado(5)=3.','A–B–C: filas de incidencia (1,0), (1,1), (0,1).'],65,1060,26)
footer('Vértice aislado: fila de ceros. La matriz es rectangular (n × m).');save(2)
header(3,'Incidencia orientada','El signo indica origen y destino de un arco')
rect((55,246,1025,625));graph(P,E,labels=True,directed=True);matrix(O,596,294,64,55,col=['e'+str(i+1) for i in range(6)],label='B',highlight=[(0,0),(2,0),(4,5)])
txt(75,555,'Direcciones originales del ejemplo',23,MUT,True)
txt(65,654,'CONVENCIÓN DE SIGNOS',24,CY,True);rows(['−1 en origen, +1 en destino; 0 en otro caso.','Cada columna suma cero. Lazo: −1 + 1 = 0.'],65,695,27)
rect((55,804,1025,958));matxt(75,816,r'\sum_e b_{ie}=g_e(i)-g_s(i)',25,CY);txt(75,915,'Suma por fila = grado de entrada − grado de salida.',25,WH)
txt(65,984,'BALANCE DEL EJEMPLO',24,AM,True)
matxt(65,1022,r'(0,-2,+1,0,+1)',30,AM)
rows(['A→B→C: balances (−1, 0, +1).','B conserva columnas de aristas paralelas.','El lazo puede omitirse o conservarse como cero.','Fijar orden; cambiarlo no cambia el grafo.'],65,1100,25,step=37)
footer('Con −1 en origen y +1 en destino, siempre entrada menos salida.');save(3)
header(4,'Centralidades y comunidades','¿Qué nodo es importante, y según qué medida?')
rect((55,246,1025,618))
SP={'A':(135,325),'B':(135,520),'C':(341,423),'D':(739,423),'E':(945,325),'F':(945,520)}
SE=[('A','B'),('B','C'),('C','A'),('C','D'),('D','E'),('E','F'),('F','D')]
for a,b in SE:line(SP[a],SP[b],CY if a in 'ABC' and b in 'ABC' else AM if a in 'DEF' and b in 'DEF' else WH,7)
for a,p in SP.items():
    circle(p,28,CY if a in 'ABC' else AM);txt(*p,a,28,WH,True,'mm');txt(p[0]-44 if a=='B' else p[0]+44 if a=='F' else p[0],p[1] if a in 'BF' else p[1]-48,str(3 if a in 'CD' else 2),22,WH,True,'mm')
txt(540,380,'PUENTE',22,WH,True,'mm')
txt(540,579,'Dos triángulos · 6 internas · 1 enlace',24,MUT,True,'mm')
txt(65,650,'GRADO',24,CY,True);matxt(65,690,r'C_d(v)=\deg(v),\quad C_d^{\mathrm{norm}}(v)=\frac{\deg(v)}{n-1}',25)
txt(65,762,'Contactos directos. C y D: grado 3; normalizado 3/5.',26,WH)
txt(65,813,'INTERMEDIACIÓN',24,CY,True);matxt(65,850,r'C_b(v)=\sum_{\{s,t\}}\frac{\sigma_{st}(v)}{\sigma_{st}}',25)
txt(460,890,'Pares sin v como extremo; C,D: 6.',23,WH)
txt(65,950,'CERCANÍA',24,CY,True);matxt(65,985,r'C_c(v)=\frac{n-1}{\sum_{u\ne v} d(v,u)}',25)
txt(460,1026,'C,D: 5/7. Ajustar si desconectado.',23,WH)
txt(65,1088,'MODULARIDAD',24,CY,True);matxt(65,1119,r'Q=\sum_c\left[\frac{L_c}{m}-\left(\frac{k_c}{2m}\right)^2\right]=\frac{5}{14}',22,CY)
txt(65,1197,'Lc: internas; kc: suma de grados; m: aristas totales.',22,MUT)
txt(65,1233,'Mayor Q: concentración frente al modelo nulo; sin umbral universal.',23,WH)
footer('Ejemplo ilustrativo de red no dirigida  ·  actores y vínculos');save(4)
contact=Image.new('RGB',(1080,1350),BG)
for i in range(4):contact.paste(Image.open(OUT/f'CS038_v3.0_{i+1:02}.png').resize((540,675),Image.Resampling.LANCZOS),((i%2)*540,(i//2)*675))
contact.save(OUT/'CS038_contact.jpg',quality=95)
