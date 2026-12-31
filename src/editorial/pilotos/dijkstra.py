"""Intellecta EP110 — Dijkstra, silent visual prototype (Manim 0.19)."""
from manim import *
import numpy as np
from heapq import heappop, heappush

config.background_color = "#071A28"
config.frame_width = 9
config.frame_height = 16

BG = "#071A28"
TEAL = "#35E4DE"
AMBER = "#FFC66D"
WHITE = "#F5F8FA"
MUTED = "#9CB8C6"
GRID = "#254455"
MAGENTA = "#F687BE"

# Undirected graph; costs, not physical distances.
P = {"A": (0,-3.4), "B": (-2.85,0.05), "C": (2.8,-2.05),
     "D": (2.8,1.4), "E": (0,3.7)}
W = {("A","B"):8, ("B","E"):5, ("A","C"):2, ("C","D"):3, ("D","E"):4}


def compute_dijkstra():
    """Pure reference calculation provides the actual sequence for animation."""
    adj = {n: [] for n in P}
    for (a,b), w in W.items():
        adj[a].append((b,w))
        adj[b].append((a,w))
    d = {n:float('inf') for n in P}
    pred = {n:None for n in P}
    d['A'] = 0
    remaining = set(P)
    steps = []
    while remaining:
        u = min(remaining, key=lambda n:(d[n],n))
        remaining.remove(u)
        events = []
        for v,w in sorted(adj[u]):
            if v not in remaining:
                continue
            old=d[v]
            candidate=d[u]+w
            if candidate<old:
                d[v]=candidate
                pred[v]=u
                events.append((v,w,old,candidate,True))
            else:
                events.append((v,w,old,candidate,False))
        steps.append((u,events.copy(),d.copy(),pred.copy()))
        if u=='E':
            break
    return d,pred,steps


def point(n):
    return np.array([*P[n],0.])


def txt(s, size=34, col=WHITE, width=7.7):
    m = Text(s, font="DejaVu Sans", font_size=size, color=col, line_spacing=0.85)
    if m.width>width:
        m.scale_to_fit_width(width)
    return m


def headline(s):
    return txt(s, size=52, width=7.8).move_to([0,6.15,0])


def body(s, col=WHITE, y=-5.25, size=38):
    return txt(s,size=size,col=col).move_to([0,y,0])


def edge_key(a,b):
    return (a,b) if (a,b) in W else (b,a)


def swap(old,new,duration=.3):
    return Succession(FadeOut(old,run_time=duration*.4),FadeIn(new,run_time=duration*.6))


def thin_edge(a,b):
    return Line(point(a), point(b), buff=.48, color=GRID, stroke_width=8)


def colored_edge(a,b,color):
    return Line(point(a), point(b), buff=.48, color=color, stroke_width=13)


def cost_label(a,b,w):
    loc=(point(a)+point(b))/2
    # Offset outward; all labels remain visible on phone.
    offset={
        ('A','B'):(-.48,-.18,0),('B','E'):(-.45,.18,0),
        ('A','C'):(.26,-.51,0),('C','D'):(.54,0,0),
        ('D','E'):(.4,.42,0)
    }[(a,b)]
    l=txt(str(w),size=37,col=WHITE)
    box=RoundedRectangle(width=.65,height=.62,corner_radius=.14,color=GRID,stroke_width=2,
                         fill_color=BG,fill_opacity=1)
    return VGroup(box,l).move_to(loc+np.array(offset))


