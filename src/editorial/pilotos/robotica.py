"""Intellecta — EP085, piloto del nuevo estándar visual. Animación muda para aprobación."""
from manim import *
import numpy as np

config.frame_width=9
config.frame_height=16
config.pixel_width=540
config.pixel_height=960
config.frame_rate=24
config.background_color="#071A28"
BG="#071A28"; CYAN="#35E4DE"; AMBER="#FFC66D"; WHITE="#F5F8FA"; MUTED="#98B4C4"
GRID="#25424F"; PINK="#F398D7"; DARK="#0C2635"; SHADOW="#03121B"
L1=.20; L2=.15
origin=np.array([-3.1,-2.0,0.]); scale=18.4

def xy(x,y): return origin+scale*np.array([x,y,0.])
def fk(q1,q2):
    a=np.deg2rad(q1); b=np.deg2rad(q2)
    elbow=L1*np.array([np.cos(a),np.sin(a)])
    tip=elbow+L2*np.array([np.cos(a+b),np.sin(a+b)])
    return elbow, tip

def text(s,size=36,color=WHITE,width=7.85,bold=False):
    t=Text(s,font="DejaVu Sans",font_size=size,color=color,weight=BOLD if bold else NORMAL)
    if t.width>width:t.scale(width/t.width)
    return t

def txt(s,y,size=40,c=WHITE,bold=False): return text(s,size,c,bold=bold).move_to([0,y,0])

def joint(p,col,r=.20):
    return VGroup(Circle(r+.10,stroke_width=0,fill_color=SHADOW,fill_opacity=1).move_to(p),
        Circle(r+.025,stroke_width=3,stroke_color=col,fill_color=DARK,fill_opacity=1).move_to(p),
        Dot(p,radius=r*.48,color=col))

def arm(q1,q2):
    e,t=fk(q1,q2); E=xy(*e); T=xy(*t)
    groups=[]
    for p,q,c in [(origin,E,CYAN),(E,T,AMBER)]:
        groups.extend([Line(p,q,stroke_color=SHADOW,stroke_width=37),
                       Line(p,q,stroke_color=c,stroke_width=23),
                       Line(p,q,stroke_color=WHITE,stroke_width=2,stroke_opacity=.62)])
    for loc,c,r in [(origin,CYAN,.23),(E,WHITE,.21),(T,AMBER,.155)]:
        groups.append(joint(loc,c,r))
    # Small two-finger gripper lies along second link's direction.
    u=(T-E)/np.linalg.norm(T-E); v=np.array([-u[1],u[0],0])
    for sign in [-1,1]:
        a=T-u*.12+v*sign*.18; b=T+u*.12+v*sign*.18
        groups.append(Line(a,b,stroke_width=5,color=AMBER))
    return VGroup(*groups)

def arm_labels(q1,q2):
    e,t=fk(q1,q2); E=xy(*e); T=xy(*t)
    g=VGroup()
    for p,q,s,c,off in [(origin,E,"L₁ = 20 cm",CYAN,-.55),(E,T,"L₂ = 15 cm",AMBER,1.14)]:
        v=(q-p)/np.linalg.norm(q-p); nor=np.array([-v[1],v[0],0])
        g.add(text(s,29,c,width=2.0,bold=True).move_to((p+q)/2+off*nor))
    return g

def arc_angle(c,start,angle,color,radius,label):
    # Avoid a degenerate zero-angle arc.
    if abs(angle)<.6: return VGroup(Dot(c+radius*np.array([np.cos(np.deg2rad(start)),np.sin(np.deg2rad(start)),0]),radius=.03,color=color))
    a=np.deg2rad(start); b=np.deg2rad(angle)
    arc=Arc(radius=radius,start_angle=a,angle=b,arc_center=c,stroke_width=3,color=color)
    m=a+b*.5
    lab_pos=c+(radius+.30)*np.array([np.cos(m),np.sin(m),0])
    if label=="q₁": lab_pos+=UP*.60
    if label=="q₂" and abs(angle)<35: lab_pos+=UP*(.37 if angle>0 else -.37)
    lab=text(label,32,color,bold=True).move_to(lab_pos)
    return VGroup(arc,lab)

