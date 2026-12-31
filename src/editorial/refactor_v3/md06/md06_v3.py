"""MD06 MST/Prim/Kruskal; dynamic Manim previews, original weighted graph."""
from manim import *
from network_data import *
import numpy as np

config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG="#071A28"; CY="#35E4DE"; AM="#FFC66D"; WH="#F5F8FA"; SOFT="#A4BDC8"; GRID="#355567"; PK="#FF82B3"; DARK="#0C2A38"
config.background_color=BG
P={k:np.array(v,float) for k,v in {"A":(-3.48,.82,0),"B":(-.95,3.64,0),"C":(-.95,-1.82,0),"D":(2.56,3.64,0),"E":(3.12,-1.82,0)}.items()}
# Crossings are not vertices. Labels use their own offset and opaque fill.
LP={
("A","B"):(-2.42,2.55,0),("A","C"):(-2.60,-.54,0),("B","C"):(-1.35,.85,0),
("B","D"):(.86,3.99,0),("C","D"):(.42,.08,0),("C","E"):(1.15,-2.12,0),("D","E"):(3.28,.9,0),("B","E"):(.14,2.12,0)}
palette=[CY,SOFT,PK,AM,"#A3D9A5"]

def T(s,size=32,col=WH,bold=False,maxw=8.15):
    a=Text(s,font="DejaVu Sans",font_size=size,color=col,weight="BOLD" if bold else "NORMAL")
    if a.width>maxw:a.scale_to_fit_width(maxw)
    return a
def label(s,y,size=32,col=WH,bold=False,x=0,maxw=8.15):return T(s,size,col,bold,maxw).move_to([x,y,0])
def pill(s,pos,col=SOFT,size=30,w=.58,h=.56):
    r=RoundedRectangle(width=w,height=h,corner_radius=.12,fill_color=BG,fill_opacity=1,stroke_color=col,stroke_width=2).move_to(pos)
    a=T(s,size,col,True,maxw=w-.13).move_to(pos)
    return VGroup(r,a)

class GraphView:
    def __init__(self,edges=E):
        self.edges=tuple(edges)
        self.lines={}
        self.weights={}
        self.nodes={}
        self.letters={}
        for e in self.edges:
            self.lines[e]=Line(P[e[0]],P[e[1]],color=GRID,stroke_width=3.2)
            self.weights[e]=pill(str(W[e]),np.array(LP[e]),SOFT,29)
        for v in V:
            self.nodes[v]=Circle(radius=.34,color=SOFT,stroke_width=3,fill_color=BG,fill_opacity=1).move_to(P[v])
            self.letters[v]=T(v,34,WH,True).move_to(P[v])
        self.all=VGroup(*self.lines.values(),*self.weights.values(),*self.nodes.values(),*self.letters.values())
    def color(self,e,col,width=5):
        self.lines[e].set_stroke(col,width=width)
        self.weights[e][0].set_stroke(SOFT if col==GRID else col,width=2.2 if col==GRID else 2.7)
        self.weights[e][1].set_color(SOFT if col==GRID else col)
    def color_node(self,v,col,filled=False):
        self.nodes[v].set_stroke(col,width=4)
        self.nodes[v].set_fill(DARK if filled else BG,opacity=1)
    def reset(self):
        for e in self.edges:self.color(e,GRID,3.2);self.weights[e][0].set_stroke(SOFT,width=2);self.weights[e][1].set_color(SOFT)
        for v in V:self.color_node(v,SOFT)
    def edge_anim(self,s,e,col=AM,duration=.62,traveler=True,start=None):
        assert e in self.lines
        u,v=e
        if start==v:u,v=v,u
        dot=Dot(P[u],radius=.10,color=col)
        objs=[self.lines[e].animate.set_stroke(col,width=7 if col==AM else 5.4),self.weights[e][0].animate.set_stroke(col,width=3),self.weights[e][1].animate.set_color(col)]
        if traveler:
            s.add(dot);objs+= [dot.animate.move_to(P[v])]
        s.play(*objs,run_time=duration,rate_func=linear);s.remove(dot)
    def mark(self,edges,col=AM):
        for e in edges:self.color(e,col,7 if col==AM else 5.6)
    def node_set(self,S):
        for v in V:self.color_node(v,AM if v in S else SOFT,v in S)
    def components(self,parts):
        for i,part in enumerate(parts):
            for v in part:self.color_node(v,palette[i%len(palette)],True)
    def set_fade(self,chosen):
        for e in self.edges:
            if e not in chosen:
                self.lines[e].set_stroke(GRID,width=2.6,opacity=.22);self.weights[e].set_opacity(.35)
            else:
                self.lines[e].set_stroke(opacity=1);self.weights[e].set_opacity(1)

