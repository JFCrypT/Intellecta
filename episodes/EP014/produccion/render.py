"""EP014 visual storyboard and deterministic 1080x1920 animation frames."""
from pathlib import Path
import os, math
os.environ.setdefault("MPLCONFIGDIR","/tmp/intellecta-mpl")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from io import BytesIO
W,H=1080,1920
BG='#071c29'; PANEL='#0b2b3c'; GRID='#214656'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; CYAN='#0ed6c2'; AMBER='#ffc66a'; PINK='#ff829b'; COLORS=[CYAN,AMBER,PINK]
HERE=Path(__file__).resolve().parent
ASSETS=next((p/'assets' for p in HERE.parents if (p/'assets'/'identidad'/'Intellecta_Imagen_Perfil.png').is_file()),HERE/'assets')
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
    tx(d,(170,121),'INTELLECTA',31,WHITE,True);tx(d,(170,165),'MATEMÁTICA  /  FLUIDOS',23,MUTED)
    tx(d,(956,147),f'{i:02}/09',28,CYAN,True,'rm')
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


SCENES=[
(['¿Puede un fluido','volverse singular?'],'01  /  NAVIER–STOKES',['Un problema del milenio','sobre la dinámica de fluidos.']),
(['La ecuación','del movimiento'],'02  /  MODELO CONTINUO',['Velocidad, presión, viscosidad','y fuerza externa.']),
(['El fluido es','incompresible'],'03  /  CONSERVACIÓN',['El volumen de un elemento','material se conserva.']),
(['¿Y la viscosidad?'],'04  /  DIFUSIÓN',['La difusión viscosa atenúa','variaciones de velocidad.']),
(['Energía y','singularidad'],'05  /  REGULARIDAD',['Una energía total finita no','acota por sí sola la velocidad.']),
(['¿Qué se pide','demostrar?'],'06  /  PROBLEMA DEL MILENIO',['¿Hay regularidad global o','un caso que la contradiga?']),
(['Un avance','en 2026'],'07  /  RESULTADO ANUNCIADO',['Caso con fuerza externa suave.','No implica el caso sin fuerza.']),
(['Lean: una prueba','verificable'],'08  /  FORMALIZACIÓN',['El núcleo comprueba la prueba.','Comprenderla es otra tarea.']),
(['¿Está resuelto?'],'09  /  ESTADO ACTUAL',['Prueba anunciada y formalizada.','Evaluación y aceptación en curso.'])
]
def write_t(d,y,lines,c=WHITE,n=38):
    multiline(d,y,lines,n,c,False,10)
def pill(d,y,s,c=CYAN):
    d.rounded_rectangle((110,y,910,y+82),18,fill=BG,outline=c,width=3)
    center(d,y+17,s,32,c,True)
def arrows_field(d,box,kind,u):
    panel(d,box);x0,y0,x1,y1=box;cx=(x0+x1)/2;cy=(y0+y1)/2
    for a in np.linspace(-1,1,9):
      for b in np.linspace(-1,1,7):
        p=(cx+a*300,cy-b*(y1-y0-80)/2)
        if kind=='shear':
          v=math.sin(math.pi*b)*math.exp(-u*2)
          if abs(v)>.05: arrow(d,p,(p[0]+65*v,p[1]),CYAN,4)
          else: d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=MUTED)
        else:
          vx=-.45*a;vy=.45*b
          if math.hypot(vx,vy)>.06:arrow(d,p,(p[0]+65*vx,p[1]-65*vy),CYAN,4)
    return cx,cy
def vortex(d,box,u):
    panel(d,box);x0,y0,x1,y1=box;cx=(x0+x1)/2;cy=(y0+y1)/2
    for j in range(9):
      angle=2*math.pi*j/9
      ts=np.linspace(0,4.5,140)
      r=(188-120*ts/4.5)*(1-.24*u)
      pts=[(cx+rr*math.cos(angle+t),cy+rr*math.sin(angle+t)*.64) for rr,t in zip(r,ts)]
      d.line(pts,fill=CYAN,width=4);arrow(d,pts[-3],pts[-1],AMBER,4)
    d.ellipse((cx-14,cy-14,cx+14,cy+14),fill=AMBER)
