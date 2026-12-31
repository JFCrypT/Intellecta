"""EP092: silent, 20-second Manim visual prototype. Coordinates are normalized."""
from manim import *
import numpy as np

config.background_color = "#071A28"
config.frame_width = 9
config.frame_height = 16
config.pixel_width = 540
config.pixel_height = 960
config.frame_rate = 24

BG = "#071A28"
CY = "#35E4DE"
AM = "#FFC66D"
WH = "#F5F8FA"
PINK = "#FF82B3"
GRID = "#204052"
SOFT = "#97B7C6"
FONT = "DejaVu Sans"

def label(s, size=35, color=WH, bold=False, width=8.15):
    obj = Text(s, font=FONT, font_size=size, weight="BOLD" if bold else "NORMAL", color=color)
    if obj.width > width:
        obj.scale_to_fit_width(width)
    return obj

class LissajousPilot(Scene):
    def construct(self):
        # Equal physical scale in x,y, so the circle really is a circle.
        c = np.array([0.0, 0.6, 0])
        r = 3.18
        def p(x,y):
            return c + np.array([r*x,r*y,0])
        bg_grid = VGroup()
        for v in np.linspace(-1,1,9):
            bg_grid.add(Line(p(v,-1),p(v,1),color=GRID,stroke_width=1.25),
                        Line(p(-1,v),p(1,v),color=GRID,stroke_width=1.25))
        border = RoundedRectangle(width=6.72,height=6.72,corner_radius=.12,
                        stroke_color=GRID,stroke_width=2,fill_opacity=0).move_to(c)
        axes = VGroup(
            Arrow(p(-1.03,0),p(1.10,0),buff=0,stroke_width=2.6,color=CY,
                  max_tip_length_to_length_ratio=.028),
            Arrow(p(0,-1.03),p(0,1.10),buff=0,stroke_width=2.6,color=AM,
                  max_tip_length_to_length_ratio=.028))
        axes[0].set_opacity(.7); axes[1].set_opacity(.7)
        ticklabels = VGroup(label("X",24,CY,True).move_to(p(1.11,-.08)),
                            label("Y",24,AM,True).move_to(p(.09,1.09)),
                            label("−1",17,SOFT).move_to(p(-1.02,-.12)),
                            label("1",17,SOFT).move_to(p(.98,-.12)),
                            label("−1",17,SOFT).move_to(p(.11,-.98)),
                            label("1",17,SOFT).move_to(p(.11,.98)))
        brand = label("INTELLECTA  /  EP092",23,CY,True).move_to([-2.28,7.2,0])
        # Discreet supplemental branding and functional mode.
        mode = label("MODO X–Y",22,SOFT,True).move_to([2.78,7.2,0])
        self.add(bg_grid,border,axes,ticklabels,brand,mode)

        cases = [
            # title, frequencies as harmonic multipliers, phase of Y, seconds, lesson
            ("¿Dos ondas\ndibujan esto?",3,2,0,4.0,"Dos señales controlan un solo punto."),
            ("¿Y si oscilan\na la misma frecuencia?",1,1,0,3.1,"La misma fase forma una recta."),
            ("Sin cambiar la frecuencia,\ncambiemos la fase",1,1,np.pi/2,3.7,"A igual amplitud, un cuarto de ciclo da un círculo."),
            ("¿Y si X oscila\nel doble que Y?",2,1,0,4.1,"Dos ciclos en X y uno en Y: un ocho."),
            ("¿Por qué la figura\nse repite?",3,2,0,5.0,"Razón racional: la trayectoria es periódica."),
        ]
        for idx,(question,n,m,phase,duration,lesson) in enumerate(cases,1):
            head = label(question,48,WH,True,width=8.15).move_to([0,6.1,0])
            phase_deg = int(round(phase*180/np.pi))
            tags = VGroup(label(f"CASO {idx}   •   fₓ : fᵧ = {n}:{m}",28,WH,True),
                          label(f"Δφ = {phase_deg}°    A = B = 1",26,SOFT)).arrange(DOWN,buff=.12)
            tags.move_to([0,4.60,0])

            # u = f_0 t with coprime harmonics; phase_x=0, phase_y=phase.
            def xy(u):
                return np.sin(2*np.pi*n*u),np.sin(2*np.pi*m*u+phase)
            def xy_point(u):
                a,b=xy(u)
                return p(a,b)
            u0 = .025
            u = ValueTracker(u0)
            preview = VGroup()
            if idx == 1:
                ts=np.linspace(0,1,360)
                gx,gy=xy(ts)
                guide=VMobject(stroke_color=CY,stroke_width=2.5,stroke_opacity=.26)
                guide.set_points_as_corners(np.column_stack((r*gx,r*gy,np.zeros_like(gx)))+c)
                preview.add(guide)
            def update_trace(obj):
                ts = np.linspace(0,min(1.0,u.get_value()),260)
                a,b=xy(ts)
                pts=np.column_stack((r*a,r*b,np.zeros_like(a)))+c
                obj.set_points_as_corners(pts)
            glow=VMobject(stroke_color=CY,stroke_width=11,stroke_opacity=.18)
            trace=VMobject(stroke_color=CY,stroke_width=3.8)
            update_trace(glow); update_trace(trace)
            glow.add_updater(update_trace); trace.add_updater(update_trace)
            def proj_v_update(o):
                x,y=xy(u.get_value())
                o.put_start_and_end_on(p(x,0),p(x,y)+UP*1e-6)
            def proj_h_update(o):
                x,y=xy(u.get_value())
                o.put_start_and_end_on(p(0,y),p(x,y)+RIGHT*1e-6)
            project_v=Line(p(0,0),p(.1,.3),color=CY,stroke_width=2,stroke_opacity=.35)
            project_h=Line(p(0,0),p(.1,.3),color=AM,stroke_width=2,stroke_opacity=.35)
            project_v.add_updater(proj_v_update);project_h.add_updater(proj_h_update)
            node=Dot(radius=.11,color=WH).move_to(xy_point(u0))
            ring=Circle(radius=.19,color=AM,stroke_width=2.6).move_to(xy_point(u0))
            node.add_updater(lambda o:o.move_to(xy_point(u.get_value())))
            ring.add_updater(lambda o:o.move_to(xy_point(u.get_value())))
            # Two synchronous waveforms: horizontal t axis is normalized to T=1/f0.
            waves = VGroup()
            markers = VGroup()
            x0=-2.77; x1=3.65
            def wavepoint(t,n0,phi0,y0):
                return np.array([x0+(x1-x0)*t, y0+.38*np.sin(2*np.pi*n0*t+phi0),0])
            for y0,n0,phi0,col,letter in [(-4.92,n,0,CY,"X(t)"),(-6.00,m,phase,AM,"Y(t)")]:
                wave=VMobject(stroke_color=col,stroke_width=2.8,stroke_opacity=.95)
                wave.set_points_as_corners(np.array([wavepoint(t,n0,phi0,y0) for t in np.linspace(0,1,180)]))
                zeroline=Line([x0,y0,0],[x1,y0,0],color=GRID,stroke_width=2)
                axisname=label(letter,23,col,True).move_to([-3.45,y0,0])
                mark=Dot(radius=.085,color=WH).move_to(wavepoint(u0,n0,phi0,y0))
                mark.add_updater(lambda o,n0=n0,phi0=phi0,y0=y0:o.move_to(wavepoint(u.get_value(),n0,phi0,y0)))
                waves.add(zeroline,wave,axisname)
                markers.add(mark)
            # Formula enters after the viewer has seen the first visual result.
            if idx==1:
                lower=label(lesson,30,WH,True,width=8.0).move_to([0,-3.27,0])
                subtitle=label("Guía tenue • recorrido brillante",25,SOFT,width=8.0).move_to([0,-3.88,0])
            else:
                lower=label("x(t) = A sen(2π fₓ t + φₓ)",27,CY,width=8.0).move_to([0,-3.25,0])
                subtitle=label("y(t) = B sen(2π fᵧ t + φᵧ)",27,AM,width=8.0).move_to([0,-3.80,0])
            bottom=label("Tiempo normalizado: 0 → 1",21,SOFT,width=8.1).move_to([0,-6.65,0]) if idx==1 else label(lesson,25,WH,True,width=8.2).move_to([0,-6.65,0])
            objects=[head,tags,preview,glow,trace,project_v,project_h,ring,node,waves,markers,lower,subtitle,bottom]
            self.add(*objects)
            # Motion is immediate, with the full trajectory revealed before the scene ends.
            self.play(u.animate.set_value(1.0),run_time=duration-.45,rate_func=linear)
            # Closure reward: repeat the starting point while keeping the completed trace.
            self.wait(.45)
            for obj in (glow,trace,project_v,project_h,node,ring,*markers):
                obj.clear_updaters()
            self.remove(*objects)

if __name__ == "__main__":
    pass