class Base(Scene):
    ep=""
    def brand(self):
        self.brand_m=VGroup(label("INTELLECTA  /  "+self.ep,7.18,22,CY,True,x=-2.33),label("GRAFOS PONDERADOS",7.18,21,SOFT,True,x=2.47,maxw=3.8))
        self.add(self.brand_m)
    def header(self,title,sub):
        o=VGroup(label(title,6.05,43,WH,True),label(sub,4.76,25,SOFT,True))
        self.add(o);return o
    def clearpart(self):
        self.remove(*[o for o in self.mobjects if o is not self.brand_m])
    def swap(self,old,new,dt=.0):
        if old is not None:self.remove(old)
        self.add(new)
        if dt:self.wait(dt)
        return new
    def foot(self,s,y=-6.25,col=SOFT,size=26):
        return label(s,y,size,col,True)
    def cost(self,total,y=-5.25):
        return VGroup(label("COSTO TOTAL",y+.50,22,SOFT,True),label(str(total),y-.12,57,AM,True))

class EP115(Base):
    ep="EP115"
    def construct(self):
        self.brand();self.compare();self.clearpart();self.minimum();self.clearpart();self.routes();self.clearpart();self.forest()
    def compare(self):
        self.header("¿Cómo conectar todo\ngastando menos?","5 VÉRTICES • DISTINTOS RECUBRIDORES")
        g=GraphView();self.add(g.all)
        n=label("Árbol 1  ·  4 aristas", -3.15,32,CY,True);self.add(n)
        chosen=[];cost=self.cost(0);self.add(cost)
        for e in TREE12:
            g.edge_anim(self,e,AM,.68)
            chosen.append(e);g.node_set(set(sum([list(f) for f in chosen],[])))
            cost=self.swap(cost,self.cost(wt(chosen)))
        self.wait(1.05)
        first=label("Árbol 1: 12", -3.15,34,CY,True)
        self.remove(n);self.add(first)
        g.reset();second=label("Árbol 2", -3.94,34,WH,True);self.add(second)
        chosen=[];cost=self.swap(cost,self.cost(0))
        for e in TREE15:
            g.edge_anim(self,e,AM,.63);chosen.append(e);g.node_set(set(sum([list(f) for f in chosen],[])));cost=self.swap(cost,self.cost(wt(chosen)))
        self.add(self.foot("Ambos conectan a todos sin ciclos."))
        self.wait(2.10)
    def minimum(self):
        self.header("El costo óptimo\nes todavía menor","ÁRBOL RECUBRIDOR MINIMAL (MST)")
        g=GraphView();self.add(g.all)
        cost=self.cost(0)
        eq=label("W(T) = suma de los pesos", -3.22,31,WH,True)
        self.add(cost,eq); chosen=[]
        for e in MST:
            g.edge_anim(self,e,AM,.76)
            chosen.append(e);g.node_set(set(sum([list(f) for f in chosen],[])))
            self.remove(eq);eq=label(" + ".join(str(W[f]) for f in chosen)+"  =  "+str(wt(chosen)), -3.22,37,AM,True)
            self.add(eq);cost=self.swap(cost,self.cost(wt(chosen)))
        g.set_fade(MST)
        n=label("|E(T)| = n−1 = 4   •   sin ciclos", -4.13,29,WH,True);self.add(n,self.foot("Prim y Kruskal alcanzan este mínimo."))
        self.wait(3.0)
    def routes(self):
        self.header("¿Es lo mismo que\nla ruta más corta?","MST ≠ ÁRBOL DE CAMINOS MÍNIMOS")
        g=GraphView();g.mark(MST);g.node_set(V);self.add(g.all)
        self.add(label("MST: costo total 11",-3.14,35,AM,True))
        g.edge_anim(self,("A","C"),CY,.9,start="A")
        g.edge_anim(self,("B","C"),CY,.9,start="C")
        l=label("En el árbol: A–C–B = 3+2 = 5",-4.04,32,CY,True);self.add(l)
        g.edge_anim(self,("A","B"),PK,1.05,start="A")
        self.add(label("En el grafo: A–B = 4",-4.98,37,PK,True))
        self.add(self.foot("Minimizar la red no minimiza cada ruta."))
        self.wait(3.15)
    def forest(self):
        self.header("¿Y si la red\nestá desconectada?","OTRO GRAFO • DOS COMPONENTES")
        forest=(("A","C"),("B","C"),("D","E"))
        g=GraphView(forest);g.mark(forest);g.components([("A","B","C"),("D","E")]);self.add(g.all)
        self.play(Indicate(g.nodes["A"],color=CY),Indicate(g.nodes["D"],color=SOFT),run_time=.65)
        self.add(label("ABC   |   DE", -3.24,42,WH,True))
        self.add(label("No existe recubridor global.",-4.27,32,PK,True))
        self.add(label("Bosque mínimo por componentes.",-5.30,32,AM,True))
        self.wait(3)

