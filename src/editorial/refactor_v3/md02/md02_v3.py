"""MD02 / EP103-105. Redesign preserves course graph (exact edge labels) and approved v1.1 theory."""
from manim import *
import numpy as np
from itertools import product, combinations
config.background_color="#071A28"
config.frame_width=8
config.frame_height=128/9
config.pixel_width=540
config.pixel_height=960
config.frame_rate=24
CY="#35E4DE"; AM="#FFC66D"; WH="#F5FAFF"; MUT="#A8BCCB"; GRID="#284B60"; EDGE="#668FA1"; BG="#071A28"; RED="#FB8794"
V=[1,2,3,4,5]
E=[(1,3),(2,3),(2,1),(3,4),(4,5),(5,5)] # exact p.5–6/17 order
D=np.zeros((5,5),int); B=np.zeros((5,6),int); O=B.copy()
for k,(a,b) in enumerate(E):
    D[a-1,b-1]=1;B[a-1,k]=B[b-1,k]=1;O[a-1,k]-=1;O[b-1,k]+=1
A=np.maximum(D,D.T);A2=A@A;R=sum(np.linalg.matrix_power(A,k) for k in range(5))
coords={1:(-2.83,4.0),2:(-2.83,1.85),3:(-.9,2.9),4:(.9,2.9),5:(2.72,2.9)}
SE=[('A','B'),('B','C'),('C','A'),('C','D'),('D','E'),('E','F'),('F','D')]
SC={'A':(-3.,4.05),'B':(-3.,1.65),'C':(-1.1,2.85),'D':(1.1,2.85),'E':(3.,4.05),'F':(3.,1.65)}
FONT="DejaVu Sans"
def T(s,n=32,c=WH,width=7.35,b=False):
    t=Text(str(s),font=FONT,font_size=n,color=c,weight=BOLD if b else NORMAL)
    if t.width>width:t.scale_to_fit_width(width)
    return t
def L(s,y,n=32,c=WH,b=False):return T(s,n,c,b=b).move_to([0,y,0])
def heading(a,b):return VGroup(L(a,6.14,45,WH,True),L(b,5.28,29,MUT))
def caption(lines,y=-5.38,c=WH,n=32):
    return VGroup(*[T(s,n,c) for s in lines]).arrange(DOWN,buff=.20).move_to([0,y,0])
def pt(p):return np.array([*p,0.0])
def make_graph(coords, edges, directed=False, labels=False, cols=None):
    cols=cols or {}
    nodes={k:VGroup(Circle(radius=.36,color=cols.get(k,MUT),stroke_width=4,fill_color=BG,fill_opacity=1),T(k,33,WH,b=True)).move_to(pt(v)).set_z_index(5) for k,v in coords.items()}
    el={}; lab={}
    for z,(a,b) in enumerate(edges,1):
        x,y=pt(coords[a]),pt(coords[b])
        if a==b:
            # Explicit arc and tangent arrow. Avoid add_tip deforming the loop geometry.
            center=x+np.array([.36,.36,0])
            edge=Arc(radius=.40,start_angle=4.70,angle=4.63,arc_center=center,color=EDGE,stroke_width=6)
            if directed:
                tippos=edge.get_end(); th=4.70+4.63; unit=np.array([-np.sin(th),np.cos(th),0]); perp=np.array([-unit[1],unit[0],0])
                head=Polygon(tippos,tippos-.17*unit+.07*perp,tippos-.17*unit-.07*perp,stroke_width=0,fill_color=EDGE,fill_opacity=1)
                edge=VGroup(edge,head)
            labpos=x+np.array([.48,.90,0])
        else:
            u=(y-x)/np.linalg.norm(y-x);start=x+u*.37;end=y-u*.37
            edge=Arrow(start,end,buff=0,color=EDGE,stroke_width=6,max_tip_length_to_length_ratio=.19) if directed else Line(start,end,color=EDGE,stroke_width=6)
            offs=np.array([-.11,.30,0]) if abs(u[0])>.2 else np.array([-.31,0,0])
            if {a,b}=={2,3}:offs=np.array([.08,-.30,0])
            labpos=(start+end)/2+offs
        el[a,b]=edge.set_z_index(1)
        if labels:lab[a,b]=T('e'+str(z),23,AM).move_to(labpos).set_z_index(6)
    return nodes,el,lab
