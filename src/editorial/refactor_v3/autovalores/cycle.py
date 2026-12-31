"""Refactor editorial v3: Manim previews EP054–56; silent, 9:16.
Preserves approved v2 EP054 geometry and original data in source/eigen.py."""
from eigen_approved_pilot import *

P=np.array([[1.,-1.],[1.,1.]])/np.sqrt(2)
D=np.diag([4.,2.])
QH=np.array([[0.,1.],[1.,0.]])
QP=np.ones((2,2))
J=np.array([[2.,1.],[0.,2.]])

def lines_at(data,y, gap=.64, size=30):
    return VGroup(*[at(s,0,y-i*gap,size,col,bold) for i,(s,col,bold) in enumerate(data)])

def numbered_matrix(entries,name,size=37,colors=None):
    rows=[]
    for i,row in enumerate(entries):
        cells=[]
        for j,x in enumerate(row):
            color=WH if colors is None else colors[i][j]
            cells.append(text(str(x),size,color,True).move_to([(j-(len(row)-1)/2)*1.55,((len(entries)-1)/2-i)*.77,0]))
        rows+=cells
    vals=VGroup(*rows); left=vals.get_left()[0]-.19;right=vals.get_right()[0]+.19
    high=vals.get_top()[1]+.15;low=vals.get_bottom()[1]-.15
    l=VMobject(color=SOFT,stroke_width=3).set_points_as_corners([[left+.15,high,0],[left,high,0],[left,low,0],[left+.15,low,0]])
    r=VMobject(color=SOFT,stroke_width=3).set_points_as_corners([[right-.15,high,0],[right,high,0],[right,low,0],[right-.15,low,0]])
    g=VGroup(vals,l,r)
    if name:g=VGroup(text(name,size,SOFT,True),g).arrange(RIGHT,buff=.24)
    return g

class EP054(EigenPilot):
    def construct(self):
        self.add(at("INTELLECTA  /  EP054",-2.36,7.2,22,CY,True),at("ÁLGEBRA LINEAL",2.52,7.2,21,SOFT,True))
        self.scene_one(); self.scene_two(); self.scene_three(); self.normalized(); self.scene_four()
    def normalized(self):
        h=header("¿Y si cambiamos\nel tamaño del vector?","NORMALIZACIÓN  •  MISMA RECTA PROPIA")
        g,p=plane(lim=4.2,scale=.87)
        diag=Line(p((-4,-4)),p((4,4)),color=AM,stroke_width=2.8,stroke_opacity=.4)
        # Representatives c*v for nonzero c; do not cross zero as an eigenvector.
        c=ValueTracker(.25)
        ref=arr(p,v1,AM,.35)
        a=always_redraw(lambda:arr(p,c.get_value()*v1,WH))
        im=always_redraw(lambda:arr(p,4*c.get_value()*v1,AM))
        ez=at("v₁ = (1, 1),   ‖v₁‖ = √2",0,-3.56,32,WH,True)
        eq=at("A(cv₁) = 4(cv₁),   c ≠ 0",0,-4.36,34,AM,True)
        note=at("La escala no cambia el autovalor λ = 4.",0,-5.08,27,WH)
        current=always_redraw(lambda:at("c = "+f"{c.get_value():.3f}".replace(".",","),0,-5.85,28,SOFT,True))
        self.add(h,g,diag,ref,a,im,ez,eq,note,current)
        self.play(c.animate.set_value(.95),run_time=2.05,rate_func=linear)
        self.play(c.animate.set_value(1/np.sqrt(2)),run_time=1.25,rate_func=smooth)
        unit=at("v̂₁ = v₁/‖v₁‖ = (1,1)/√2",0,-6.38,27,CY,True)
        self.play(FadeIn(unit),run_time=.3)
        self.wait(1.6)
        self.remove(h,g,diag,ref,a,im,ez,eq,note,current,unit)

class BaseCycle(Scene):
    ep=""
    def start(self):
        self.brand=VGroup(at("INTELLECTA  /  "+self.ep,-2.36,7.2,22,CY,True),at("ÁLGEBRA LINEAL",2.52,7.2,21,SOFT,True))
        self.add(self.brand)
    def clear_scene(self):
        self.remove(*[m for m in self.mobjects if m is not self.brand])
    def add_header(self,title,sub):
        self.add(header(title,sub))
    def replace(self,old,new,dur=.42):
        self.play(FadeOut(old),run_time=dur/2)
        self.play(FadeIn(new),run_time=dur/2)
    def code_lines(self,items,center_y):
        g=VGroup(*[Text(s,font="DejaVu Sans Mono",font_size=26,color=col) for s,col in items]).arrange(DOWN,aligned_edge=LEFT,buff=.18)
        if g.width>7.8:g.scale_to_fit_width(7.8)
        g.move_to([0,center_y,0])
        return g

