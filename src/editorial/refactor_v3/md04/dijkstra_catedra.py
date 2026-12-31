"""Intellecta EP110: exact graph and algorithm trace from authorized Clase 3 PDF, pages 16–26.
Only original graph drawing and explanatory text; do not distribute source PDF."""
from manim import *
import numpy as np

config.background_color="#071A28"
config.frame_width=9
config.frame_height=16
BG="#071A28"; TEAL="#35E4DE"; AMBER="#FFC66D"; WHITE="#F5F8FA"; MUTED="#9CB8C6"; GRID="#254455"
P={1:(-.1,-3.18),2:(-2.72,-1.75),3:(2.65,-2.3),4:(2.65,1.28),5:(-2.67,.9),6:(-2.65,3.84),7:(.93,3.8)}
W={(1,3):30,(1,2):13,(2,5):10,(2,4):50,(3,5):5,(3,4):9,(4,5):45,
   (4,7):11,(5,7):27,(5,6):41,(6,7):32}
OFF={(1,3):(.38,-.45),(1,2):(-.38,-.43),(2,5):(-.52,0),
     (2,4):(-1.04,-.65),(3,5):(.97,-.52),(3,4):(.52,0),
     (4,5):(.18,.48),(4,7):(.52,.18),(5,7):(-.14,.4),
     (5,6):(-.52,0),(6,7):(0,.47)}

def trace():
    adj={v:[] for v in P}
    for (u,v),w in W.items():
        adj[u].append((v,w));adj[v].append((u,w))
    L={v:float('inf') for v in P}; pred={v:None for v in P};L[1]=0
    S=set();steps=[]
    while 7 not in S:
        u=min((v for v in P if v not in S),key=lambda v:(L[v],v))
        S.add(u);events=[]
        for v,w in sorted(adj[u]):
            if v in S:continue
            before=L[v];candidate=L[u]+w; change=candidate<before
            if change:L[v]=candidate;pred[v]=u
            events.append((v,w,before,candidate,change))
        steps.append((u,events,L.copy(),pred.copy()))
    return L,pred,steps

def vn(v):
    return "v"+str(v).translate(str.maketrans("1234567","₁₂₃₄₅₆₇"))

def pt(v):
    return np.array([*P[v],0.0])
def T(s,size=32,color=WHITE,width=7.8):
    o=Text(str(s),font="DejaVu Sans",font_size=size,color=color,line_spacing=.86)
    if o.width>width:o.scale_to_fit_width(width)
    return o
def title(a,b):
    return VGroup(T(a,49,WHITE),T(b,46,TEAL)).arrange(DOWN,buff=.13).move_to([0,6.25,0])
def label(s,y,size=36,col=WHITE):
    return T(s,size,col).move_to([0,y,0])
def swap(old,new,duration=.3):
    return Succession(FadeOut(old,run_time=duration*.40),FadeIn(new,run_time=duration*.60))
def edge(a,b,color=GRID,thick=6):
    return Line(pt(a),pt(b),buff=.34,color=color,stroke_width=thick)
def weight(a,b,w):
    x,y=OFF[(a,b)];p=(pt(a)+pt(b))/2+np.array([x,y,0])
    rect=RoundedRectangle(width=.70,height=.52,corner_radius=.10,color=GRID,stroke_width=2,fill_color=BG,fill_opacity=1)
    return VGroup(rect,T(w,31)).move_to(p).set_z_index(7)