class EP116(Base):
    ep="EP116"
    def construct(self):
        self.brand();self.main_prim();self.clearpart();self.course_variant()
    def main_prim(self):
        self.header("¿Por qué Prim no elige\nsiempre el menor costo?","PRIM • VARIANTE CLÁSICA DESDE A")
        g=GraphView();self.add(g.all)
        g.node_set({"A"});g.color(("D","E"),GRID,3.2)
        state=label("S = {A}",-3.07,38,WH,True);self.add(state)
        cand=None;result=None;cost=self.cost(0,-5.83);self.add(cost)
        chosen=[]
        _,steps=prim(root="A")
        for i,(old,cs,e,new,acc) in enumerate(steps):
            # Keep exactly the crossing edges highlighted, not previous candidates.
            for f in E:
                if f not in chosen:g.color(f,CY if f in cs else GRID,5 if f in cs else 3.2)
            line="Corte: "+"  ·  ".join("".join(f)+":"+str(W[f]) for f in cs)
            cand=self.swap(cand,label(line,-3.89,30,CY,True))
            if i==0:result=self.swap(result,label("DE:1 no cruza el corte.",-4.56,28,SOFT))
            else:result=self.swap(result,label("Elegimos el menor peso del corte.",-4.56,28,SOFT))
            self.wait(.98)
            start=e[0] if e[0] in old else e[1]
            g.edge_anim(self,e,AM,1.02,start=start);chosen.append(e);g.node_set(new)
            state=self.swap(state,label("S = {"+",".join(sorted(new))+"}",-3.07,34,WH,True))
            # After incorporation, the previous cut is no longer current.
            for f in E:
                if f not in chosen:g.color(f,GRID,3.2)
            cand=self.swap(cand,label("Todos los vértices incorporados." if len(new)==len(V) else "Se actualizan S y el costo.",-3.89,27,SOFT,True))
            result=self.swap(result,label("".join(e)+":"+str(W[e])+"   →   incorporar "+next(iter(new-old)), -4.56,29,AM,True))
            cost=self.swap(cost,self.cost(acc,-5.83))
            self.wait(.84)
        for f in E:
            if f not in chosen:g.color(f,GRID,3.2)
        g.set_fade(chosen); self.remove(cand,result)
        self.add(label("AC:3 + BC:2 + BD:5 + DE:1 = 11",-3.85,31,AM,True),label("4 aristas • un nodo nuevo por arista",-4.52,28,WH,True))
        self.add(self.foot("Corte mínimo seguro; no suma rutas.",-6.53))
        self.wait(3.00)
    def course_variant(self):
        self.header("Otra forma de\ninicializar Prim","VARIANTE • INICIO CON ARISTA MÍNIMA")
        g=GraphView();g.mark([("D","E")]);g.node_set({"D","E"});self.add(g.all)
        cost=self.cost(1,-5.83);self.add(cost)
        state=label("S = {D,E}  •  DE:1",-3.08,34,WH,True);self.add(state)
        note=label("Partimos de la arista mínima global.",-3.86,28,CY,True);self.add(note)
        picked,steps=prim(initial_edge=("D","E"))
        for old,cs,e,new,acc in steps:
            for f in E:
                if f not in picked[:picked.index(e)]:g.color(f,CY if f in cs else GRID,5 if f in cs else 3.2)
            note=self.swap(note,label("Corte: "+"  ·  ".join("".join(f)+":"+str(W[f]) for f in cs),-3.86,27,CY,True))
            self.wait(.65)
            g.edge_anim(self,e,AM,.90,start=e[0] if e[0] in old else e[1])
            state=self.swap(state,label("S = {"+",".join(sorted(new))+"}  •  "+"".join(e)+":"+str(W[e]),-3.08,32,WH,True))
            g.node_set(new);cost=self.swap(cost,self.cost(acc,-5.83))
            accepted=set(picked[:picked.index(e)+1])
            for f in E:
                if f not in accepted:g.color(f,GRID,3.2)
            note=self.swap(note,label("Incorporamos "+"".join(e)+":"+str(W[e]),-3.86,29,AM,True))
            self.wait(.65)
        self.remove(note)
        for f in E:
            if f not in picked:g.color(f,GRID,3.2)
        g.set_fade(picked)
        self.add(label("DE:1 + BD:5 + BC:2 + AC:3 = 11",-3.88,30,AM,True))
        self.add(label("El mismo MST con este grafo.",-4.52,30,WH,True))
        self.add(self.foot("Con empates puede cambiar el árbol, no el mínimo.",-6.5,size=23))
        self.wait(3.00)