def getedge(ed,a,b):
    return ed[a,b] if (a,b) in ed else ed[b,a]
def graph_group(n,e,l):return VGroup(*e.values(),*n.values(),*l.values())
def grid(vals,rowlabels,collabels,tag='A',y=-1.35):
    nr,nc=vals.shape; dx=0.88 if nc==6 else 1.00;dy=.66
    x0=-dx*nc/2;top=y+(nr)*dy/2; cells={};g=VGroup()
    for i in range(nr+1):
        for j in range(nc+1):
            pos=np.array([x0+j*dx,top-i*dy,0])
            if i==j==0:obj=T(tag,31,CY,b=True)
            elif i==0:obj=T(collabels[j-1],25,MUT,b=True)
            elif j==0:obj=T(rowlabels[i-1],25,MUT,b=True)
            else:
                val=int(vals[i-1,j-1]);q=RoundedRectangle(width=dx-.075,height=dy-.075,corner_radius=.08,stroke_color=GRID,stroke_width=1.5,fill_color=BG,fill_opacity=.5)
                ss=T(str(val).replace('-','−'),29,WH if val!=0 else MUT)
                obj=VGroup(q,ss);cells[i-1,j-1]=obj
            obj.move_to(pos);g.add(obj)
    return g,cells
class Base(Scene):
    def begin(self,ep,a,b):
        self.add(T('INTELLECTA',24,CY,b=True).move_to([-2.67,6.78,0]),T(ep+'  •  DISCRETA',22,MUT).move_to([2.42,6.78,0]))
        self.h=heading(a,b);self.add(self.h);self.note=None;self.m=None
    def title(self,a,b):
        new=heading(a,b);self.play(FadeOut(self.h),run_time=.15);self.play(FadeIn(new),run_time=.22);self.h=new
    def say(self,*lines,n=32,c=WH,y=-5.5):
        t=caption(lines,y,c,n)
        if self.note is None:self.play(FadeIn(t),run_time=.35)
        else:self.play(FadeOut(self.note),run_time=.13);self.play(FadeIn(t),run_time=.22)
        self.note=t
    def matrix(self,vals,rows,cols,tag):
        m,cells=grid(vals,rows,cols,tag)
        if self.m is not None:self.play(FadeOut(self.m),FadeIn(m),run_time=.35)
        else:self.play(FadeIn(m),run_time=.35)
        self.m=m;return cells
    def hide_matrix(self):
        if self.m is not None:self.play(FadeOut(self.m),run_time=.25);self.m=None
    def light(self,cells,keys,c=AM):
        self.play(*[cells[k][0].animate.set_fill(c,opacity=.24).set_stroke(c,width=3) for k in keys],run_time=.24)
    def unlight(self,cells,keys):
        self.play(*[cells[k][0].animate.set_fill(BG,opacity=.5).set_stroke(GRID,width=1.5) for k in keys],run_time=.16)
    def walk(self,route,coords,edges,c=CY,dt=.50):
        cur=Dot(pt(coords[route[0]]),radius=.13,color=c).set_z_index(9);self.add(cur);high=VGroup()
        for a,b in zip(route,route[1:]):
            edge=getedge(edges,a,b);h=edge.copy().set_color(c).set_stroke(c,width=10).set_z_index(2);high.add(h)
            if a==b:self.play(Create(h),MoveAlongPath(cur,h[0] if isinstance(h,VGroup) else h),run_time=dt)
            else:self.play(Create(h),cur.animate.move_to(pt(coords[b])),run_time=dt,rate_func=linear)
        self.remove(cur);self.play(FadeOut(high),run_time=.21)
    def update_graph(self,old,new):
        self.play(FadeOut(old),FadeIn(new),run_time=.35)
    def last(self):self.wait(2)