class EP110(Scene):
    def pulse(self,a,b,c,run=.4,thick=10):
        line=edge(a,b,c,thick).set_z_index(3)
        dot=Dot(pt(a),radius=.10,color=c).set_z_index(8)
        halo=Dot(pt(a),radius=.21,color=c,fill_opacity=.22).set_z_index(8)
        self.add(dot,halo)
        self.play(Create(line),dot.animate.move_to(pt(b)),halo.animate.move_to(pt(b)),run_time=run,rate_func=linear)
        self.remove(dot,halo)
        return line
    def construct(self):
        brand=T("INTELLECTA",22,MUTED).move_to([-2.96,7.42,0])
        ident=T("EP110  •  DIJKSTRA",21,MUTED).move_to([2.64,7.42,0])
        h=title("¿Cinco tramos","más baratos que tres?")
        static={k:edge(*k) for k in W}
        weights={k:weight(*k,w) for k,w in W.items()}
        nodes={}
        for v in P:
            circle=Circle(radius=.34,stroke_width=4,color=MUTED,fill_color=BG,fill_opacity=1)
            name=T(vn(v),32)
            nodes[v]=VGroup(circle,name).move_to(pt(v)).set_z_index(6)
        nodes[1][0].set_stroke(TEAL,6);nodes[7][0].set_stroke(AMBER,6)
        self.add(brand,ident,h,*static.values(),*weights.values(),*nodes.values())
        left=label("3 aristas", -4.45,38,AMBER).shift(LEFT*2)
        right=label("5 aristas",-4.45,38,TEAL).shift(RIGHT*2)
        self.add(left,right)
        a1=[]
        for a,b in zip([1,3,4],[3,4,7]):
            a1.append(self.pulse(a,b,AMBER,.36))
        c1=VGroup(T("30 + 9 + 11",29,AMBER,width=3.7),T("50",58,AMBER)).arrange(DOWN,buff=.14).move_to([-2.0,-5.56,0])
        self.play(FadeIn(c1),run_time=.25)
        self.wait(.35)
        self.play(FadeOut(VGroup(*a1)),run_time=.18)
        a2=[]
        for a,b in zip([1,2,5,3,4],[2,5,3,4,7]):
            a2.append(self.pulse(a,b,TEAL,.31))
        c2=VGroup(T("13 + 10 + 5 + 9 + 11",29,TEAL,width=3.72),T("48",58,TEAL)).arrange(DOWN,buff=.14).move_to([2.0,-5.56,0])
        hook=label("¡Más aristas, menor peso total!",-6.75,34,WHITE)
        self.play(FadeIn(c2),FadeIn(hook),run_time=.28)
        self.wait(.90)
        # Introduce actual algorithm, separately from route comparison.
        h2=title("Dijkstra","Fijar el menor L fuera de S")
        self.play(swap(h,h2,.55),FadeOut(VGroup(left,right,c1,c2,hook,*a2)),run_time=.55)
        h=h2
        # compact table, L/P matching class notation. Fixed header = filled teal.
        xs={v:-2.57+(v-1)*1.00 for v in P}
        ys={'v':-5.03,'L':-5.70,'P':-6.36}
        col_head={};dist_text={};pred_text={}
        rows=VGroup()
        for field,y in ys.items():
            rows.add(T(field,29,MUTED).move_to([-3.59,y,0]))
        # separators, rows rendered large and legible. Graph dominates above.
        for y in [-5.40,-6.03]:
            rows.add(Line([-4.04,y,0],[3.94,y,0],stroke_width=2,color=GRID))
        for v in P:
            col_head[v]=T(vn(v),30,MUTED).move_to([xs[v],ys['v'],0])
            dist_text[v]=T("0" if v==1 else "∞",36,TEAL if v==1 else MUTED).move_to([xs[v],ys['L'],0])
            pred_text[v]=T("—",30,MUTED).move_to([xs[v],ys['P'],0])
        fixedline=label("S = ∅ • pesos no negativos",-7.02,30,MUTED)
        status=label("L(v₁)=0; las otras etiquetas son ∞",-4.16,34,WHITE)
        self.play(FadeIn(rows),FadeIn(VGroup(*col_head.values(),*dist_text.values(),*pred_text.values())),
                  FadeIn(fixedline),FadeIn(status),run_time=.40)
        self.wait(1.45)
        # Full relaxation rule and P convention (not shown in shorter pilot).
        hh=title("Relajar una arista","L(v) ← min{L(v), L(u)+W(u,v)}")
        ns=label("P(v) ← u solo si baja L(v)",-4.16,33,WHITE)
        self.play(swap(h,hh,.4),swap(status,ns,.4),run_time=.4)
        h=hh;status=ns
        self.wait(2.30)
        hh=title("Dijkstra","Fijar el menor L fuera de S")
        self.play(swap(h,hh,.35),run_time=.35);h=hh
        ds={v:0 if v==1 else float('inf') for v in P};pred={v:None for v in P}
        fixed=[];tree={}
        L_end,P_end,steps=trace()
        for u,events,d_after,p_after in steps:
            fixed.append(u)
            # Settling is distinct from relaxation and predecessor tracing.
            ns=label(f"Fijar {vn(u)}: L = {int(ds[u])}",-4.16,37,TEAL)
            nf=label("S = {"+", ".join(vn(v) for v in fixed)+"}",-7.02,29,TEAL)
            self.play(swap(status,ns,.28),swap(fixedline,nf,.28),
                      nodes[u][0].animate.set_fill("#123E43",opacity=1).set_stroke(TEAL,6),
                      col_head[u].animate.set_color(TEAL),run_time=.28)
            status=ns;fixedline=nf
            self.wait(.70)
            for v,w,before,cand,change in events:
                btxt="∞" if before==float('inf') else str(int(before))
                if before==float('inf'):
                    msg=f"{vn(v)}: {int(ds[u])} + {w} = {int(cand)} < ∞"
                else:
                    msg=f"{vn(v)}: {int(ds[u])} + {w} = {int(cand)} {'<' if change else '≥'} {btxt}"
                ns=label(msg,-4.16,34,TEAL if change else AMBER)
                line=edge(u,v,TEAL if change else AMBER,11).set_z_index(3)
                dot=Dot(pt(u),radius=.12,color=TEAL if change else AMBER).set_z_index(9)
                halo=Dot(pt(u),radius=.23,color=TEAL if change else AMBER,fill_opacity=.25).set_z_index(9)
                self.add(dot,halo)
                self.play(swap(status,ns,.48),Create(line),dot.animate.move_to(pt(v)),halo.animate.move_to(pt(v)),run_time=.48)
                self.remove(dot,halo);status=ns
                self.wait(.39)
                if change:
                    nd=T(int(cand),36,TEAL).move_to([xs[v],ys['L'],0])
                    npred=T(vn(u),30,TEAL).move_to([xs[v],ys['P'],0])
                    persistent=edge(u,v,"#28797C",8).set_z_index(2)
                    anim=[swap(dist_text[v],nd,.28),swap(pred_text[v],npred,.28),FadeOut(line),FadeIn(persistent)]
                    if v in tree: anim.append(FadeOut(tree[v]))
                    self.play(*anim,run_time=.28)
                    dist_text[v]=nd;pred_text[v]=npred;tree[v]=persistent;ds[v]=cand;pred[v]=u
                else:
                    self.play(FadeOut(line),run_time=.28)
                self.wait(.77 if (u,v) in ((5,3),(5,4),(3,4),(4,7),(7,6)) else .53)
                if (u,v)==(5,3):
                    hh=title("Mejor camino","30 → 28: mejora real")
                    self.play(swap(h,hh,.28),run_time=.28);h=hh
                    self.wait(.40)
                if (u,v)==(3,4):
                    hh=title("Nueva mejora","63 → 37")
                    self.play(swap(h,hh,.28),run_time=.28);h=hh
                    self.wait(.40)
            assert ds==d_after and pred==p_after
        # Course stops after the final v7 neighbor update (v6 remains tentative).
        hh=title("Destino fijado","L(v₇) = 48")
        ns=label("v₆ sigue provisional: L(v₆)=64",-4.16,33,MUTED)
        self.play(swap(h,hh,.38),swap(status,ns,.38),*[FadeOut(m) for m in tree.values()],run_time=.38)
        h=hh;status=ns
        self.wait(1.10)
        # Path reconstruction P(v) backwards; visual pulses run from target.
        reverse=[7]
        while P_end[reverse[-1]] is not None: reverse.append(P_end[reverse[-1]])
        hh=title("Recuperar la ruta","Seguir P hacia atrás")
        self.play(swap(h,hh,.35),run_time=.35);h=hh
        for a,b in zip(reverse,reverse[1:]):
            self.pulse(a,b,TEAL,.25)
        hh=title("Ruta mínima","Costo total = 48")
        ns=label("v₁ → v₂ → v₅ → v₃ → v₄ → v₇",-4.16,36,TEAL)
        nf=label("13 + 10 + 5 + 9 + 11 = 48",-7.02,34,TEAL)
        self.play(swap(h,hh,.44),swap(status,ns,.44),swap(fixedline,nf,.44),run_time=.44)
        self.wait(2.20)