class EP117(Base):
    ep="EP117"
    def construct(self):
        self.brand();self.teaser();self.clearpart();self.run_kruskal()
    def teaser(self):
        self.header("¿Por qué rechazamos\nuna conexión barata?","ADELANTO • LA ARISTA AB CIERRA UN CICLO")
        g=GraphView();g.mark([("D","E"),("B","C"),("A","C")]);g.components([("A","B","C"),("D","E")]);g.color(("A","B"),PK,6)
        self.add(g.all)
        d=Dot(P["A"],radius=.11,color=PK);self.add(d)
        for a,b in [("A","B"),("B","C"),("C","A")]:self.play(d.animate.move_to(P[b]),run_time=.55,rate_func=linear)
        self.remove(d)
        self.add(label("A–B–C–A: CICLO",-3.52,40,PK,True))
        self.add(label("AB:4 se rechaza.",-4.43,35,WH,True));self.wait(1)
    def run_kruskal(self):
        self.header("Ordenamos los pesos\ny unimos componentes","KRUSKAL • DESDE CINCO NODOS AISLADOS")
        g=GraphView();g.components([(v,) for v in V]); self.add(g.all)
        order=sorted(E,key=lambda e:(W[e],e))
        row={}
        for i,e in enumerate(order):
            x=-3.45+i*.985
            b=pill("".join(e)+"\n"+str(W[e]),np.array([x,-3.18,0]),SOFT,27,w=.91,h=.87)
            self.add(b);row[e]=b
        state=label("A | B | C | D | E", -4.09,33,WH,True)
        note=label("Orden no decreciente • union-find", -4.83,29,CY,True)
        cost=self.cost(0,-6.05);self.add(state,note,cost)
        self.wait(.83)
        chosen,steps=kruskal()
        for e,accept,parts,total in steps:
            g.color(e,CY,5.4)
            row[e][0].set_stroke(CY,width=3);row[e][1].set_color(CY)
            note=self.swap(note,label("Evaluar "+"".join(e)+":"+str(W[e]),-4.83,31,CY,True))
            self.wait(.7)
            if accept:
                g.edge_anim(self,e,AM,.95)
                row[e][0].set_stroke(AM,width=3);row[e][1].set_color(AM)
                g.components(parts)
                state=self.swap(state,label(" | ".join("".join(p) for p in parts),-4.09,34,WH,True))
                note=self.swap(note,label("Antes: find(u) ≠ find(v)  →  unir",-4.83,28,AM,True))
                cost=self.swap(cost,self.cost(total,-6.05))
            else:
                # Actual AB cycle in the partial forest (A–C–B already selected).
                g.color(e,PK,7);row[e][0].set_stroke(PK,width=3);row[e][1].set_color(PK)
                pulse=Dot(P["A"],radius=.11,color=PK);self.add(pulse)
                for v in ["B","C","A"]:self.play(pulse.animate.move_to(P[v]),run_time=.36,rate_func=linear)
                self.remove(pulse);note=self.swap(note,label("find(A) = find(B): ciclo, rechazar AB",-4.83,26,PK,True))
                self.wait(1.05)
            self.wait(.80)
        g.set_fade(chosen)
        self.remove(state,note)
        final1=label("Una componente • n−1 = 4 aristas",-4.08,30,WH,True)
        final2=label("1 + 2 + 3 + 5 = 11",-4.79,36,AM,True)
        self.add(final1,final2)
        self.wait(2.0)
        self.remove(cost,*row.values(),final1,final2);self.add(label("Prim crece una componente.",-3.32,31,CY,True),label("Kruskal une varias.",-3.99,31,CY,True),label("Mismo objetivo: W(T*) = 11",-4.83,38,AM,True),self.foot("Con empates pueden existir varios MST.",-6.06))
        self.wait(3.25)
