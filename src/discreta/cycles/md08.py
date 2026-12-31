from src.arith import *
def axes_plain(xr,yr):
    a=Axes(x_range=xr,y_range=yr,x_length=6.6,y_length=5.2,axis_config={'include_numbers':False,'color':MUTED,'stroke_width':2},tips=False).move_to([0,.45,0])
    lab=VGroup()
    for x in range(xr[0],xr[1]+1,xr[2]):
        if x!=0:lab.add(label(x,*((a.c2p(x,0)+DOWN*.20)[:2]),size=20,c=MUTED,w=.55))
    for y in range(yr[0],yr[1]+1,yr[2]):
        if y!=0:lab.add(label(y,*((a.c2p(0,y)+LEFT*.24)[:2]),size=20,c=MUTED,w=.55))
    a.add(lab);return a
def lattice(s,a,b,c,xlim=(-5,5),ylim=(-3,6),only_nonnegative=False):
    ax=axes_plain([xlim[0],xlim[1],1],[ylim[0],ylim[1],1])
    s.play(Create(ax),run_time=.6)
    dots=VGroup(*[Dot(ax.c2p(x,y),radius=.033,color=GRID)for x in range(xlim[0],xlim[1]+1)for y in range(ylim[0],ylim[1]+1)]);s.add(dots)
    xs=[xlim[0],xlim[1]];ylo,yhi=ylim
    pts=[(x,(c-a*x)/b)for x in xs]+[((c-b*y)/a,y)for y in ylim]
    pts=[z for z in pts if xlim[0]-1e-9<=z[0]<=xlim[1]+1e-9 and ylo-1e-9<=z[1]<=yhi+1e-9]
    if len(pts)>=2:
        pa,pb=max(((u,v)for u in pts for v in pts),key=lambda uv:np.linalg.norm(np.array(uv[0])-uv[1]));assert np.linalg.norm(np.array(pa)-pb)>0
        s.play(Create(Line(ax.c2p(*pa),ax.c2p(*pb),color=CYAN,stroke_width=4)),run_time=.65)
    solutions=[(x,y)for x in range(xlim[0],xlim[1]+1)for y in range(ylim[0],ylim[1]+1)if a*x+b*y==c]
    for x,y in solutions:
        color=AMBER if not only_nonnegative or (x>=0 and y>=0) else ROSE
        s.play(GrowFromCenter(Dot(ax.c2p(x,y),radius=.12,color=color)),FadeIn(label(f'({x},{y})',*ax.c2p(x,y+(.5 if y>=0 else -.5))[:2],size=20,c=color,w=1.25)),run_time=.4)
    s.play(FadeIn(label('Puntos enteros visibles: '+str(len(solutions)),0,-3.2,25,AMBER)),run_time=.35);s.wait(.35)
def family(s):
    # 84x+60y=12; x=-2+5k,y=3-7k; k=-1,0,1 shown.
    ax=axes_plain([-8,5,2],[-5,11,2])
    s.play(Create(ax),run_time=.6)
    line=Line(ax.c2p(-7.7,(12-84*(-7.7))/60),ax.c2p(3.65,(12-84*3.65)/60),color=CYAN,stroke_width=4);s.play(Create(line),run_time=.6)
    for k in [-1,0,1]:
        x=-2+5*k;y=3-7*k;q=ax.c2p(x,y)
        s.play(GrowFromCenter(Dot(q,radius=.11,color=AMBER)),FadeIn(label(f'k={k}: ({x},{y})',*q[:2]+np.array([.0,.30]),size=22,c=AMBER,w=2.45)),run_time=.6)
    s.play(FadeIn(label('Δx=+5; Δy=−7 conserva 84x+60y',0,-3.3,26,AMBER)),run_time=.35);s.wait(.35)