def plot_shear(d,box,u):
    panel(d,box);x0,y0,x1,y1=box;cx=(x0+x1)/2;cy=(y0+y1)/2
    d.line((cx-300,cy,cx+300,cy),fill=GRID,width=3)
    d.line((cx,cy-140,cx,cy+140),fill=GRID,width=3)
    ys=np.linspace(-math.pi,math.pi,200)
    for t,c,w in [(0,MUTED,3),(u*2,CYAN,7)]:
      vals=np.exp(-t)*np.sin(ys)
      d.line([(cx+v*270,cy-y/math.pi*125) for y,v in zip(ys,vals)],fill=c,width=w)
    tx(d,(cx+270,cy+8),'uₓ',28,MUTED)
    tx(d,(cx+10,cy-145),'y',28,MUTED)
def frame(i,u=.75):
    title,k,sub=SCENES[i-1];im,d=base(i,title,k,sub)
    if i==1:
      panel(d,(85,550,935,750))
      center(d,595,'u(x,0)  suave',53,CYAN,True)
      center(d,668,'Flujo inicialmente regular',32,MUTED)
      center(d,775,'↓',55,AMBER,True)
      vortex(d,(85,865,935,1290),u)
      pill(d,1340,'¿Puede crecer |u| sin límite?',AMBER)
    elif i==2:
      panel(d,(80,550,940,830))
      eq(im,600,r'$\frac{\partial\mathbf{u}}{\partial t}+(\mathbf{u}\cdot\nabla)\mathbf{u}$')
      eq(im,710,r'$=-\nabla p+\nu\Delta\mathbf{u}+\mathbf{f}$')
      for j,(a,b,c) in enumerate([
      ('∂u/∂t','Aceleración local',CYAN),('(u · ∇)u','Transporte convectivo',AMBER),
      ('−∇p','Gradiente de presión',CYAN),('ν Δu','Difusión viscosa',AMBER),('f','Fuerza por unidad de masa',CYAN)]):
        y=875+j*94;d.rounded_rectangle((90,y,930,y+76),14,fill=PANEL)
        # Inter does not provide U+2207 on the rendering font; use a math-capable font for symbols.
        if '∇' in a:
          d.text((115,y+17),a,font=ImageFont.truetype(str(ASSETS/'fonts'/'DejaVuSans-Bold.ttf' if (ASSETS/'fonts'/'DejaVuSans-Bold.ttf').is_file() else Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')),35),fill=c)
        else: tx(d,(115,y+17),a,35,c,True)
        tx(d,(365,y+18),b,32,WHITE)
      center(d,1370,'p: presión dividida por densidad',33,MUTED)
      center(d,1420,'ν > 0: viscosidad cinemática',32,MUTED)
    elif i==3:
      eq(im,555,r'$\nabla\cdot\mathbf{u}=0$')
      panel(d,(85,680,935,1250))
      cx,cy=510,965
      w=265-100*u;h=220*265/w
      d.rectangle((cx-w/2,cy-h/2,cx+w/2,cy+h/2),outline=CYAN,width=7,fill='#12434b')
      for a,b in [((cx-w/2-105,cy),(cx-w/2-16,cy)),((cx+w/2+105,cy),(cx+w/2+16,cy)),((cx,cy-h/2-8),(cx,cy-h/2-73)),((cx,cy+h/2+8),(cx,cy+h/2+73))]:arrow(d,a,b,AMBER,5)
      center(d,1275,'Compresión lateral · estiramiento',32,AMBER,True)
      center(d,1345,'Sección constante (esquema plano)',32,CYAN)
    elif i==4:
      write_t(d,515,['Ejemplo exacto: flujo de corte'],CYAN,35)
      eq(im,595,r'$\mathbf{u}=(e^{-\nu k^2t}\sin(ky),0,0)$')
      center(d,683,'Sin fuerza externa; p constante',32,MUTED)
      arrows_field(d,(85,755,935,1040),'shear',u)
      plot_shear(d,(85,1080,935,1390),u)
      center(d,1420,'Gris: t = 0     ·     Cian: t > 0',30,MUTED)
    elif i==5:
      eq(im,540,r'$E(t)=\frac{1}{2}\int |\mathbf{u}|^2\,dV$')
      panel(d,(85,670,935,1070))
      for k,(ratio,c) in enumerate([(1,MUTED),(.34,CYAN)]):
        x=300+420*k;rad=105*ratio
        d.ellipse((x-rad,850-rad,x+rad,850+rad),fill=PANEL,outline=c,width=6)
        for yy in [-.5,0,.5]: arrow(d,(x-35,850+yy*rad),(x+(105 if k else 50),850+yy*rad),AMBER if k else CYAN,5)
        tx(d,(x,995),['Escala ℓ = 1','Escala ℓ = 1/4'][k],30,c,True,'mt')
      write_t(d,1115,['Si la escala espacial es ℓ:'],WHITE,36)
      eq(im,1200,r'$|u|\sim\ell^{-1},\quad V\sim\ell^3$')
      eq(im,1310,r'$E\sim\ell^{-2}\ell^3=\ell$')
      center(d,1430,'Ejemplo de escalas; no solución de NS',29,MUTED)
    elif i==6:
      for y,t,body,c in [
      (560,'A / B · EXISTENCIA',['Sin fuerza externa (f = 0).','Toda condición inicial admisible.','Solución suave para todo t ≥ 0.'],CYAN),
      (1015,'C / D · RUPTURA',['Datos iniciales y fuerza admisibles.','Encontrar un caso sin solución','global suave admisible.'],AMBER)]:
        panel(d,(85,y,935,y+408));center(d,y+28,t,42,c,True);write_t(d,y+115,body,WHITE,37)
        center(d,y+320,'Espacio 3D o dominio periódico',31,MUTED)
    elif i==7:
      center(d,545,'8 DE SEPTIEMBRE DE 2026',34,CYAN,True)
      # Cita visual de la visualización primaria: marco y escala sin editar la obra.
      fig=Image.open(ASSETS/'vortice_openai.png').convert('RGB')
      fig.thumbnail((710,710),Image.Resampling.LANCZOS)
      im.paste(fig,(510-fig.width//2,610))
      center(d,1332,'Visualización original: OpenAI (08/09/2026)',30,MUTED)
      center(d,1380,'Espiral hacia el eje · estiramiento axial',35,CYAN,True)
      center(d,1430,'Fuerza externa suave · energía finita',31,AMBER)
    elif i==8:
      panel(d,(85,545,935,825))
      center(d,570,'429.279 líneas',78,AMBER,True)
      center(d,675,'816 archivos .lean',41,CYAN,True)
      center(d,754,'NavierStokes · incluye vacías y comentarios',28,MUTED)
      for y,t,c in [(875,'Enunciado formal + prueba',WHITE),(1040,'Lean · núcleo verificador',CYAN),(1205,'Comprobación lógica',WHITE)]:
        panel(d,(120,y,900,y+105));center(d,y+30,t,39,c,True)
      for y in (985,1150): center(d,y,'↓',45,AMBER,True)
      center(d,1360,'Verificar ≠ explicar la demostración',34,AMBER,True)
      center(d,1410,'La comprensión exige revisión experta.',30,MUTED)
    elif i==9:
      panel(d,(85,540,935,910))
      center(d,575,'CLAY MATHEMATICS INSTITUTE',32,CYAN,True)
      center(d,660,'23 DIC 2026',43,WHITE,True)
      center(d,742,'Problema: activo',51,AMBER,True)
      center(d,825,'Reconoce y estudia los anuncios',31,MUTED)
      panel(d,(85,980,935,1420))
      write_t(d,1015,['El alcance de la prueba importa:'],CYAN,36)
      write_t(d,1110,['Fuerza externa suave  ≠  f = 0'],WHITE,37)
      center(d,1240,'Demostrar no es simular.',42,WHITE,True)
      center(d,1340,'¿Qué significa una prueba formal?',33,AMBER,True)
    return im
if __name__=='__main__':
    import sys
    target=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'frames'
    target.mkdir(exist_ok=True,parents=True)
    for i in range(1,10): frame(i).save(target/f'EP014_{i:02}.png')
