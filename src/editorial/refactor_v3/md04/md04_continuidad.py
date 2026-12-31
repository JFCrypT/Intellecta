"""Original Manim redesign MD04 EP109 + EP111, class model preserved."""
from dijkstra_catedra import *
from itertools import combinations

def common(scene,ep,header):
    brand=T("INTELLECTA",22,MUTED).move_to([-2.96,7.42,0])
    ident=T(ep,22,MUTED).move_to([2.64,7.42,0])
    static={k:edge(*k) for k in W}
    weights={k:weight(*k,w) for k,w in W.items()}
    nodes={}
    for v in P:
        circle=Circle(radius=.34,stroke_width=4,color=MUTED,fill_color=BG,fill_opacity=1)
        name=T(vn(v),32)
        nodes[v]=VGroup(circle,name).move_to(pt(v)).set_z_index(6)
    nodes[1][0].set_stroke(TEAL,6);nodes[7][0].set_stroke(AMBER,6)
    scene.add(brand,ident,header,*static.values(),*weights.values(),*nodes.values())
    return static,weights,nodes

def group_text(lines, y=-5.15, col=WHITE, size=35, width=7.6,buff=.23):
    return VGroup(*[T(line,size,col,width) for line in lines]).arrange(DOWN,buff=buff).move_to([0,y,0])

class GraphBeat(Scene):
    def pulse(self,a,b,color,run_time=.45):
        line=edge(a,b,color,11).set_z_index(3)
        dot=Dot(pt(a),radius=.13,color=color).set_z_index(9)
        glow=Dot(pt(a),radius=.23,color=color,fill_opacity=.22).set_z_index(9)
        self.add(dot,glow)
        self.play(Create(line),dot.animate.move_to(pt(b)),glow.animate.move_to(pt(b)),run_time=run_time,rate_func=linear)
        self.remove(dot,glow)
        return line
    def path(self,route,col,run=.4):
        return [self.pulse(a,b,col,run) for a,b in zip(route,route[1:])]