class EP103(Base):
    def construct(self):
        self.begin('EP103','¿Una matriz cuenta paseos?','De un grafo a una representación computable')
        n,e,l=make_graph(coords,E);g=graph_group(n,e,l);self.add(g)
        self.m,cells=grid(A2,V,V,'A²');self.note=caption(['Dos paseos de longitud 2','desde 1 hasta 1. ¿Cuáles?'],c=CY,n=35);self.add(self.m,self.note);self.light(cells,[(0,0)])
        self.walk([1,2,1],coords,e,AM);self.walk([1,3,1],coords,e,CY)
        self.wait(.9)
        self.title('De dibujo a lista','Vecinos de cada vértice')
        self.hide_matrix()
        lists=VGroup(*[T(f"{i}  :  ["+', '.join(str(j) for j in V if A[i-1,j-1])+']',33,WH).move_to([0,.22-(i-1)*.68,0]) for i in V])
        self.play(FadeIn(lists),run_time=.3)
        for i in V:
            edges=[getedge(e,i,j) for j in V if A[i-1,j-1]]
            self.play(n[i][0].animate.set_stroke(CY,width=8),lists[i-1].animate.set_color(CY),*[x.animate.set_color(CY) for x in edges],run_time=.37)
            self.wait(.18);self.play(n[i][0].animate.set_stroke(MUT,width=4),lists[i-1].animate.set_color(WH),*[x.animate.set_color(EDGE) for x in edges],run_time=.27)
        self.say('Una lista guarda vecinos','y es compacta en grafos dispersos.')
        self.wait(1.0);self.play(FadeOut(lists),run_time=.25)
        self.title('Construyamos A','Fila = origen  ·  columna = destino')
        cells=self.matrix(A,V,V,'A')
        self.say('aᵢⱼ = 1 si i y j son adyacentes.','Grafo no dirigido: A = Aᵀ.','Orden de vértices: 1, 2, 3, 4, 5.',n=31)
        for a,b in E:
            keys=list({(a-1,b-1),(b-1,a-1)})
            self.play(getedge(e,a,b).animate.set_color(CY),run_time=.18);self.light(cells,keys,CY)
            self.wait(.2);self.play(getedge(e,a,b).animate.set_color(EDGE),run_time=.15)
        self.wait(.9)
        self.title('¿Y si hay dirección?','Mismas conexiones, orientación de cátedra')
        n2,e2,l2=make_graph(coords,E,directed=True);g2=graph_group(n2,e2,l2);self.update_graph(g,g2);n,e,g=n2,e2,g2
        cells=self.matrix(D,V,V,'A')
        self.light(cells,[(0,2)],CY);self.light(cells,[(2,0)],AM)
        self.say('1 → 3 existe; 3 → 1 no.','La lista registra sucesores.','Las filas dan grado de salida;','las columnas, grado de entrada.',n=30)
        self.walk([1,3],coords,e,CY);self.wait(1.3)
        self.title('Elevemos A al cuadrado','Volvemos al grafo no dirigido')
        n2,e2,l2=make_graph(coords,E);g2=graph_group(n2,e2,l2);self.update_graph(g,g2);n,e,g=n2,e2,g2
        cells=self.matrix(A2,V,V,'A²')
        self.say('(A²)ᵢⱼ = Σₕ aᵢₕ aₕⱼ','(Aᵏ)ᵢⱼ cuenta paseos de k aristas.','Pueden repetirse vértices y aristas.',n=31)
        for route in ([1,2,1],[1,3,1],[1,3,4],[4,5,5]):
            self.walk(route,coords,e,CY,dt=.46)
            key=(route[0]-1,route[-1]-1);self.light(cells,[key])
        self.wait(1)
        self.title('¿Se puede llegar a todos?','Sumá hasta longitud n − 1')
        cells=self.matrix(R,V,V,'R')
        self.say('R = I + A + A² + A³ + A⁴','Rᵢⱼ > 0: j es alcanzable desde i.','I incluye el paseo de longitud cero.','Aquí R es positiva: grafo conexo.',n=30)
        self.walk([1,3,4,5],coords,e,AM,dt=.48);self.light(cells,[(0,4)],CY);self.wait(2)
