"""EP035 visual storyboard and deterministic 1080x1920 animation frames."""
from pathlib import Path
import os, math
os.environ.setdefault("MPLCONFIGDIR","/tmp/intellecta-mpl")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from io import BytesIO
from model import data, initial_triangle
W,H=1080,1920
BG='#071c29'; PANEL='#0b2b3c'; GRID='#214656'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; CYAN='#0ed6c2'; AMBER='#ffc66a'; PINK='#ff829b'; COLORS=[CYAN,AMBER,PINK]
HERE=Path(__file__).resolve().parent
ASSETS=next((p/'assets' for p in HERE.parents if (p/'assets'/'identidad'/'Intellecta_Imagen_Perfil.png').is_file()),HERE.parent/'assets')
def font(n,b=False):return ImageFont.truetype(str(Path(os.environ.get('INTELLECTA_FONT_DIR',ASSETS/'fonts'))/('Inter-Bold.otf' if b else 'Inter-Regular.otf')),n)
def tx(d,xy,s,n=40,c=WHITE,b=False,anchor=None):d.text(xy,s,font=font(n,b),fill=c,anchor=anchor)
def center(d,y,s,n=45,c=WHITE,b=False):tx(d,(510,y),s,n,c,b,'mt')
def multiline(d,y,ls,n=44,c=WHITE,b=False,gap=12):
    for s in ls:center(d,y,s,n,c,b);y+=n+gap
def panel(d,box):d.rounded_rectangle(box,32,fill=PANEL,outline=GRID,width=3)
def base(i,title,kicker,subtitle):
    im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
    logo=Image.open(ASSETS/'identidad'/'Intellecta_Imagen_Perfil.png').convert('RGB')
    im.paste(logo.resize((100,100)),(58,100))
    tx(d,(170,121),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'MATEMÁTICA  /  FÍSICA',23,MUTED)
    tx(d,(956,147),f'{i:02}/08',28,CYAN,True,'rm')
    d.line((70,230,960,230),fill=GRID,width=3);tx(d,(72,270),kicker,30,CYAN,True)
    multiline(d,335,title,72,WHITE,True,2)
    d.rounded_rectangle((70,1508,950,1705),27,fill='#061623',outline=GRID,width=2)
    multiline(d,1545,subtitle,44,WHITE,False,11)
    tx(d,(510,1760),'CONOCIMIENTO EN MOVIMIENTO',24,MUTED,True,'mt')
    return im,d
def glob(x,y,box,lim):
    x0,y0,x1,y1=box;scale=min(x1-x0,y1-y0)/(2*lim)
    return ((x0+x1)/2+x*scale,(y0+y1)/2-y*scale)
def dot(d,p,c,r=17):
    x,y=p
    d.ellipse((x-r-7,y-r-7,x+r+7,y+r+7),outline=c,width=2)
    d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=WHITE,width=2)
def chart(d,box,lim,p,trail=None,triangle=False,labels=False,shared=False):
    panel(d,box);x0,y0,x1,y1=box
    for j in [-2,-1,0,1,2]:
        if abs(j)<lim:
            a=glob(j,-lim,box,lim);b=glob(j,lim,box,lim)
            d.line((*a,*b),fill=GRID,width=1)
            a=glob(-lim,j,box,lim);b=glob(lim,j,box,lim)
            d.line((*a,*b),fill=GRID,width=1)
    if trail is not None:
        for k,c in enumerate(COLORS):
            if shared: c='#8fa8b4'
            pts=[glob(*q,box,lim) for q in trail[:,k,:]]
            if len(pts)>1:d.line(pts,fill=c,width=3)
    pix=[glob(*q,box,lim) for q in p]
    if triangle:d.line(pix+[pix[0]],fill='#8fa8b4',width=3)
    for k,(point,c) in enumerate(zip(pix,COLORS)):
        dot(d,point,c,15 if x1-x0<500 else 20)
        if labels:tx(d,(point[0]+22,point[1]-30),f'm{k+1}',32,c,True)