class EP109(GraphBeat):
    def construct(self):
        h=title("¿Menos tramos","significa menor costo?")
        static,weights,nodes=common(self,"EP109 • GRAFOS",h)
        l=label("3 aristas", -4.45,37,AMBER).shift(LEFT*2)
        r=label("5 aristas", -4.45,37,TEAL).shift(RIGHT*2)
        self.add(l,r)
        a=self.path([1,3,4,7],AMBER,.39)
        c1=VGroup(T("30 + 9 + 11",30,AMBER,width=3.70),T("50",62,AMBER)).arrange(DOWN,buff=.15).move_to([-2,-5.56,0])
        self.play(FadeIn(c1),run_time=.26)
        self.wait(.25);self.play(FadeOut(VGroup(*a)),run_time=.2)
        b=self.path([1,2,5,3,4,7],TEAL,.31)
        c2=VGroup(T("13 + 10 + 5 + 9 + 11",29,TEAL,width=3.72),T("48",62,TEAL)).arrange(DOWN,buff=.15).move_to([2,-5.56,0])
        note=label("Más aristas, menor costo total", -6.72,33,WHITE)
        self.play(FadeIn(c2),FadeIn(note),run_time=.28)
        self.wait(1.3)
        h2=title("Grafo ponderado","w: E → ℝ")
        self.play(swap(h,h2,.45),FadeOut(VGroup(*b,l,r,c1,c2,note)),run_time=.45);h=h2
        sub=group_text(["Cada arista tiene un peso.","Distancia · tiempo · costo · latencia"],-5.15,WHITE,34)
        self.play(FadeIn(sub),run_time=.32)
        # Values highlighted in place, each one belongs to exactly one edge.
        for k in [(1,2),(2,5),(3,5)]:
            self.play(Indicate(weights[k],color=TEAL,scale_factor=1.18),run_time=.55)
        self.wait(.75)
        hh=title("Peso total del grafo","Suma de todas sus aristas")
        nsub=group_text(["W(G) = Σ w(e)","En este grafo: W(G) = 273"],-5.3,TEAL,39)
        self.play(swap(h,hh,.35),swap(sub,nsub,.35),run_time=.35);h=hh;sub=nsub
        for k in W:
            self.play(Indicate(weights[k],color=AMBER,scale_factor=1.13),run_time=.12)
        self.wait(1.25)
        hh=title("Peso de un camino","Sumar solo sus aristas")
        nsub=group_text(["W(C) = Σ w(e),   e ∈ C","Recorremos de v₁ a v₇"],-5.03,WHITE,33)
        self.play(swap(h,hh,.4),swap(sub,nsub,.4),run_time=.4);h=hh;sub=nsub
        running=label("0",-6.47,48,TEAL);self.play(FadeIn(running),run_time=.15)
        acc=0;path=[]
        for a,b in zip([1,2,5,3,4],[2,5,3,4,7]):
            path.append(self.pulse(a,b,TEAL,.5))
            w=W.get((a,b),W.get((b,a)));new=label(f"{acc} + {w} = {acc+w}",-6.47,45,TEAL)
            acc+=w
            self.play(swap(running,new,.25),run_time=.25);running=new
            self.wait(.36)
        assert acc==48
        self.wait(.8)
        hh=title("Distancia ponderada","El menor peso entre dos nodos")
        nsub=group_text(["d(v₁,v₇) = min W(C) = 48","La cantidad de aristas no es el costo."],-5.15,WHITE,35)
        self.play(swap(h,hh,.45),swap(sub,nsub,.45),FadeOut(running),run_time=.45);h=hh;sub=nsub
        self.wait(2.5)
        # Original v1.1 directed counterexample, not part of the class graph.
        hh=title("¿Y si hay peso negativo?","Dijkstra exige w(e) ≥ 0")
        self.play(swap(h,hh,.45),FadeOut(VGroup(*static.values(),*weights.values(),*nodes.values(),*path,sub)),run_time=.45);h=hh
        dcoords={'A':np.array([-2.6,-1.1,0]),'B':np.array([2.6,-1.1,0]),'C':np.array([0,2.9,0])}
        dnodes={k:VGroup(Circle(radius=.40,color=MUTED,stroke_width=4,fill_color=BG,fill_opacity=1),T(k,34)).move_to(v).set_z_index(7)
                for k,v in dcoords.items()}
        neg_edges=[('A','B',2),('A','C',5),('C','B',-4)]
        arrows={};wl={}
        for a,b,w in neg_edges:
            d=dcoords[b]-dcoords[a];unit=d/np.linalg.norm(d)
            start=dcoords[a]+unit*.43;end=dcoords[b]-unit*.43
            arrows[a,b]=Arrow(start,end,buff=0,color=GRID,stroke_width=7,max_tip_length_to_length_ratio=.12).set_z_index(3)
            midpoint=(start+end)/2
            off=np.array([0,-.46,0]) if (a,b)==('A','B') else np.array([-.40,.33,0]) if (a,b)==('A','C') else np.array([.45,.30,0])
            wl[a,b]=T(str(w).replace('-','−'),38,AMBER if w<0 else WHITE).move_to(midpoint+off).set_z_index(6)
        self.play(FadeIn(VGroup(*dnodes.values(),*arrows.values(),*wl.values())),run_time=.42)
        ns=label("Contraejemplo adicional dirigido",-3.1,29,MUTED)
        stat=label("A→B cuesta 2",-4.1,44,AMBER)
        self.play(FadeIn(ns),FadeIn(stat),arrows['A','B'].animate.set_color(AMBER),run_time=.4)
        self.wait(1.1)
        new=label("A→C→B: 5 − 4 = 1",-4.1,43,TEAL)
        self.play(swap(stat,new,.35),arrows['A','C'].animate.set_color(TEAL),run_time=.35)
        stat=new
        self.play(arrows['C','B'].animate.set_color(TEAL),run_time=.43)
        detail=group_text(["Fijar B=2 antes que C=5 falla.","Usar un algoritmo apto para negativos."],-5.45,WHITE,32)
        self.play(FadeIn(detail),run_time=.32)
        self.wait(2.6)
        tail=label("Pesos no negativos → Dijkstra",-6.85,32,TEAL)
        self.play(FadeIn(tail),run_time=.3);self.wait(1.7)