def bezout(s):
    # Extended-Euclid coefficient table derived from invariant r = x·84+y·60.
    a,b=84,60;rows=[(a,1,0),(b,0,1)];qs=[]
    while rows[-1][0]:
        r0,x0,y0=rows[-2];r1,x1,y1=rows[-1];q=r0//r1;qs.append(q);rows.append((r0-q*r1,x0-q*x1,y0-q*y1))
    data=[['r','x','y']]+[[str(r),str(x),str(y)]for r,x,y in rows]
    g=grid_labels(data,(0,.65),1.85,.79)
    s.play(FadeIn(VGroup(*g[:9])),run_time=.5)
    note=label('r = 84x + 60y',0,-2.18,28,CYAN);s.add(note)
    for i,q in enumerate(qs):
        j=(i+2)*3+3
        s.play(Transform(note,label(f'nueva fila = fila anterior − {q}·última',0,-2.18,24,AMBER)),Indicate(VGroup(*g[j-6:j]),color=AMBER),run_time=.5)
        s.play(FadeIn(VGroup(*g[j:j+3])),run_time=.5)
        assert rows[i+2][0]==84*rows[i+2][1]+60*rows[i+2][2]
    r,x,y=rows[-2]
    s.play(Indicate(VGroup(*g[-6:-3]),color=AMBER),Transform(note,label(f'{r}=84({x})+60({y})',0,-2.18,29,AMBER)),run_time=.55)
    s.add(label('Último resto no nulo → coeficientes de Bézout',0,-3.3,24,MUTED));s.wait(.6)
def retro(s):
    a=label('12 = 60 − 2·24',0,1.80,42,CYAN);b=label('24 = 84 − 60',0,.50,36,AMBER);s.play(Write(a),Write(b),run_time=.65)
    s.play(Indicate(b,color=AMBER),run_time=.5);r=label('12 = 60 − 2(84 − 60)',0,1.8,38,CYAN)
    s.play(TransformMatchingShapes(a,r),FadeOut(b),run_time=.85);a=r
    r=label('12 = 60 − 2·84 + 2·60',0,.50,35,WHITE);s.play(Write(r),run_time=.55)
    s.play(TransformMatchingShapes(r,label('12 = −2·84 + 3·60',0,-1.15,38,AMBER)),run_time=.85)
    s.add(label('Sustitución exacta del resto 24',0,-3.2,27,MUTED));s.wait(.55)
def cover(ep):
    return VGroup(label('ax + by = c',0,1.0,55,CYAN),label('x,y ∈ ℤ',0,-.2,40,AMBER),label(EPISODES[ep]['question'],0,-3.4,27,MUTED))