class EP104(Base):
    def construct(self):
        self.begin('EP104','¿Qué conecta cada arista?','Una columna por conexión, no por vértice')
        n,e,l=make_graph(coords,E,labels=True);g=graph_group(n,e,l);self.add(g)
        self.m,cells=grid(B,V,['e'+str(i) for i in range(1,7)],'B');self.note=caption(['5 vértices · 6 aristas','Incidencia: matriz 5 × 6.'],c=CY,n=36);self.add(self.m,self.note)
        self.play(e[1,3].animate.set_color(CY),run_time=.35);self.light(cells,[(0,0),(2,0)],CY);self.wait(.7)
        self.title('Lista de incidencia','¿Qué aristas tocan cada vértice?')
        self.hide_matrix()
        rows=[f"{i} : ["+', '.join('e'+str(k+1) for k in range(6) if B[i-1,k])+']' for i in V]
        lis=VGroup(*[L(t,.35-(i)*.67,30) for i,t in enumerate(rows)]);self.play(FadeIn(lis),run_time=.3)
        for i in V:
            ee=[e[a,b] for a,b in E if i in (a,b)]
            self.play(n[i][0].animate.set_stroke(CY,8),lis[i-1].animate.set_color(CY),*[x.animate.set_color(CY) for x in ee],run_time=.35)
            self.wait(.15);self.play(n[i][0].animate.set_stroke(MUT,4),lis[i-1].animate.set_color(WH),*[x.animate.set_color(EDGE) for x in ee],run_time=.25)
        self.say('Cada lista registra las aristas','incidentes, no los vecinos.')
        self.wait(.8);self.play(FadeOut(lis),run_time=.2)
        self.title('Incidencia no dirigida','Presencia binaria por arista')
        cells=self.matrix(B,V,['e'+str(i) for i in range(1,7)],'B')
        self.say('bᵢₑ = 1 si e incide en i.','Sin lazos: dos unos por columna.','Lazo e6: un 1, pero suma 2 al grado.',n=31)
        for k,(a,b) in enumerate(E):
            self.play(e[a,b].animate.set_color(CY),run_time=.18)
            self.light(cells,list({(a-1,k),(b-1,k)}),CY)
            self.play(e[a,b].animate.set_color(EDGE),run_time=.18)
        self.wait(.8)
        self.title('Agreguemos orientación','−1 origen  ·  +1 destino')
        n2,e2,l2=make_graph(coords,E,directed=True,labels=True);g2=graph_group(n2,e2,l2);self.update_graph(g,g2);n,e,g=n2,e2,g2
        cells=self.matrix(O,V,['e'+str(i) for i in range(1,7)],'B')
        self.say('e1: 1 → 3; −1 en fila 1, +1 en 3.','Cada columna orientada suma cero.','e6 se conserva como columna cero.',n=31)
        for k,(a,b) in enumerate(E):
            self.walk([a,b],coords,e,AM,dt=.38)
            self.light(cells,list({(a-1,k),(b-1,k)}),CY)
        self.wait(1.0)
        self.title('El signo del balance','Suma por fila: entrada − salida')
        bal=O.sum(axis=1)
        marks=VGroup(*[T(str(int(v)).replace('-','−'),29,CY,b=True).move_to([3.43,.30-i*.66,0]) for i,v in enumerate(bal)])
        # matrix row 1 y = .30 because grid y=-1.35, top=.30? top = .30, data row1=-.36.
        for i,v in enumerate(marks):v.move_to([3.37,.30-.66*(i+1),0])
        self.play(FadeIn(marks),run_time=.33)
        self.say('Σₑ bᵢₑ = gₑ(i) − gₛ(i)','Balances: (0, −2, +1, 0, +1).','El bucle no altera el balance.',n=31)
        self.wait(2.0)
        self.title('Incidencia ≠ adyacencia','Mismo grafo, datos diferentes')
        self.play(FadeOut(marks),run_time=.25)
        self.say('A: n × n, vecinos. B: n × m, aristas.','B permite distinguir aristas paralelas.','Fijá el orden; documentá el lazo.','Cambiar el orden no cambia el grafo.',n=30)
        self.wait(2.5)