class EP111(GraphBeat):
    def construct(self):
        h=title("Costo 48","¿pero por dónde llegamos?")
        static,weights,nodes=common(self,"EP111 • RUTA",h)
        L,Pr,steps=trace()
        for v in [1,2,5,3,4,7]:nodes[v][0].set_fill("#123E43",opacity=1).set_stroke(TEAL,5)
        xs={v:-2.57+(v-1)*1.00 for v in P};ys={'v':-5.03,'L':-5.70,'P':-6.36}
        rows=VGroup()
        for field,y in ys.items():rows.add(T(field,29,MUTED).move_to([-3.59,y,0]))
        for y in [-5.4,-6.03]:rows.add(Line([-4.04,y,0],[3.94,y,0],stroke_width=2,color=GRID))
        data=VGroup()
        fixed=[1,2,5,3,4,7]
        for v in P:
            data.add(T(vn(v),30,TEAL if v in fixed else MUTED).move_to([xs[v],ys['v'],0]))
            data.add(T(L[v],36,TEAL if v in fixed else MUTED).move_to([xs[v],ys['L'],0]))
            data.add(T(vn(Pr[v]) if Pr[v] else "—",30,TEAL if v in fixed else MUTED).move_to([xs[v],ys['P'],0]))
        status=label("Seguí P desde el destino v₇",-4.16,35,WHITE)
        lower=label("v₆: 64 todavía provisional",-7.02,30,MUTED)
        self.add(rows,data,status,lower)
        # Immediate action: read predecessor chain backwards.
        reverse=[7]
        while Pr[reverse[-1]] is not None:reverse.append(Pr[reverse[-1]])
        trail=[]
        for a,b in zip(reverse,reverse[1:]):
            trail.append(self.pulse(a,b,TEAL,.56))
            ns=label(f"P({vn(a)}) = {vn(b)}",-4.16,38,TEAL)
            self.play(swap(status,ns,.20),run_time=.20);status=ns
            self.play(Indicate(nodes[b],color=TEAL,scale_factor=1.08),run_time=.15)
        ns=label("v₇ → v₄ → v₃ → v₅ → v₂ → v₁",-4.16,35,TEAL)
        self.play(swap(status,ns,.32),run_time=.32);status=ns
        self.wait(1.1)
        hh=title("Invertimos la lista","Ahora de origen a destino")
        self.play(swap(h,hh,.4),FadeOut(VGroup(*trail)),run_time=.4);h=hh
        ns=label("v₁ → v₂ → v₅ → v₃ → v₄ → v₇",-4.16,35,TEAL)
        self.play(swap(status,ns,.3),run_time=.3);status=ns
        fwd=list(reversed(reverse));acc=0;trail=[]
        for a,b in zip(fwd,fwd[1:]):
            trail.append(self.pulse(a,b,TEAL,.54))
            w=W.get((a,b),W.get((b,a)));nf=label(f"Peso acumulado: {acc} + {w} = {acc+w}",-7.02,30,WHITE);acc+=w
            self.play(swap(lower,nf,.24),run_time=.24);lower=nf;self.wait(.17)
        assert acc==48
        nf=label("13 + 10 + 5 + 9 + 11 = 48",-7.02,34,TEAL)
        self.play(swap(lower,nf,.3),run_time=.3);lower=nf;self.wait(1.4)
        hh=title("¿Cuándo cambia P?","Solo si mejora L")
        ns=label("v₃: L pasa de 30 a 28",-4.16,35,WHITE)
        self.play(swap(h,hh,.35),swap(status,ns,.35),FadeOut(VGroup(*trail)),run_time=.35);h=hh;status=ns
        # Explicit replay of old predecessor and updated predecessor.
        a=self.pulse(1,3,AMBER,.55)
        nf=label("Antes: P(v₃) = v₁ (L = 30)",-7.02,33,AMBER)
        self.play(swap(lower,nf,.30),run_time=.30);lower=nf;self.wait(.8)
        self.play(FadeOut(a),run_time=.20)
        b=self.pulse(5,3,TEAL,.55)
        nf=label("Ahora: P(v₃) = v₅ (23 + 5 = 28)",-7.02,31,TEAL)
        self.play(swap(lower,nf,.30),run_time=.30);lower=nf;self.wait(1.3)
        ns=label("Si los costos empatan, P no cambia",-4.16,33,WHITE)
        nf=label("Puede existir más de un camino óptimo.",-7.02,30,MUTED)
        self.play(swap(status,ns,.4),swap(lower,nf,.4),FadeOut(b),run_time=.4);status=ns;lower=nf
        self.wait(2.0)
        hh=title("No confundir","Camino mínimo ≠ árbol mínimo")
        ns=label("Dijkstra minimiza desde v₁",-4.16,34,WHITE)
        nf=label("Con destino v₇, v₆ aún provisional",-7.02,31,MUTED)
        self.play(swap(h,hh,.4),swap(status,ns,.4),swap(lower,nf,.4),run_time=.4);h=hh;status=ns;lower=nf
        self.wait(1.1)
        # Continue as a separate clearly-labeled extension to build full SPT.
        self.play(FadeOut(VGroup(data,rows)),run_time=.35)
        nodes[6][0].set_fill("#123E43",opacity=1).set_stroke(TEAL,5)
        ns=label("Si continuamos y fijamos v₆=64",-4.16,33,WHITE)
        nf=group_text(["Árbol de caminos mínimos desde v₁","Peso total de sus aristas: 89"],-5.77,TEAL,35)
        self.play(swap(status,ns,.4),swap(lower,nf,.4),run_time=.4);status=ns;lower=nf
        spt=[self.pulse(a,b,TEAL,.30) for a,b in [(1,2),(2,5),(5,3),(3,4),(4,7),(5,6)]]
        self.wait(1.2)
        hh=title("Árbol recubridor mínimo","Minimiza suma global")
        ns=label("Sustituye el enlace v₅–v₆ (41)",-4.16,33,WHITE)
        nf=group_text(["por v₇–v₆ (32).","Peso total del árbol: 80 < 89"],-5.77,AMBER,35)
        self.play(swap(h,hh,.4),swap(status,ns,.4),swap(lower,nf,.4),FadeOut(VGroup(*spt)),run_time=.4);h=hh;status=ns;lower=nf
        mst=[self.pulse(a,b,AMBER,.30) for a,b in [(1,2),(2,5),(5,3),(3,4),(4,7),(7,6)]]
        self.wait(1.6)
        hh=title("Objetivos diferentes","Ruta desde origen ≠ costo global")
        ns=label("Caso general: un destino inalcanzable",-4.16,32,WHITE)
        nf=group_text(["Si no quedan candidatos finitos y L(z)=∞,","no existe un camino al destino z."],-5.77,MUTED,32)
        self.play(swap(h,hh,.4),swap(status,ns,.4),swap(lower,nf,.4),run_time=.4);h=hh
        self.wait(2)