EPISODES={
'EP121':{'title':'Ecuaciones diofánticas','hook':'Una recta tiene infinitos puntos, ¿pero cuántos son enteros?','question':'¿Cuándo ax+by=c tiene soluciones enteras?','rehook':'No es necesario probar infinitos pares: alcanza el MCD.','scenes':[
('Soluciones sobre una retícula','Los puntos deben tener coordenadas enteras.','ax+by=c; x,y∈ℤ; (a,b)≠(0,0)','La recta sobre reales puede existir\nsin cortar ningún punto de la retícula.',lambda s:lattice(s,2,3,6)),
('Ejemplo que sí tiene solución','2x+3y=6; la recta pasa por puntos enteros.','MCD(2,3)=1','1 divide a 6. Por ejemplo (0,2) y (3,0).',lambda s:lattice(s,2,3,6)),
('Ejemplo que no tiene solución','4x+6y=5.','MCD(4,6)=2 ∤ 5','El lado izquierdo siempre es par.\nNunca puede valer cinco.',lambda s:lattice(s,4,6,5)),
('Condición necesaria y suficiente','a,b enteros, no ambos cero.','MCD(a,b)|c','Si d divide c, Bézout permite construir\nuna solución entera.',lambda s:steps(s,['d=MCD(a,b)','a x₀+b y₀=d','Si c=d·k: (kx₀,ky₀) es solución'])),
('Chequeo rápido con números grandes','84x+60y=12.','12 | 12 → existe','En la siguiente parte calcularemos\nuna solución sin ensayo y error.',lambda s:steps(s,['MCD(84,60)=12','12 divide a 12','Solución: x=−2, y=3']))
]},
'EP122':{'title':'Euclides extendido y Bézout','hook':'¿Cómo encuentra Euclides las incógnitas x e y?','question':'¿Qué añade el algoritmo extendido respecto del MCD?','rehook':'Vamos hacia atrás: reemplazamos cada resto por su expresión anterior.','scenes':[
('El MCD como combinación','Queremos escribir 12 a partir de 84 y 60.','ax+by=d','La identidad de Bézout asegura la\nexistencia de coeficientes enteros.',lambda s:steps(s,['d=MCD(84,60)=12','84x+60y=12'])),
('Divisiones sucesivas','Ejecutamos el algoritmo de Euclides.','84→60→24→12→0','Guardamos cocientes y restos\npara usar las igualdades al revés.',lambda s:euclid_rect(s,84,60)),
('Retrosustitución','12=60−2·24; 24=84−60.','12=60−2(84−60)','Sustituimos el resto anterior por una\ncombinación del dividendo y el divisor.',retro),
('Los coeficientes','Expandimos y agrupamos.','12=−2·84+3·60','x=−2, y=3. Verificación: −168+180=12.\nLos coeficientes no son únicos.',bezout),
('Si el lado derecho cambia','Para c=36 multiplicamos por 3.','84(−6)+60(9)=36','Escalar por c/d da una solución particular.\nLa familia completa requiere un parámetro.',lambda s:steps(s,['−2·84+3·60=12','Multiplicar ambos lados por 3','−6·84+9·60=36']))
]},
'EP123':{'title':'Familia de soluciones diofánticas','hook':'¿Por qué una solución diofántica genera infinitas otras?','question':'¿Cómo describimos todos los pares enteros de una ecuación lineal?','rehook':'Moverse en la retícula en una dirección específica conserva la ecuación.','scenes':[
('Una solución particular','84x+60y=12.','(x₀,y₀)=(−2,3)','El algoritmo extendido encontró\nuna solución particular.',lambda s:steps(s,['84(−2)+60(3)=12','MCD(84,60)=12'])),
('El desplazamiento permitido','Variar x en b/d y y en −a/d.','x=−2+5k; y=3−7k','El cambio de la suma es 84·5−60·7=0.\nPor eso todas estas soluciones funcionan.',family),
('Todas las soluciones','k puede tomar cualquier entero.','x=x₀+(b/d)k; y=y₀−(a/d)k','Con a,b no ambos cero, la forma\nparamétrica cubre todas las soluciones.',family),
('Aplicación: paquetes y presupuesto','15x+10y=65, x,y enteros no negativos.','3x+2y=13','En una compra, las cantidades negativas\nno sirven; restringimos las soluciones.',lambda s:lattice(s,3,2,13,(-1,6),(-2,8),True)),
('Filtrar por el contexto','Las soluciones posibles son (1,5) y (3,2).','x≥0; y≥0; x,y∈ℤ','Se verifica 15+50=65 y 45+20=65.\nLa matemática y el dominio físico importan.',lambda s:lattice(s,3,2,13,(0,6),(0,8),True))
]}}
CHEAT={'id':'CS044','title':'Ecuaciones diofánticas','plates':[
{'title':'Existencia de soluciones','frame':'EP121_03_C.png','rows':[('Problema','ax+by=c, x,y enteros, a,b enteros no ambos cero.'),('Teorema','Tiene solución ssi d=MCD(a,b) divide a c.'),('Ejemplo válido','2x+3y=6; d=1 divide 6; (0,2) es solución.'),('Imposible','4x+6y=5; d=2 no divide 5. Ninguna solución entera.')]},
{'title':'Bézout y Euclides extendido','frame':'EP122_03_C.png','rows':[('Identidad','ax₀+by₀=d con d=MCD(a,b), coeficientes enteros.'),('Euclides','84=60+24; 60=2·24+12; 24=2·12.'),('Retrosustitución','12=60−2·24=60−2(84−60)=−2·84+3·60.'),('Escalado','Si c=36, multiplicar x₀,y₀ por 3: (−6,9).')]},
{'title':'Solución general','frame':'EP123_02_C.png','rows':[('Particular','(x₀,y₀) resuelve ax+by=c.'),('Familia','x=x₀+(b/d)k; y=y₀−(a/d)k; k entero.'),('Ejemplo','84x+60y=12; x=−2+5k, y=3−7k.'),('Control','Al sustituir, los términos con k se cancelan: ab/d−ba/d=0.')]},
{'title':'Aplicación con restricciones','frame':'EP123_05_C.png','rows':[('Modelo','15x+10y=65 para cantidades enteras no negativas.'),('Simplificar','Dividir por 5: 3x+2y=13.'),('Familia','Una solución es (1,5); x=1+2k, y=5−3k.'),('Restringir','x,y≥0 implica k=0,1; (1,5) y (3,2).')]},
]}
