from manim import *
import numpy as np, json, pathlib, hashlib
ROOT=pathlib.Path(__file__).resolve().parent
SRC=ROOT.parents[1]
config.frame_width=9
config.frame_height=16
config.pixel_width=720
config.pixel_height=1280
config.frame_rate=12
config.background_color='#071c29'
BG='#071c29'; CYAN='#0ed6c2'; AMBER='#ffc66a'; WHITE='#f5f2e9'; MUTED='#b5c7d0'; GRID='#285264'
L1,L2=.20,.15
def T(s,size=29,c=WHITE,w=7):
    t=Text(s,font='Inter',font_size=size,color=c)
    if t.width>w:t.scale(w/t.width)
    return t
def P(q):
    a,b=q
    p1=np.array([L1*np.cos(a),L1*np.sin(a)])
    p2=p1+L2*np.array([np.cos(a+b),np.sin(a+b)])
    return p1,p2
def IK(p,sign=1):
    x,y=p;c=(x*x+y*y-L1*L1-L2*L2)/(2*L1*L2)
    b=sign*np.arccos(np.clip(c,-1,1))
    a=np.arctan2(y,x)-np.arctan2(L2*np.sin(b),L1+L2*np.cos(b))
    return a,b
def J(q):
    a,b=q;return np.array([[-L1*np.sin(a)-L2*np.sin(a+b),-L2*np.sin(a+b)],[L1*np.cos(a)+L2*np.cos(a+b),L2*np.cos(a+b)]])
def axis(o,s=13,xmin=-.09,xmax=.39,ymin=-.08,ymax=.32):
    xy=lambda x,y:o+s*np.array([x,y,0])
    a=Arrow(xy(xmin,0),xy(xmax,0),buff=0,color=MUTED,stroke_width=2,tip_length=.14)
    b=Arrow(xy(0,ymin),xy(0,ymax),buff=0,color=MUTED,stroke_width=2,tip_length=.14)
    return VGroup(a,b,T('x',24,MUTED).next_to(a,RIGHT,.10),T('y',24,MUTED).next_to(b,UP,.06))
def arm(q,o,s=13,labels=False,c1=CYAN,c2=AMBER):
    a,b=q;u,v=P(q);B=o+s*np.r_[u,0];C=o+s*np.r_[v,0]
    h=VGroup(Line(o,B,color=c1,stroke_width=13),Line(B,C,color=c2,stroke_width=13),*[Dot(x,radius=.085,color=WHITE) for x in [o,B,C]])
    if labels:
        for name,x,y,col in [('L₁',o,B,c1),('L₂',B,C,c2)]:
            n=(y-x)/np.linalg.norm(y-x); normal=np.array([-n[1],n[0],0])
            h.add(T(name,29,col).move_to((x+y)/2+normal*.27))
    return h,C,B
def arrow(p,q,c=AMBER):
    return Arrow(p,q,buff=0,color=c,stroke_width=5,tip_length=.2,max_tip_length_to_length_ratio=.3)
def label(s,pos,c=WHITE,size=28):
    return T(s,size,c).move_to(pos)
def plate(ep,i):
    d=SRC/'build'/ep/'frames';files=list(d.glob(f'*_{i:02}.png'));assert len(files)==1,(ep,i,files)
    p=files[0]
    ref=json.loads((SRC/'episodes'/ep/'produccion/QA_RENDER_v1_1.json').read_text())
    record=next(r for r in ref['frames'] if r['scene']==i)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256']
    return ImageMobject(str(p)).set_height(16)