class EP055(BaseCycle):
    ep="EP055"
    def construct(self):
        self.start(); self.roots();self.clear_scene();self.nullspace(4);self.clear_scene();self.nullspace(2);self.clear_scene()
        self.diagonalize();self.clear_scene();self.defective();self.clear_scene();self.software()
    def roots(self):
        self.add_header("¿Dónde aparecen\nlos autovalores?","LOS CEROS DE UN POLINOMIO")
        ax=Axes(x_range=[0,6,1],y_range=[-2,9,2],x_length=7.2,y_length=6.45,
                tips=False,axis_config={"color":SOFT,"stroke_width":2},x_axis_config={"include_numbers":False},y_axis_config={"include_numbers":False}).move_to([0,.65,0])
        tick=VGroup(*[text(str(k),21,SOFT).next_to(ax.c2p(k,0),DOWN,.16) for k in range(7)],
                    text("λ",24,WH,True).next_to(ax.c2p(6,0),UP,.17),
                    text("p(λ)",24,CY,True).next_to(ax.c2p(0,8.5),RIGHT,.13))
        f=lambda t:t*t-6*t+8
        target=ax.plot(f,x_range=[0,6],color=CY,stroke_width=2.2).set_stroke(opacity=.35).set_fill(opacity=0)
        marker=ValueTracker(.0)
        tr=always_redraw(lambda:ax.plot(f,x_range=[0,max(.002,marker.get_value())],color=CY,stroke_width=4.5))
        point=always_redraw(lambda:Dot(ax.c2p(marker.get_value(),f(marker.get_value())),radius=.105,color=AM))
        m=numbered_matrix([["3","1"],["1","3"]],"A =",26).move_to([-2.24,-3.71,0])
        det=at("det(A − λI) = 0",1.4,-3.71,30,WH,True,width=5.03)
        below=at("Buscamos cuándo A − λI es singular.",0,-4.93,29,WH)
        self.add(ax,tick,target,tr,point,m,det,below)
        self.play(marker.animate.set_value(2),run_time=1.7,rate_func=linear)
        z1=Dot(ax.c2p(2,0),radius=.13,color=AM); self.add(z1)
        n1=at("λ = 2",ax.c2p(2,0)[0],ax.c2p(2,0)[1]+.45,24,AM,True);self.add(n1)
        self.play(marker.animate.set_value(4),run_time=1.55,rate_func=linear)
        z2=Dot(ax.c2p(4,0),radius=.13,color=AM);self.add(z2)
        n2=at("λ = 4",ax.c2p(4,0)[0],ax.c2p(4,0)[1]+.45,24,AM,True);self.add(n2)
        self.play(marker.animate.set_value(6),run_time=1.25,rate_func=linear)
        self.play(FadeOut(m),FadeOut(det),FadeOut(below),run_time=.2)
        expr=VGroup(numbered_matrix([["3−λ","1"],["1","3−λ"]],"A−λI =",29).move_to([0,-3.65,0]),
                    at("det = (3−λ)² − 1",0,-4.72,31,WH,True),
                    at("= λ² − 6λ + 8",0,-5.32,32,CY,True),
                    at("= (λ−4)(λ−2) = 0",0,-5.94,32,AM,True))
        for x in expr:
            self.play(FadeIn(x),run_time=.35);self.wait(.30)
        self.wait(1.9)
    def nullspace(self,lam):
        a=VGroup()
        col=AM if lam==4 else CY
        actual=v1 if lam==4 else v2
        label="−vₓ + vᵧ = 0" if lam==4 else "vₓ + vᵧ = 0"
        self.add_header(f"λ = {lam}: encontramos\nla dirección propia","RESOLVEMOS EL SISTEMA HOMOGÉNEO")
        g,p=plane(lim=3,scale=1.03,c=np.array([0.,.86,0]))
        line=Line(p(-2.9*actual),p(2.9*actual),color=col,stroke_width=3,stroke_opacity=.45)
        s=ValueTracker(.28)
        arrow=always_redraw(lambda:arr(p,s.get_value()*actual,col))
        m=numbered_matrix((A-lam*I).astype(int).tolist(),f"A−{lam}I =",27).move_to([-1.5,-3.22,0])
        form=at(f"(A−{lam}I)v = 0",1.76,-3.22,27,WH,True,width=4.2)
        # Normalized representative indicated after line geometry.
        self.add(g,line,arrow,m,form)
        self.play(s.animate.set_value(2.60),run_time=2.6,rate_func=linear)
        eq=at(label,0,-4.48,38,col,True)
        self.play(FadeIn(eq),s.animate.set_value(1),run_time=1.15,rate_func=smooth)
        val="v₁ = (1, 1)" if lam==4 else "v₂ = (−1, 1)"
        final=at(val,0,-5.18,36,col,True)
        self.play(FadeIn(final),run_time=.3)
        self.add(at("Toda solución no nula de esa recta es válida.",0,-5.9,25,SOFT))
        self.wait(1.4)
    def diagonalize(self):
        self.add_header("¿Cómo se elimina\nla mezcla de coordenadas?","BASE DE AUTOVECTORES INDEPENDIENTES")
        g,p=plane(4.2,.87,np.array([0.,.70,0]))
        theta=ValueTracker(0)
        axis=VGroup(*[always_redraw(lambda v=v,col=col:Arrow(p((-3.8*rot(theta.get_value())@v)),p((3.8*rot(theta.get_value())@v)),buff=0,color=col,stroke_width=3.5,tip_length=.17)) for v,col in [(np.array([1,0]),AM),(np.array([0,1]),CY)]])
        # A acts on the rotated unit basis; eigenbasis at θ=45° makes images parallel.
        images=VGroup(*[always_redraw(lambda v=v,col=col:arr(p,A@rot(theta.get_value())@v,col)) for v,col in [(np.array([1,0]),AM),(np.array([0,1]),CY)]])
        self.add(g,axis,images,at("Rotación de la base: θ = 45° al final",0,-3.12,26,SOFT))
        self.play(theta.animate.set_value(PI/4),run_time=3.1,rate_func=linear)
        pp=numbered_matrix([["1","−1"],["1","1"]],"P = 1/√2 ·",26,[[AM,CY],[AM,CY]]).scale(.88).move_to([-1.95,-4.0,0])
        dd=numbered_matrix([["4","0"],["0","2"]],"D =",29,[[AM,SOFT],[SOFT,CY]]).scale(.95).move_to([2.38,-4.0,0])
        self.play(FadeIn(pp),FadeIn(dd),run_time=.4)
        eq=at("D = P⁻¹AP = PᵀAP",0,-5.30,41,WH,True)
        self.play(FadeIn(eq),run_time=.35)
        self.add(at("P ortogonal: P⁻¹ = Pᵀ.",0,-5.98,28,AM,True))
        self.add(at("Las columnas de P son unitarias.",0,-6.50,25,SOFT))
        self.wait(2.35)
    def defective(self):
        self.add_header("¿Hay siempre suficientes\nautovectores?","NO  •  EJEMPLO NO DIAGONALIZABLE")
        g,p=plane(3,1.05,np.array([0.,.80,0]))
        s=ValueTracker(0)
        ex=np.array([1.,0.]);ey=np.array([0.,1.])
        mm=lambda:I+s.get_value()*(J-I)
        aa=always_redraw(lambda:arr(p,mm()@ex,AM))
        bb=always_redraw(lambda:arr(p,mm()@ey,PK))
        line=Line(p((-3,0)),p((3,0)),color=AM,stroke_width=3,stroke_opacity=.4)
        self.add(g,line,arr(p,ex,AM,.3),arr(p,ey,PK,.3),aa,bb)
        m=numbered_matrix([[2,1],[0,2]],"J =",29).move_to([0,-3.38,0]);self.add(m)
        self.play(s.animate.set_value(1),run_time=2.6,rate_func=linear)
        poly=at("p(λ) = (2−λ)²",0,-4.46,33,WH,True);self.play(FadeIn(poly),run_time=.35)
        null=at("dim ker(J − 2I) = 1",0,-5.15,35,AM,True);self.play(FadeIn(null),run_time=.35)
        self.add(at("λ = 2 tiene multiplicidad 2,\npero solo una dirección propia.",0,-6.0,27,WH,True))
        self.wait(2.4)
    def software(self):
        self.add_header("Verificá el cálculo\ncon software","NUMPY  •  GNU OCTAVE")
        p=self.code_lines([("import numpy as np",SOFT),("A = np.array([[3.,1.],[1.,3.]])",WH),("w, V = np.linalg.eigh(A)",CY),("np.allclose(A@V, V@np.diag(w))",AM)],2.66)
        o=self.code_lines([("A = [3 1; 1 3];",WH),("[V,D] = eig(A);",CY),("norm(A*V - V*D)",AM)],-1.13)
        self.add(at("PYTHON / NumPy",0,3.92,28,CY,True))
        for a in p:self.play(FadeIn(a),run_time=.19)
        self.add(at("Autovalores: [2, 4]   |   True",0,1.28,30,AM,True))
        self.wait(1.25)
        self.add(at("GNU OCTAVE",0,.29,28,CY,True))
        for a in o:self.play(FadeIn(a),run_time=.22)
        self.add(at("D diagonal; orden no garantizado.",0,-2.43,30,AM,True))
        self.add(at("AV = VD",0,-3.55,46,WH,True))
        self.add(at("Los autovectores son las columnas de V.",0,-4.55,29,SOFT,True))
        self.wait(4.2)