class EP105(Base):
    def construct(self):
        self.begin('EP105','¿Quién conecta dos mundos?','Ejemplo ilustrativo: dos comunidades')
        col={k:CY if k in 'ABC' else AM for k in SC};n,e,l=make_graph(SC,SE,cols=col);g=graph_group(n,e,l);self.add(g)
        self.note=caption(['Un solo puente: C–D.','No basta contar seguidores.'],y=-2.8,c=CY,n=36);self.add(self.note);self.play(e['C','D'].animate.set_color(WH),run_time=.4)
        self.walk(list('ACDE'),SC,e,CY,.54);self.walk(list('BCDF'),SC,e,AM,.54)
        self.wait(.40)
        self.wait(.8)
        self.title('Red social = grafo','Actores: V  ·  vínculos: E')
        self.say('G = (V, E)','Amistad mutua: no dirigido.','Seguir a alguien: dirigido.',n=35,y=-2.8)
        self.wait(1.9)
        self.title('Centralidad de grado','¿Cuántos contactos directos?')
        self.say('C(v) = gr(v)','Normalizado: gr(v)/(n − 1).','En esta red C y D: 3/5.',n=34,y=-2.45)
        degree={'A':2,'B':2,'C':3,'D':3,'E':2,'F':2}
        numbers={}
        for v,k in degree.items():
            d=T(k,33,WH,b=True).move_to(pt(SC[v])+np.array([0,.63,0])).set_z_index(7);numbers[v]=d
            self.play(FadeIn(d),n[v][0].animate.set_stroke(col[v],6),run_time=.38)
        self.wait(1.5);self.play(FadeOut(VGroup(*numbers.values())),run_time=.25)
        self.title('Centralidad de intermediación','¿Quién conecta trayectos mínimos?')
        self.say('C(v) = Σ  σₛₜ(v) / σₛₜ','Pares {s,t} sin v como extremo.','Aquí C y D: 6 (sin normalizar).',n=32,y=-2.45)
        # Visualize all six unique cross-pair geodesics through C.
        count=L('0 / 6 geodésicas',-.60,32,AM);self.play(FadeIn(count),run_time=.2)
        for i,(s,t) in enumerate(product('AB','DEF'),1):
            route=[s,'C','D']+([t] if t!='D' else [])
            self.walk(route,SC,e,AM,dt=.30)
            new=L(f'{i} / 6 geodésicas por C',-.60,32,AM)
            self.play(FadeOut(count),FadeIn(new),run_time=.20);count=new
        self.wait(1);self.play(FadeOut(count),run_time=.2)
        self.title('Centralidad de cercanía','Distancias cortas hacia los demás')
        self.say('C(v) = (n − 1) / Σ d(v,u)','C y D: 5/7 (red conexa).','En redes desconectadas, ajustar.',n=32,y=-2.45)
        nums=[]
        for u,d in zip('ABDEF',[1,1,1,2,2]):
            route=['C',u] if u in 'ABD' else ['C','D',u]
            self.walk(route,SC,e,CY,dt=.33)
            k=T(d,29,WH,b=True).move_to(pt(SC[u])+np.array([0,.60,0]));nums.append(k);self.play(FadeIn(k),run_time=.23)
        self.wait(1); self.play(FadeOut(VGroup(*nums)),run_time=.2)
        self.title('Comunidades y modularidad','Compará con un modelo nulo')
        self.say('Q = Σ [ Lc/m − (kc/2m)² ]','6 aristas internas · 1 puente','Q = 2[3/7 − (7/14)²] = 5/14','≈ 0,357 para esta partición.',n=31,y=-2.55)
        for a,b in SE:
            color=col[a] if a!='C' or b!='D' else WH
            if (a,b)==('C','D'):color=WH
            self.play(e[a,b].animate.set_color(color),run_time=.26)
        self.wait(2)
        self.say('Lc: aristas internas; kc: suma de grados.','m: total de aristas.','Mayor Q: más concentración interna','respecto del modelo nulo.','No existe umbral universal.',n=30,y=-2.55)
        self.wait(2.8)
