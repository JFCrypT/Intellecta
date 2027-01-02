from manim import *
import numpy as np,json
from pathlib import Path
config.frame_width=9
config.frame_height=16
config.pixel_width=1080
config.pixel_height=1920
config.frame_rate=30
config.background_color="#091B29"
C="#50E8E5"; A="#FFBA63"; P="#F89AD8"; W="#F8FAFC"; S="#A2B5C7"; G="#17384A"; R="#FD7281"
FONT="Inter"
BENCH=json.loads(Path(__file__).with_name("benchmark.json").read_text())['results']
PY=BENCH["CPython loop"]["median_ms"]; RS=BENCH["Rust -O"]["median_ms"]; NP=BENCH["NumPy dot"]["median_ms"]
def txt(s,sz=40,color=W,bold=False,font=FONT):
    z=Text(s,font=font,font_size=sz,color=color,weight=BOLD if bold else NORMAL,line_spacing=0.8)
    if z.width>7.55:z.scale_to_fit_width(7.55)
    return z
def at(s,y,sz=40,col=W,b=False): return txt(s,sz,col,b).move_to([0,y,0])
def panel(w,h,y,fill="#102B3A"):
    return RoundedRectangle(width=w,height=h,corner_radius=.22,stroke_color=G,stroke_width=2,fill_color=fill,fill_opacity=1).move_to([0,y,0])
def header(title,sub):
    return VGroup(at(title,5.66,56,W,True),at(sub,4.5,28,S))
def code(lines,y,col,sz=29):
    rows=[Text(s.lstrip(),font="DejaVu Sans Mono",font_size=sz,color=c,disable_ligatures=True) for s,c in lines]
    texts=VGroup(*rows).arrange(DOWN,aligned_edge=LEFT,buff=.13)
    unit=Text("00000000",font="DejaVu Sans Mono",font_size=sz,disable_ligatures=True).width/8
    for row,(raw,_) in zip(rows,lines): row.shift(RIGHT*unit*(len(raw)-len(raw.lstrip())))
    texts.move_to([0,y,0])
    if texts.width>7.0:texts.scale_to_fit_width(7.0)
    b=panel(7.6,texts.height+.55,y)
    label=txt(col,28,C if col=="PYTHON" else A,True).next_to(b,UP,buff=.15).align_to(b,LEFT)
    return VGroup(b,texts,label)
def clear(scene,objs): scene.play(FadeOut(objs,shift=UP*.10),run_time=.45)
def chip(label,color,x,y):
    body=RoundedRectangle(width=2.65,height=1.25,corner_radius=.18,stroke_color=color,stroke_width=3,fill_color="#11384B",fill_opacity=1).move_to([x,y,0])
    pins=VGroup(*[Line([x-1.5,y+i*.22,0],[x-1.33,y+i*.22,0],color=color,stroke_width=2) for i in range(-2,3)],*[Line([x+1.33,y+i*.22,0],[x+1.50,y+i*.22,0],color=color,stroke_width=2) for i in range(-2,3)])
    return VGroup(body,pins,txt(label,34,color,True).move_to(body))