class RobotBase(Scene):
    ep=''
    def construct(self):
        for i in range(1,7):
            self.clear();p=plate(self.ep,i);self.add(p);print(f"MARK {self.ep} {i} START {self.time:.6f}",flush=True)
            if i==1: self.wait(.5)
            if (self.ep,i) in [('EP085',5),('EP086',6),('EP087',2),('EP087',6)]:
                self.code_scene(i)
            else:
                self.draw_scene(i)
            self.wait(.50);print(f"MARK {self.ep} {i} END {self.time:.6f}",flush=True)
    def code_scene(self,i):
        # Source code and exact matrix stay visible. Reveal the actual logic by moving native Manim emphasis.
        yp=lambda y: 8-y/120
        xp=lambda x: x/120-4.5
        if self.ep=='EP087' and i==2:
            coords=[(338,789),(685,789),(338,969),(685,969)]
            rect=RoundedRectangle(width=2.73,height=1.32,corner_radius=.13,color=AMBER,stroke_width=4).move_to([xp(coords[0][0]),yp(coords[0][1]),0])
            self.play(Create(rect),run_time=.45)
            for x,y in coords[1:]:self.play(rect.animate.move_to([xp(x),yp(y),0]),run_time=.45)
            self.play(FadeOut(rect),run_time=.3);return
        # Highlight exact ranges of existing code using original plate pixel coordinates.
        ranges={
          'EP085':[(605,674),(746,842),(850,918)],
          'EP086':[(615,681),(711,830),(1068,1140)],
          'EP087':[(615,705),(716,788),(790,850)]
        }[self.ep]
        def rect_for(lo,hi):
            return RoundedRectangle(width=5.90,height=(hi-lo)/120,corner_radius=.1,color=AMBER,stroke_width=4).move_to([xp(510),yp((lo+hi)/2),0])
        rect=rect_for(*ranges[0]);self.play(Create(rect),run_time=.45)
        for ran in ranges[1:]:self.play(Transform(rect,rect_for(*ran)),run_time=.55)
        self.play(FadeOut(rect),run_time=.25)
    def draw_scene(self,i):
        ep=self.ep
        # Original upper/lower text and formulas remain visible, only central graphic is reauthored.
        panel=Rectangle(width=9,height=7.17,stroke_width=0,fill_color=BG,fill_opacity=1).move_to([0,.17,0])
        self.add(panel)
        o=np.array([-2.1,-1.7,0]);s=13
        def title(s):
            self.add(label(s,[0,3.3,0],CYAN,31))
        def foot(s,c=MUTED):
            return label(s,[0,-2.95,0],c,27)
        if ep=='EP086' and i==2:
            title('ESPACIO DE TRABAJO IDEAL')
            o=np.array([-.1,.05,0]);scale=7.6
            ring=Annulus(inner_radius=.05*scale,outer_radius=.35*scale,fill_color=CYAN,fill_opacity=.19,stroke_color=CYAN,stroke_width=2).move_to(o)
            self.play(Create(ring),run_time=.65);self.add(axis(o,scale,-.36,.36,-.36,.36))
            h,C,B=arm((.6,1.6),o,scale,True);self.play(Create(h),run_time=.65)
            self.play(FadeIn(foot('0,05 m ≤ r ≤ 0,35 m',AMBER)),run_time=.4);return
        if ep=='EP086' and i==5:
            title('DOS RAMAS · UN DESTINO')
            self.add(axis(o,s))
            q1=IK((.2,.15),1);q2=IK((.2,.15),-1)
            h,C,B=arm(q1,o,s,False,CYAN,CYAN)
            h2,C2,B2=arm(q2,o,s,False,AMBER,AMBER)
            assert np.max(np.abs(C-C2))<1e-9
            self.play(Create(h),run_time=.65);self.play(Create(h2),run_time=.65)
            target=T('P',29).next_to(C,RIGHT,.14)
            self.play(FadeIn(target),FadeIn(label('Rama +: (0°, 90°)',[0,-2.45,0],CYAN)),FadeIn(foot('Rama −: (73,74°, −90°)',AMBER)),run_time=.5);return
        if ep=='EP087' and i==5:
            title('SEGMENTO INTERIOR AL ALCANCE')
            self.add(axis(o,s))
            A=np.array([.16,.10]);B=np.array([.22,.08])
            qa=IK(A);qb=IK(B);targetA=o+s*np.r_[A,0];targetB=o+s*np.r_[B,0]
            path=Line(targetA,targetB,color=AMBER,stroke_width=6)
            self.play(Create(path),FadeIn(T('A',26).next_to(targetA,UP,.15)),FadeIn(T('B',26).next_to(targetB,RIGHT,.18)),run_time=.55)
            t=ValueTracker(0);h=always_redraw(lambda:arm(IK((1-t.get_value())*A+t.get_value()*B),o,s,True)[0])
            self.play(FadeIn(h),FadeIn(foot('Misma rama q₂ > 0')),run_time=.4)
            self.play(t.animate.set_value(1),run_time=1.5,rate_func=linear);return
        if ep=='EP087' and i==4:
            title('PÉRDIDA DE MOVILIDAD')
            o=np.array([-2.45,-.5,0]);s=12
            self.add(axis(o,s,-.06,.39,-.19,.24))
            t=ValueTracker(.95);h=always_redraw(lambda:arm((0,t.get_value()),o,s,False)[0])
            self.add(h);self.play(t.animate.set_value(0),run_time=1.3)
            _,C,_=arm((0,0),o,s)
            self.play(GrowArrow(arrow(C,C+UP*1.25)),GrowArrow(arrow(C,C+DOWN*1.25)),run_time=.5)
            self.play(FadeIn(label('vₓ = 0',C+LEFT*.8+DOWN*.35,WHITE)),FadeIn(foot('Extendido horizontal: solo velocidad transversal')),run_time=.4);return
        lookup={
          ('EP085',1):'MODELO PLANO 2R',('EP085',2):'q₁ ABSOLUTO · q₂ RELATIVO',
          ('EP085',3):'SUMA DE PROYECCIONES',('EP085',4):'EJEMPLO: q₁ = 0°, q₂ = 90°',
          ('EP085',6):'SECUENCIA DE POSICIONES',('EP086',1):'DESTINO CONOCIDO',
          ('EP086',3):'TRIÁNGULO GEOMÉTRICO',('EP086',4):'TRIÁNGULO GEOMÉTRICO',
          ('EP087',1):'MODELO PLANO 2R',('EP087',3):'VELOCIDAD EN EL EXTREMO'}
        title(lookup[(ep,i)]);self.add(axis(o,s))
        dynamic=(ep=='EP085' and i in (1,2,3,6)) or (ep=='EP087' and i==1)
        if dynamic:
            t=ValueTracker(0)
            # q1 and q2 evolve proportionally to the illustrated qdot=(0.1,0.2). Playback is illustrative, not physical time.
            q=lambda:((.18+.30*t.get_value()) if ep=='EP087' else .18,.75+.60*t.get_value())
            h=always_redraw(lambda:arm(q(),o,s,True)[0])
            self.play(FadeIn(h),run_time=.35)
            if i==6 and ep=='EP085':
                self.add(TracedPath(lambda:arm(q(),o,s)[1],stroke_color=WHITE,stroke_width=4))
            if i==2:
                A=Arc(radius=.55,start_angle=0,angle=.18,arc_center=o,color=CYAN,stroke_width=4)
                ext=always_redraw(lambda:Line(arm(q(),o,s)[2],arm(q(),o,s)[2]+.85*np.array([np.cos(.18),np.sin(.18),0]),color=MUTED,stroke_width=2))
                a2=always_redraw(lambda:Arc(radius=.7,start_angle=.18,angle=q()[1],arc_center=arm(q(),o,s)[2],color=AMBER,stroke_width=4))
                q2=always_redraw(lambda:T('q₂',27,AMBER).move_to(a2.get_center()+RIGHT*.36))
                self.add(A,label('q₁',o+RIGHT*.65+DOWN*.23,CYAN,26),ext,a2,q2,foot('L₁ = 0,20 m     L₂ = 0,15 m'))
            if i==3:
                def projections():
                    _,C,_=arm(q(),o,s)
                    return VGroup(DashedLine(C,np.array([C[0],o[1],0]),color=MUTED),DashedLine(C,np.array([o[0],C[1],0]),color=MUTED),T('P(x,y)',24).next_to(C,RIGHT,.15))
                self.add(always_redraw(projections))
            if ep=='EP087':
                def vel():
                    _,C,_=arm(q(),o,s)
                    v=J(q())@np.array([.1,.2]);sc=22
                    return arrow(C,C+sc*np.r_[v,0])
                self.add(always_redraw(vel),foot('Velocidad de la punta'))
            self.play(t.animate.set_value(1),run_time=1.65,rate_func=linear)
            if i==6 and ep=='EP085':self.play(FadeIn(foot('Trayectoria geométrica simulada')),run_time=.4)
            return
        h,C,B=arm((0,np.pi/2),o,s,True)
        if ep=='EP086' and i==1:
            self.play(FadeIn(Dot(C,color=WHITE,radius=.12)),run_time=.35)
        self.play(Create(h),run_time=.75)
        if (ep,i) in [('EP085',4),('EP086',1)]:
            proj=VGroup(DashedLine(C,np.array([C[0],o[1],0]),color=MUTED),DashedLine(C,np.array([o[0],C[1],0]),color=MUTED))
            self.play(Create(proj),FadeIn(T('P(x,y)',26).next_to(C,RIGHT,.13)),FadeIn(foot('P = (0,20; 0,15) m',WHITE)),run_time=.6)
        elif ep=='EP086':
            self.play(Create(Line(o,C,color=WHITE,stroke_width=4)),FadeIn(label('r = 0,25 m',(o+C)/2+LEFT*.6+UP*.1)),run_time=.6)
            self.play(FadeIn(foot('c₂ = 0 → dos ramas ±90°' if i==3 else 'atan2 conserva cuadrantes',AMBER)),run_time=.45)
        else:
            v=J((0,np.pi/2))@np.array([.1,.2]);assert np.allclose(v,[-.045,.020])
            self.play(GrowArrow(arrow(C,C+25*np.r_[v,0])),run_time=.55)
            self.play(FadeIn(foot('v = (−0,045; 0,020) m/s',WHITE)),run_time=.4)
class EP085(RobotBase):ep='EP085'
class EP086(RobotBase):ep='EP086'
class EP087(RobotBase):ep='EP087'