class EP056(BaseCycle):
    ep="EP056"
    def construct(self):
        self.start();self.rotate_ellipse();self.clear_scene();self.matrix_form();self.clear_scene();self.substitution();self.clear_scene();self.canonical();self.clear_scene();self.hyperbola();self.clear_scene();self.parabola()
    def rotate_ellipse(self):
        self.add_header("¿Una elipse inclinada\npuede quedar alineada?","ROTAMOS LOS EJES, NO LA ELIPSE")
        g,p=plane(3.05,1.12,np.array([0.,.65,0]))
        g[14].set_opacity(0); g[15].set_opacity(0)
        original_labels=VGroup(at("x",3.23,.36,22,SOFT,True),at("y",-.26,3.87,22,SOFT,True))
        t=np.linspace(0,TAU,320)
        xy=np.column_stack((np.sqrt(2)*np.cos(t),2*np.sin(t)))@P.T
        # Curve is fixed in original coordinates. Only axes u,v rotate.
        curve=trace(p,xy,CY,4.2)
        a=ValueTracker(0)
        axes=VGroup(*[always_redraw(lambda v=v,col=col:Arrow(p(-2.8*rot(a.get_value())@v),p(2.8*rot(a.get_value())@v),buff=0,color=col,stroke_width=3,tip_length=.17)) for v,col in [(np.array([1,0]),AM),(np.array([0,1]),PK)]])
        uvlabels=VGroup(always_redraw(lambda: text("u",27,AM,True).move_to(p(2.58*rot(a.get_value())@np.array([1,0]))+RIGHT*.30)),
                        always_redraw(lambda: text("v",27,PK,True).move_to(p(2.58*rot(a.get_value())@np.array([0,1]))+RIGHT*.24+UP*.11)))
        phi=ValueTracker(0)
        fixed=Dot(p(P@np.array([np.sqrt(2),0])),color=WH,radius=.095)
        self.add(g,original_labels,curve,axes,uvlabels,fixed)
        q=at("3x² + 2xy + 3y² = 8",0,-3.46,38,WH,True);self.add(q)
        val=always_redraw(lambda:at("θ = "+str(round(np.degrees(a.get_value())))+"°",0,-4.34,42,AM,True))
        self.add(val,at("La curva y el punto permanecen fijos.",0,-5.25,29,SOFT,True))
        self.play(a.animate.set_value(PI/4),run_time=3.9,rate_func=linear)
        # True principal axes stretch from origin to ellipse extremal points.
        semi=VGroup(arr(p,P@np.array([np.sqrt(2),0]),AM),arr(p,P@np.array([0,2]),PK))
        self.play(FadeIn(semi),run_time=.3)
        self.add(at("Los autovectores indican los ejes principales.",0,-6.23,27,WH,True))
        self.wait(1.6)
    def matrix_form(self):
        self.add_header("El término cruzado\nse puede eliminar","FORMA CUADRÁTICA • MATRIZ SIMÉTRICA")
        # Separate matrix presentation from curve to keep notation prominent.
        expr=at("ax² + bxy + cy² = xᵀQx",0,3.65,39,WH,True)
        q=numbered_matrix([["a","b/2"],["b/2","c"]],"Q =",37,[[WH,CY],[CY,WH]]).move_to([0,2.18,0])
        pair=at("xy + yx = 2xy",0,.48,37,CY,True)
        self.add(expr,q)
        self.play(FadeIn(pair),run_time=.38)
        special=numbered_matrix([[3,1],[1,3]],"Q =",38,[[WH,CY],[CY,WH]]).move_to([0,-1.1,0])
        self.play(FadeIn(special),run_time=.45)
        pp=numbered_matrix([["1","−1"],["1","1"]],"P = 1/√2 ·",30,[[AM,PK],[AM,PK]]).move_to([0,-2.8,0])
        self.play(FadeIn(pp),run_time=.45)
        self.add(at("x = Pz,  z = (u, v)ᵀ",0,-4.0,34,WH,True))
        self.add(at("D = PᵀQP = diag(4, 2)",0,-4.77,34,AM,True))
        self.add(at("P ortogonal, det P = +1",0,-5.51,27,SOFT))
        self.add(at("cot(2θ) = (a−c)/b  (b ≠ 0)",0,-6.21,27,CY,True))
        self.wait(4.1)
    def substitution(self):
        self.add_header("¿Por qué desaparece\nel término xy?","SUSTITUIR Y AGRUPAR")
        eqs=[
            at("x = (u−v)/√2    y = (u+v)/√2",0,3.60,35,WH,True),
            at("3x² + 2xy + 3y²",0,2.65,39,WH,True),
            at("3(u−v)² + 2(u−v)(u+v) + 3(u+v)²",0,1.67,32,WH,True),
            Line([-3.86,1.27,0],[3.86,1.27,0],color=SOFT,stroke_width=2.5),
            at("2",0,.72,34,WH,True),
            at("8u² − 6uv + 6uv + 4v²",0,-.23,38,WH,True),
            Line([-3.2,-.65,0],[3.2,-.65,0],color=SOFT,stroke_width=2.5),
            at("2",0,-1.16,34,WH,True),
            at("−6uv + 6uv = 0",0,-2.28,39,PK,True),
            at("= 4u² + 2v² = 8",0,-3.45,45,CY,True),
            at("No cambia el lugar geométrico.",0,-4.73,30,AM,True)]
        self.add(eqs[0],eqs[1])
        self.play(*[FadeIn(o) for o in eqs[2:5]],run_time=.5)
        self.wait(.5)
        self.play(*[FadeIn(o) for o in eqs[5:8]],run_time=.5)
        self.play(FadeIn(eqs[8]),run_time=.45)
        self.play(FadeIn(eqs[9]),run_time=.5)
        self.add(eqs[10]);self.wait(3.1)
    def canonical(self):
        self.add_header("La misma curva,\ncoordenadas más simples","EXPRESAMOS LOS PUNTOS EN EJES u,v")
        g,p=plane(2.65,1.27,np.array([0.,.91,0]))
        # The plotted graph is the same geometric locus in principal coordinates.
        # standard helper order: grid lines, arrows, x/y labels, tick labels
        grid_count=4*int(2.65)
        g[grid_count+2].set_opacity(0); g[grid_count+3].set_opacity(0)
        labs=VGroup(at("u",3.22,.64,28,AM,True),at("v",.18,4.13,28,PK,True))
        zz=np.column_stack((np.sqrt(2)*np.cos(np.linspace(0,TAU,300)),2*np.sin(np.linspace(0,TAU,300))))
        # Fade original x/y labels while introducing the explicitly principal coordinate frame.
        self.add(g,labs)
        curve=trace(p,zz,CY,4.2)
        self.play(Create(curve),run_time=1.45)
        a=arr(p,np.array([np.sqrt(2),0]),AM); b=arr(p,np.array([0,2]),PK)
        self.play(GrowArrow(a),GrowArrow(b),run_time=.65)
        self.add(text("√2",28,AM,True).next_to(p((np.sqrt(2),0)),DOWN,.2),text("2",28,PK,True).next_to(p((0,2)),UL,.12))
        eq=VGroup(at("x = (u−v)/√2",0,-2.89,30,WH,True),at("y = (u+v)/√2",0,-3.42,30,WH,True),
                  at("3x² + 2xy + 3y²",0,-4.09,31,SOFT),
                  at("= 4u² + 2v² = 8",0,-4.75,36,CY,True),
                  at("u²/2 + v²/4 = 1",0,-5.54,40,WH,True))
        for ob in eq:
            self.play(FadeIn(ob),run_time=.26)
        self.add(at("Semiejes: √2 y 2.",0,-6.28,29,AM,True));self.wait(2.35)
    def dual_planes(self,kind,lim=4.0):
        # Two coordinate representations of a single locus. Not a physical rotation.
        panes=[]; funcs=[]
        for x,symbols in [(-2.07,("x","y")),(2.07,("u","v"))]:
            center=np.array([x,1.0,0]); sc=.50
            def p(z,center=center,sc=sc):return center+np.array([sc*z[0],sc*z[1],0])
            vg=VGroup()
            for k in range(-int(lim),int(lim)+1):
                if k:vg.add(Line(p((k,-lim)),p((k,lim)),color=GRID,stroke_width=1.05),Line(p((-lim,k)),p((lim,k)),color=GRID,stroke_width=1.05))
            vg.add(Arrow(p((-lim,0)),p((lim+.1,0)),color=SOFT,buff=0,stroke_width=2,tip_length=.12),
                   Arrow(p((0,-lim)),p((0,lim+.1)),color=SOFT,buff=0,stroke_width=2,tip_length=.12))
            vg.add(text(symbols[0],22,WH,True).next_to(p((lim,0)),DOWN,.1),text(symbols[1],22,WH,True).next_to(p((0,lim)),UP,.08))
            self.add(vg,at("Ejes "+",".join(symbols),x,-1.17,25,SOFT,True));panes.append(vg);funcs.append(p)
        return funcs
    def hyperbola(self):
        self.add_header("¿Y cuando los signos\nson opuestos?","HIPÉRBOLA  •  MISMA ROTACIÓN DE 45°")
        p,q=self.dual_planes("hyperbola",lim=4.0)
        t=np.linspace(-.98,.98,220)
        self.add(at("2xy = 4",0,3.82,38,WH,True))
        for s in [1,-1]:
            z=np.column_stack((s*2*np.cosh(t),2*np.sinh(t)))
            self.play(Create(trace(p,z@P.T,CY,4.0)),Create(trace(q,z,AM,4.0)),run_time=.91)
        asym=VGroup(Line(q((-3.2,-3.2)),q((3.2,3.2)),color=WH,stroke_width=1.8,stroke_opacity=.38),
                    Line(q((-3.2,3.2)),q((3.2,-3.2)),color=WH,stroke_width=1.8,stroke_opacity=.38))
        self.play(Create(asym),run_time=.45)
        m=numbered_matrix([[0,1],[1,0]],"Q =",30).move_to([0,-2.36,0]);self.play(FadeIn(m),run_time=.35)
        self.add(at("D = diag(1, −1)",0,-3.70,34,AM,True))
        self.add(at("u² − v² = 4",0,-4.52,42,WH,True))
        self.add(at("Asíntotas: v = ±u",0,-5.32,29,SOFT,True))
        self.add(at("Signos opuestos y término constante no nulo.",0,-6.12,25,SOFT))
        self.wait(3.0)
    def parabola(self):
        self.add_header("¿Y cuando un\nautovalor vale cero?","PARÁBOLA  •  EL TÉRMINO LINEAL IMPORTA")
        p,q=self.dual_planes("parabola",lim=4.0)
        u=np.linspace(-2.15,2.15,260)
        z=np.column_stack((u,u*u/np.sqrt(2)))
        self.add(at("(x+y)² = 2(y−x)",0,3.82,35,WH,True))
        self.play(Create(trace(p,z@P.T,CY,4.0)),Create(trace(q,z,AM,4.0)),run_time=1.6)
        m=numbered_matrix([[1,1],[1,1]],"Q =",30).move_to([0,-2.36,0]);self.play(FadeIn(m),run_time=.35)
        self.add(at("D = diag(2, 0)",0,-3.70,34,AM,True))
        self.add(at("v = u²/√2",0,-4.52,42,WH,True))
        self.add(at("Término lineal no nulo en v.",0,-5.3,29,SOFT,True))
        self.add(at("Autovalores solos no descartan\ncasos degenerados.",0,-6.22,26,WH,True))
        self.wait(3.6)