class DijkstraPiloto(Scene):
    def construct(self):
        smallbrand=txt("INTELLECTA",size=23,col=MUTED).move_to([-2.95,7.35,0])
        idx=txt("EP110  •  REDES",size=22,col=MUTED).move_to([2.85,7.35,0])
        h=headline("¿Menos tramos =\nmenor costo?")
        edges={k:thin_edge(*k) for k in W}
        weights={k:cost_label(*k,w) for k,w in W.items()}
        nodes={}
        for n in P:
            circ=Circle(radius=.45,stroke_width=4,color=MUTED,fill_color=BG,fill_opacity=1)
            name=txt(n,size=36)
            nodes[n]=VGroup(circ,name).move_to(point(n))
        nodes["A"][0].set_stroke(TEAL,5)
        nodes["E"][0].set_stroke(AMBER,5)
        for obj in [*weights.values(),*nodes.values()]:
            obj.set_z_index(5)
        self.add(smallbrand,idx,h,*edges.values(),*weights.values(),*nodes.values())
        left=body("2 tramos",AMBER,-4.9,37).shift(LEFT*2.15)
        right=body("3 tramos",TEAL,-4.9,37).shift(RIGHT*2.15)
        sub=body("El costo no es la cantidad de aristas.",MUTED,-6.1,30)
        self.add(left,right)
        # Comparison animation: routes illuminated one edge at a time. This is a
        # contrast of costs, NOT a representation of algorithm execution.
        first=[colored_edge("A","B",AMBER),colored_edge("B","E",AMBER)]
        second=[colored_edge("A","C",TEAL),colored_edge("C","D",TEAL),colored_edge("D","E",TEAL)]
        for m in [*first,*second]:
            m.set_z_index(2)
        # Start drawing immediately, no blank plate or delayed reveal.
        self.play(AnimationGroup(Succession(*[Create(m,run_time=.55) for m in first]),
                                 Succession(*[Create(m,run_time=.37) for m in second]),
                                 lag_ratio=0),run_time=1.2)
        l2=body("8 + 5 = 13",AMBER,-5.55,43).shift(LEFT*2.15)
        r2=body("2 + 3 + 4 = 9",TEAL,-5.55,43).shift(RIGHT*2.15)
        self.play(FadeIn(l2,shift=UP*.15),FadeIn(r2,shift=UP*.15),run_time=.45)
        self.play(FadeIn(sub),run_time=.35)
        self.wait(1.75)
        # Proper Dijkstra execution follows; display tentative d and predecessor.
        h2=headline("Dijkstra:\n¿cómo encuentra el mínimo?")
        cond=body("Pesos no negativos • d(A) = 0",MUTED,-6.5,30)
        self.play(swap(h,h2,.55),FadeOut(VGroup(left,right,l2,r2,sub,*first,*second)),
                  FadeIn(cond),run_time=.55)
        h=h2
        locs={"A":np.array([-1.1,-3.75,0]),"B":np.array([-3.1,-.82,0]),
              "C":np.array([2.8,-2.90,0]),"D":np.array([1.15,.91,0]),"E":np.array([0,4.57,0])}
        def badge(n,d,p):
            val="∞" if d==float('inf') else str(int(d))
            val=txt(f"d={val}"+(f" ← {p}" if p else ""),size=29,col=TEAL if d!=float('inf') else MUTED)
            val.move_to(locs[n])
            val.set_z_index(7)
            return val
        ds={n:0 if n=="A" else float('inf') for n in P}
        pred={n:None for n in P}
        badges={n:badge(n,ds[n],None) for n in P}
        status=body("Elegir menor distancia provisional",WHITE,-4.88,33)
        desc=body("d(v) → min[d(v), d(u) + w]",MUTED,-5.66,33)
        self.play(FadeIn(VGroup(*badges.values())),FadeIn(status),FadeIn(desc),run_time=.4)
        d_end,p_end,steps=compute_dijkstra()
        tree_lines={}
        names=[]
        # Four settled nodes, and target settlement; actual minimal labels.
        for u,events,d_after,p_after in steps:
            names.append(u)
            newstatus=body(f"Fijar {u}: d({u}) = {int(ds[u])}",WHITE,-4.88,36)
            newdesc=body("Menor distancia entre no fijados",MUTED,-5.66,32)
            self.play(swap(status,newstatus,.35),swap(desc,newdesc,.35),
                      nodes[u][0].animate.set_fill(color="#123E43",opacity=1).set_stroke(TEAL,6),
                      run_time=.35)
            status=newstatus;desc=newdesc
            if not events:
                self.wait(.42)
            for v,w,old,cand,changed in events:
                # A bright temporary edge shows which neighbor is evaluated.
                active=colored_edge(u,v,AMBER if not changed else TEAL).set_z_index(2)
                result=f"{int(ds[u])} + {w} = {int(cand)}"
                rhs=f" → d({v}) = {int(cand)}" if changed else f" ≥ {int(old)}: sin cambio"
                detail=body(result+rhs,TEAL if changed else AMBER,-5.66,32)
                self.play(Create(active),swap(desc,detail,.39),run_time=.39)
                desc=detail
                if changed:
                    ds[v]=cand; pred[v]=u
                    newbadge=badge(v,cand,u)
                    anim=[swap(badges[v],newbadge,.3)]
                    badges[v]=newbadge
                    if v in tree_lines:
                        anim.append(FadeOut(tree_lines[v]))
                    persistent=colored_edge(u,v,"#2D8788").set_z_index(1)
                    anim.extend([FadeIn(persistent),FadeOut(active)])
                    self.play(*anim,run_time=.3)
                    tree_lines[v]=persistent
                else:
                    self.wait(.44)
                    self.play(FadeOut(active),run_time=.2)
                self.wait(.38)
            assert ds==d_after and pred==p_after
        # Target settled. Show path reconstructed by predecessors, not by
        # arbitrary geometry or the fewest edge count.
        h3=headline("Ruta óptima:\nA → C → D → E")
        newstatus=body("E ya está fijado: costo 9",TEAL,-4.88,38)
        newdesc=body("Retroceder por los predecesores",MUTED,-5.66,31)
        self.play(swap(h,h3,.5),swap(status,newstatus,.5),swap(desc,newdesc,.5),run_time=.5)
        h=h3;status=newstatus;desc=newdesc
        self.play(*[FadeOut(m) for m in tree_lines.values()],run_time=.25)
        # Recover route backwards; then draw forwards for final readability.
        chain=["E"]
        while p_end[chain[-1]] is not None:
            chain.append(p_end[chain[-1]])
        back=[]
        for a,b in zip(chain,chain[1:]):
            link=colored_edge(a,b,TEAL).set_z_index(2)
            back.append(link)
            self.play(Create(link),run_time=.31)
        self.play(swap(desc,body("2 + 3 + 4 = 9 < 13",TEAL,-5.66,42),.45),run_time=.45)
        self.wait(1.75)