class ES004(Scene):
    def construct(self):
        brand=txt("I N T E L L E C T A",24,C,True).move_to([-2.35,7.3,0])
        tag=txt("ES004  /  PROGRAMACIÓN",17,S).move_to([2.25,7.3,0])
        line=Line([-3.9,6.98,0],[3.9,6.98,0],color=G,stroke_width=2)
        self.add(brand,tag,line)
        # 1. Opening is complete at frame zero; data packets actually flow.
        h=header("¿Rust o Python?","¿Con qué lenguaje se construye la IA?")
        py=chip("Python",C,-2.0,1.7);rs=chip("Rust",A,2.0,1.7)
        dst=chip("IA",P,0,-1.3)
        pa=Arrow(py[0].get_bottom(),dst[0].get_top()+LEFT*.72,buff=.08,color=C,stroke_width=4)
        ra=Arrow(rs[0].get_bottom(),dst[0].get_top()+RIGHT*.72,buff=.08,color=A,stroke_width=4)
        post1=at('Tunguz: «AGI ... Python»',3.45,34,C,True)
        post2=at('Musk: «Rust»',-3.0,42,A,True)
        cite=at("Intercambio de 2023, fuente CNCF", -4.0,24,S)
        group=VGroup(h,py,rs,dst,pa,ra,post1,post2,cite)
        self.add(group)
        dots=VGroup(Dot(pa.get_start(),radius=.12,color=C),Dot(ra.get_start(),radius=.12,color=A))
        self.add(dots)
        for _ in range(3):
            self.play(MoveAlongPath(dots[0],pa),MoveAlongPath(dots[1],ra),run_time=1.5,rate_func=linear)
            dots[0].move_to(pa.get_start());dots[1].move_to(ra.get_start())
        result0=at(f"{PY/RS:.1f}× en nuestra prueba".replace(".",","),-5.05,43,A,True)
        self.play(Indicate(post2,color=A),FadeIn(result0,scale=.7),run_time=1.1);self.wait(2.5)
        clear(self,VGroup(group,dots,result0))
        # 2. Actual dot product toy example, products pass into accumulator.
        h=header("La misma operación","Producto escalar: multiplicar y sumar")
        nums=[1,2,3]; nums2=[4,5,6]; xs=[-2.45,0,2.45]
        v1=VGroup(*[VGroup(Square(1.14,color=C,fill_opacity=.14),txt(str(a),45,C,True)).move_to([x,2.65,0]) for x,a in zip(xs,nums)])
        v2=VGroup(*[VGroup(Square(1.14,color=A,fill_opacity=.14),txt(str(b),45,A,True)).move_to([x,.65,0]) for x,b in zip(xs,nums2)])
        mul=VGroup(*[txt("×",35,S).move_to([x,1.65,0]) for x in xs])
        self.play(FadeIn(h),LaggedStart(*[FadeIn(o,shift=DOWN*.2) for o in (v1,v2,mul)],lag_ratio=.15),run_time=1)
        eq=at("1×4 + 2×5 + 3×6", -1.3,42,W,True); self.play(Write(eq),run_time=1.4)
        products=VGroup(*[txt(str(a*b),45,P,True).move_to([x,-2.4,0]) for x,a,b in zip(xs,nums,nums2)])
        total=at("32", -4.2,75,C,True); target=panel(4.0,1.45,-4.2)
        self.play(*[TransformFromCopy(VGroup(v1[i],v2[i]),products[i]) for i in range(3)],run_time=2)
        self.play(FadeIn(target),* [p.animate.move_to([0,-4.2,0]).set_opacity(0) for p in products],run_time=1.2)
        self.play(FadeIn(total,scale=.7),run_time=.6);self.wait(3.1)
        clear(self,VGroup(h,v1,v2,mul,eq,products,total,target))
        # 3. Actual valid equivalent loops, show each important line.
        h=header("Mismo algoritmo","Sintaxis y tipos: no cambia la matemática")
        a=code([("def dot(x, y):",C),("    assert len(x) == len(y)",S),("    s = 0.0",W),("    for a, b in zip(x, y):",W),("        s += a*b",A),("    return s",W)],2.05,"PYTHON",29)
        b=code([("fn dot(x: &[f64], y: &[f64]) -> f64 {",C),("    assert_eq!(x.len(), y.len());",S),("    let mut s = 0.0;",W),("    for (&a,&b) in x.iter().zip(y) {",W),("        s += a*b;",A),("    }",W),("    s",W),("}",W)],-1.9,"RUST",26)
        self.play(FadeIn(h),FadeIn(a,shift=DOWN*.2),run_time=1)
        self.play(FadeIn(b,shift=UP*.2),run_time=1.2)
        rect1=SurroundingRectangle(a[1][4],color=A,buff=.05,stroke_width=0,fill_color=A,fill_opacity=.12)
        rect2=SurroundingRectangle(b[1][4],color=A,buff=.05,stroke_width=0,fill_color=A,fill_opacity=.12)
        self.play(Create(rect1),Create(rect2),run_time=.8)
        desc=at("&[f64] = referencia a una porción de datos", -4.75,27,S)
        desc2=at("mut = variable modificable", -5.42,31,C,True)
        self.play(FadeIn(desc),FadeIn(desc2),run_time=.8)
        self.play(rect1.animate.become(SurroundingRectangle(a[1][0],color=C,buff=.05,stroke_width=0,fill_color=C,fill_opacity=.12)),rect2.animate.become(SurroundingRectangle(b[1][0],color=C,buff=.05,stroke_width=0,fill_color=C,fill_opacity=.12)),run_time=1.2);self.wait(1.0)
        self.play(rect1.animate.become(SurroundingRectangle(a[1][2],color=A,buff=.05,stroke_width=0,fill_color=A,fill_opacity=.12)),rect2.animate.become(SurroundingRectangle(b[1][2],color=A,buff=.05,stroke_width=0,fill_color=A,fill_opacity=.12)),run_time=1.2);self.wait(1.0)
        self.play(rect1.animate.become(SurroundingRectangle(a[1][4],color=P,buff=.05,stroke_width=0,fill_color=P,fill_opacity=.12)),rect2.animate.become(SurroundingRectangle(b[1][4],color=P,buff=.05,stroke_width=0,fill_color=P,fill_opacity=.12)),run_time=1.2);self.wait(1.5)
        clear(self,VGroup(h,a,b,rect1,rect2,desc,desc2))
        # 4. Bench results; bar lengths proportional to times, no false race.
        h=header("1.000.000 de elementos","Misma CPU / mismo resultado / 1 núcleo")
        self.play(FadeIn(h),run_time=.35)
        labels=[]; bars=[]; vals=[]
        for y,label,time,col in [(2.9,"Python puro",PY,C),(.9,"Rust optimizado",RS,A)]:
            l=txt(label,35,col,True).move_to([-1.9,y+.56,0]); baseline=Line([-3.65,y,0],[3.12,y,0],stroke_width=12,color=G)
            width=6.77*time/PY; bar=Rectangle(width=width,height=.30,stroke_width=0,fill_color=col,fill_opacity=1).move_to([-3.65+width/2,y,0])
            v=at(f"{time:.2f} ms".replace(".",","),y-.6,43,col,True)
            self.add(l,baseline);self.play(GrowFromEdge(bar,LEFT),run_time=1.0);self.play(FadeIn(v),run_time=.35)
            labels.extend([l,baseline]);bars.append(bar);vals.append(v)
        result=at(f"{PY/RS:.1f}× más rápido".replace(".",","),-1.5,56,A,True)
        foot=at("Mediana de 15 pruebas; 3 calentamientos", -2.6,29,S)
        same=at("Mismo resultado: −21,781829833984375", -3.4,28,W,True)
        self.play(FadeIn(result,scale=.8),FadeIn(foot),FadeIn(same),run_time=.8)
        self.wait(7.05)
        # 5. Rehook and third control; bars remain linear.
        newh=header("Pero hay un tercer resultado","Python también usa código nativo")
        self.play(Transform(h,newh),FadeOut(VGroup(result,foot,same)),run_time=.6)
        y=-1.12; l=txt("Python + NumPy",35,P,True).move_to([-1.8,y+.56,0]); base=Line([-3.65,y,0],[3.12,y,0],stroke_width=12,color=G)
        width=6.77*NP/PY; bar=Rectangle(width=width,height=.3,stroke_width=0,fill_color=P,fill_opacity=1).move_to([-3.65+width/2,y,0])
        v=at(f"{NP:.2f} ms".replace(".",","),y-.6,43,P,True)
        self.play(FadeIn(l),FadeIn(base),GrowFromEdge(bar,LEFT),FadeIn(v),run_time=1.1)
        note=at("np.dot(x, y)",-3,43,P,True);n2=at("Rutina nativa optimizada", -3.8,32,W,True)
        self.play(FadeIn(note),FadeIn(n2),run_time=.5);self.wait(7.35)
        clear(self,VGroup(h,*labels,*bars,*vals,l,base,bar,v,note,n2))
        # 6. Ownership: vector heap object persists; ownership arrow moves.
        h=header("¿Qué distingue a Rust?","Propiedad y préstamo de memoria")
        memory=panel(5.9,1.35,.7); data=VGroup(*[VGroup(Square(.8,color=C,fill_opacity=.2),txt(str(i),29,C,True)) for i in (1,2,3,4,5)]).arrange(RIGHT,buff=.12).move_to(memory)
        owner_a=chip("a",A,-2,3.0); owner_b=chip("b",P,2,3.0)
        arr=Arrow(owner_a.get_bottom(),memory.get_top()+LEFT*.8,buff=.08,color=A)
        cap=at("let a = vec![1, 2, 3, 4, 5];",-1.2,31,W)
        self.play(FadeIn(h),FadeIn(memory),FadeIn(data),FadeIn(owner_a),Create(arr),FadeIn(cap),run_time=1.0)
        move=at("let b = a;",-2.15,37,A,True)
        arr2=Arrow(owner_b.get_bottom(),memory.get_top()+RIGHT*.8,buff=.08,color=P)
        cross=Cross(owner_a,stroke_color=R,stroke_width=6)
        self.play(FadeIn(move),FadeIn(owner_b),Transform(arr,arr2),Create(cross),run_time=1.6)
        invalid=at("a deja de ser válida; el vector sigue ahí",-3.1,27,S)
        self.play(FadeIn(invalid),run_time=.4)
        borrow=chip("r = &b",C,-2,3.0).scale(.87).move_to([-2,3.0,0])
        br=DashedLine(borrow.get_right(),owner_b.get_left(),color=C,stroke_width=3)
        rn=at("let r = &b;  // préstamo", -4.6,31,C,True)
        self.play(FadeOut(owner_a),FadeOut(cross),FadeIn(borrow),Create(br),FadeIn(rn),run_time=1.4)
        self.wait(6.8)
        clear(self,VGroup(h,memory,data,owner_a,owner_b,arr,cap,move,cross,invalid,borrow,br,rn))
        # 7. Applied case: service, not the model.
        h=header("De la teoría a una API","Anthropic: migración Python → Rust")
        old=chip("Python",C,-2,2.5); new=chip("Rust",A,2,2.5)
        ar=Arrow(old.get_right(),new.get_left(),color=S,buff=.06)
        service=chip("API",P,0,.35);arr1=Arrow(new.get_bottom(),service.get_top(),color=A)
        packet=Dot(ar.get_start(),color=C,radius=.13)
        self.play(FadeIn(h),FadeIn(old),FadeIn(new),Create(ar),FadeIn(service),Create(arr1),run_time=1)
        self.add(packet);self.play(MoveAlongPath(packet,ar),run_time=1.2)
        self.play(MoveAlongPath(packet,arr1),run_time=1.0)
        figures=VGroup(at("−70% CPU por solicitud",-1.2,46,A,True),at("−20% mediana hasta primer token",-2.1,34,C,True),at("Informe de Anthropic (2026)",-2.8,26,S))
        self.play(LaggedStart(*[FadeIn(x,shift=UP*.15) for x in figures],lag_ratio=.22),run_time=1.5)
        close=at("Python y Rust pueden complementarse.",-4.0,39,W,True)
        caution=at("Una API no es una AGI.",-4.85,30,S)
        self.play(FadeIn(close),FadeIn(caution),run_time=.8);self.wait(6.25)