def eq(im,y,formula,dpi=210):
    # mathtext default opaque white: use pixel luminance as alpha from a dark text render instead
    buf=BytesIO();math_to_image(formula,buf,dpi=dpi,format='png',color='black',prop=FontProperties(size=29))
    a=np.asarray(Image.open(buf).convert('RGB'));alpha=255-a[:,:,0]
    rgba=np.zeros((*alpha.shape,4),dtype=np.uint8);rgba[:,:,:3]=(245,242,233);rgba[:,:,3]=alpha
    b=Image.fromarray(rgba,'RGBA')
    maxw=810
    if b.width>maxw:b=b.resize((maxw,round(b.height*maxw/b.width)),Image.Resampling.LANCZOS)
    im.paste(b,(510-b.width//2,y),b)
def arrow(d,a,b,c,width=7):
    d.line((a,b),fill=c,width=width)
    angle=math.atan2(b[1]-a[1],b[0]-a[0]);s=22
    d.polygon([b,(b[0]-s*math.cos(angle-.42),b[1]-s*math.sin(angle-.42)),(b[0]-s*math.cos(angle+.42),b[1]-s*math.sin(angle+.42))],fill=c)

T,A,B,TE,E=data()
A=A[:,:6].reshape(-1,3,2);B=B[:,:6].reshape(-1,3,2);E=E[:,:6].reshape(-1,3,2)
D=np.linalg.norm((A-B).reshape(len(A),-1),axis=1)
SCENES=[
    (['El problema de','los tres cuerpos'],'01  /  PREGUNTA',['¿Por qué un tercer cuerpo','puede alterar toda la predicción?']),
    (['Dos cuerpos:','órbitas calculables'],'02  /  EL CASO SIMPLE',['Con dos masas, Newton permite','obtener órbitas analíticamente.']),
    (['Tres cuerpos:','todo se acopla'],'03  /  ECUACIONES',['Cada cuerpo responde a la atracción','de los otros dos.']),
    (['Cambiemos apenas','el inicio'],'04  /  EXPERIMENTO',['Mismas masas y velocidades.','Dos posiciones varían 0,0001.']),
    (['Las trayectorias','se separan'],'05  /  MISMO TIEMPO',['El estado inicial casi idéntico','produce trayectorias distintas.']),
    (['El error crece'],'06  /  SENSIBILIDAD',['Una diferencia inicial minúscula','se amplifica con el tiempo.']),
    (['Pero no todo','es caos'],'07  /  ÓRBITA PERIÓDICA',['Tres masas iguales recorren','la misma curva en forma de ocho.']),
    (['El límite de','la predicción'],'08  /  CONCLUSIÓN',['Las leyes son deterministas.','La predicción puede ser limitada.'])
]
def frame(i,u=1.):
    title,k,sub=SCENES[i-1]; im,d=base(i,title,k,sub)
    if i==1:
        j=int(500+700*u)
        chart(d,(85,535,935,1370),2.6,B[j],B[max(0,j-450):j+1],False,True)
        center(d,1410,'Tres masas iguales: simulación de Newton',32,MUTED)
    elif i==2:
        box=(85,555,935,1390); lim=1.35
        th=np.linspace(0,2*np.pi,240)
        # two equal masses in circular orbit about their barycenter
        trail=np.stack([np.c_[.75*np.cos(th),.75*np.sin(th)],np.c_[-.75*np.cos(th),-.75*np.sin(th)],np.zeros((len(th),2))],axis=1)
        panel(d,box)
        pts=[glob(*q,box,lim) for q in trail[:,0]]
        d.line(pts,fill=GRID,width=6)
        a=glob(.75*math.cos(2*np.pi*u),.75*math.sin(2*np.pi*u),box,lim);b=glob(-.75*math.cos(2*np.pi*u),-.75*math.sin(2*np.pi*u),box,lim)
        d.line((a,b),fill=MUTED,width=3);dot(d,a,CYAN,25);dot(d,b,AMBER,25)
        p=glob(0,0,box,lim);d.line((p[0]-12,p[1],p[0]+12,p[1]),fill=WHITE,width=3);d.line((p[0],p[1]-12,p[0],p[1]+12),fill=WHITE,width=3)
        center(d,1410,'Ejemplo circular: centro de masa fijo',33,MUTED)
    elif i==3:
        box=(85,545,935,1100); p=np.array([[-.90,.48],[.85,.28],[.05,-.75]])
        chart(d,box,1.28,p,triangle=True,labels=True)
        pp=[np.array(glob(*q,box,1.28)) for q in p]
        for m,c in [(1,AMBER),(2,PINK)]:
            v=pp[m]-pp[0];v=v/np.linalg.norm(v);arrow(d,tuple(pp[0]+v*30),tuple(pp[0]+v*145),c)
        eq(im,1170,r'$\ddot{\mathbf{r}}_i=G\sum_{j\ne i}m_j\frac{\mathbf{r}_j-\mathbf{r}_i}{\|\mathbf{r}_j-\mathbf{r}_i\|^3}$')
        center(d,1395,'i = 1, 2, 3;  G: constante gravitatoria',33,MUTED)
    elif i in [4,5]:
        j=0 if i==4 else int(1200*u)
        center(d,535,'G = 1;  m₁ = m₂ = m₃ = 1',37,MUTED,True)
        for p,trail,box,lbl in [(A[j],A[max(0,j-450):j+1],(75,660,490,1100),'A: referencia'),(B[j],B[max(0,j-450):j+1],(530,660,945,1100),'B: perturbado')]:
            tx(d,((box[0]+box[2])/2,610),lbl,30,CYAN,True,'mt')
            chart(d,box,2.5,p,trail if i==5 else None,triangle=(i==4),labels=False,shared=(lbl.startswith('A:') and i==5))
        if i==4:
            multiline(d,1160,['Δx₁ = +0,0001','Δx₂ = −0,0001','Δr₃ = 0'],42,WHITE,True)
            center(d,1375,'δ/radio = 0,01 %; misma escala',32,MUTED)
        else:
            center(d,1165,f't = {T[j]:.1f}'.replace('.', ','),48,CYAN,True)
            center(d,1250,'Misma escala espacial',37,MUTED)
            center(d,1360,'Integración numérica de las mismas ecuaciones',30,MUTED)
    elif i==6:
        panel(d,(85,550,940,1270)); box=(180,620,880,1190)
        x0,y0,x1,y1=box
        for q in range(-4,2):
            yy=y1-(q+4)/5*(y1-y0);d.line((x0,yy,x1,yy),fill=GRID,width=2);tx(d,(x0-12,yy),'10'+str(q).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹')),24,MUTED,False,'rm')
        for q in [0,6,12,18,24]:
            xx=x0+q/24*(x1-x0);d.line((xx,y0,xx,y1),fill=GRID,width=2);tx(d,(xx,y1+12),str(q),24,MUTED,False,'mt')
        j=int(1200*u); pts=[(x0+t/24*(x1-x0),y1-(np.log10(z)+4)/5*(y1-y0)) for t,z in zip(T[:j+1],D[:j+1])]
        d.line(pts,fill=CYAN,width=6);dot(d,pts[-1],CYAN,12)
        center(d,569,'D(t): escala logarítmica',30,WHITE,True)
        tx(d,(890,1240),'t',26,MUTED)
        center(d,1278,'t y D adimensionales',25,MUTED)
        center(d,1328,'≈ 28.900 veces al tiempo 24',43,CYAN,True)
        center(d,1390,'D(t) = norma de la diferencia de posiciones',31,MUTED)
    elif i==7:
        j=int(1200*u)%1201
        chart(d,(85,550,935,1360),1.32,E[j],E,False,shared=True)
        center(d,1405,'Chenciner y Montgomery (2000)',34,MUTED)
    elif i==8:
        panel(d,(90,570,930,1030))
        chart(d,(115,600,500,990),2.5,B[-1],B[-400:],False)
        chart(d,(520,600,905,990),1.3,E[400],E,False,shared=True)
        center(d,1080,'Sensibilidad   /   Periodicidad',40,CYAN,True)
        multiline(d,1190,['Ecuaciones conocidas','Predicción con límites','Soluciones particulares'],42,WHITE,True)
    return im
if __name__=='__main__':
    import sys
    out=HERE/'preview';out.mkdir(exist_ok=True)
    for n in range(1,9):frame(n,0.87 if n==7 else 1).save(out/f'EP035_{n:02}.png')
    frames=[Image.open(out/f'EP035_{n:02}.png').convert('RGB') for n in range(1,9)]
    frames[0].save(out/'EP035_fotogramas_v1.pdf',save_all=True,append_images=frames[1:],resolution=144)
    for k in range(2):
        sheet=Image.new('RGB',(1080,1920),BG)
        for j,im in enumerate(frames[k*4:k*4+4]):sheet.paste(im.resize((540,960),Image.Resampling.LANCZOS),((j%2)*540,(j//2)*960))
        sheet.save(out/f'EP035_v1_vista_{k+1}.jpg',quality=94)