class CinematicaPiloto(Scene):
    def construct(self):
        brand=text("I N T E L L E C T A",24,CYAN,bold=True).move_to([-2.65,7.18,0])
        ep=text("EP085  /  ROBÓTICA",20,MUTED,width=3.6).move_to([2.27,7.18,0])
        title=VGroup(txt("¿Dónde termina",6.20,58,WHITE,True),txt("el brazo?",5.35,67,WHITE,True))
        subtitle=txt("Dos giros. Una posición.",4.53,32,MUTED)
        # Subdued background gives visual priority to motion.
        grid=VGroup()
        for x in np.arange(0,.36,.05):
            grid.add(Line(xy(x,-.035),xy(x,.31),color=GRID,stroke_width=1,stroke_opacity=.5))
        for y in np.arange(0,.31,.05):
            grid.add(Line(xy(-.015,y),xy(.37,y),color=GRID,stroke_width=1,stroke_opacity=.5))
        xaxis=Arrow(xy(-.025,0),xy(.38,0),buff=0,color=MUTED,stroke_width=2,max_tip_length_to_length_ratio=.035)
        yaxis=Arrow(xy(0,-.045),xy(0,.34),buff=0,color=MUTED,stroke_width=2,max_tip_length_to_length_ratio=.035)
        axes=VGroup(xaxis,yaxis,text("x",27,MUTED).next_to(xaxis,RIGHT,.06),text("y",27,MUTED).move_to(xy(-.017,.325)))
        goal=xy(.20,.15)
        target=VGroup(Circle(.33,color=PINK,stroke_width=3).move_to(goal),
          Circle(.48,color=PINK,stroke_width=1.5,stroke_opacity=.55).move_to(goal),
          Line(goal+LEFT*.15,goal+RIGHT*.15,color=PINK,stroke_width=2),
          Line(goal+DOWN*.15,goal+UP*.15,color=PINK,stroke_width=2))
        target_label=text("¿aquí?",32,PINK,bold=True).next_to(target,UR,.12)

        q1=ValueTracker(12);q2=ValueTracker(-22)
        history=TracedPath(lambda:xy(*fk(q1.get_value(),q2.get_value())[1]),
              stroke_color=AMBER,stroke_width=4.5,stroke_opacity=.7)
        moving=always_redraw(lambda:arm(q1.get_value(),q2.get_value()))
        angles=always_redraw(lambda:VGroup(
            arc_angle(origin,0,q1.get_value(),CYAN,.70,"q₁"),
            arc_angle(xy(*fk(q1.get_value(),q2.get_value())[0]),q1.get_value(),q2.get_value(),AMBER,.75,"q₂")))
        bottom=VGroup(txt("Ángulo de base  ·  Ángulo de codo",-3.72,33,MUTED),txt("Mirá la punta…",-4.58,46,AMBER,True))
        self.add(grid,axes,brand,ep,title,subtitle,target,target_label,history,moving,angles,bottom)
        # The arm moves from the first rendered second, with a target and path visible.
        self.play(q1.animate.set_value(0),q2.animate.set_value(90),run_time=2.65,rate_func=linear)
        point=Dot(goal,radius=.105,color=PINK)
        proj=VGroup(DashedLine(goal,xy(.2,0),color=PINK,dash_length=.13,stroke_width=2.7),
            DashedLine(goal,xy(0,.15),color=PINK,dash_length=.13,stroke_width=2.7),
            text("20 cm",30,WHITE,bold=True).next_to(xy(.2,0),DOWN,.18),
            text("15 cm",30,WHITE,bold=True).next_to(xy(0,.15),LEFT,.09))
        # Move the y annotation to the interior of the frame, avoiding left clipping.
        proj[3].move_to([-2.5,goal[1]+.33,0])
        answer=VGroup(txt("La punta llega a",-3.72,38,WHITE),txt("(20 cm, 15 cm)",-4.58,55,AMBER,True))
        self.play(FadeOut(target_label),FadeIn(point),Create(proj[0]),Create(proj[1]),FadeIn(proj[2]),FadeIn(proj[3]),ReplacementTransform(bottom,answer),run_time=.65)
        self.wait(1.25)
        # Rehook: same elbow angle, different base angle, different endpoint.
        question=VGroup(txt("¿Y si solo giro",6.20,54,WHITE,True),txt("la base?",5.35,65,WHITE,True))
        second_sub=txt("Voy a dejar fijo el ángulo del codo.",4.53,30,MUTED)
        keep=VGroup(txt("q₁ cambia",-3.72,42,CYAN,True),txt("q₂ se queda en 90°",-4.50,42,AMBER,True))
        self.play(ReplacementTransform(title,question),ReplacementTransform(subtitle,second_sub),
            FadeOut(proj),FadeOut(point),ReplacementTransform(answer,keep),target.animate.set_opacity(.40),run_time=.55)
        self.play(q1.animate.set_value(30),run_time=2.05,rate_func=smooth)
        self.wait(.35)
        # Explain relative angle geometry on the now-stationary arm.
        labels=always_redraw(lambda:arm_labels(q1.get_value(),q2.get_value()))
        E=xy(*fk(30,90)[0])
        continuation=DashedLine(E,E+1.6*np.array([np.cos(np.deg2rad(30)),np.sin(np.deg2rad(30)),0]),
                                  color=CYAN,stroke_width=3,dash_length=.10)
        newtitle=VGroup(txt("El segundo giro",6.20,53,WHITE,True),txt("es relativo",5.35,63,WHITE,True))
        explain=VGroup(txt("Orientación del segundo eslabón",-3.72,33,MUTED),
            txt("q₁ + q₂ = 120°",-4.55,52,AMBER,True))
        self.play(FadeOut(keep),ReplacementTransform(question,newtitle),FadeOut(second_sub),FadeIn(explain),Create(continuation),
            FadeIn(labels),FadeOut(target),run_time=.7)
        self.wait(1.5)
        # Model: projections follow the actual robot geometry. Reveal x and y sequentially.
        modeltitle=VGroup(txt("La geometría",6.20,58,WHITE,True),txt("lo predice",5.35,64,WHITE,True))
        eqx=text("x = L₁ cos q₁ + L₂ cos(q₁ + q₂)",35,CYAN,width=7.1,bold=True).move_to([-.15,-3.72,0])
        eqy=text("y = L₁ sen q₁ + L₂ sen(q₁ + q₂)",35,AMBER,width=7.1,bold=True).move_to([-.15,-4.55,0])
        lt=txt("Posición de la punta  ·  Modelo plano ideal",-5.43,30,MUTED)
        topic=txt("Cinemática directa · Modelo 2R",4.53,31,MUTED)
        self.play(ReplacementTransform(newtitle,modeltitle),FadeOut(explain),FadeOut(continuation),FadeOut(history),
            FadeIn(topic),FadeIn(eqx,shift=UP*.18),run_time=.65)
        self.play(FadeIn(eqy,shift=UP*.15),run_time=.55)
        self.play(FadeIn(lt),q1.animate.set_value(0),run_time=2.1)
        endtitle=VGroup(txt("Ángulos conocidos.",6.20,48,WHITE,True),txt("Posición calculada.",5.35,53,WHITE,True))
        final=VGroup(txt("q₁ = 0°    ·    q₂ = 90°",-5.35,35,MUTED),
                     txt("p = (0,20 m; 0,15 m)",-5.98,40,WHITE,True))
        self.play(ReplacementTransform(modeltitle,endtitle),FadeOut(lt),FadeIn(final),FadeIn(proj[0]),FadeIn(proj[1]),
                  FadeIn(point),run_time=.65)
        self.wait(2.0)
