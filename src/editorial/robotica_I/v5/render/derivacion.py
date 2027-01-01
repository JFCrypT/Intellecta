from manim import *
import numpy as np
from jacobiano import T,at,arrow,arm,axes,tip,CYAN,AMBER,W,MUTED,GRID,BG
class DerivacionV5(Scene):
    def header(self,label):
        self.clear()
        self.add(Line([-4,7.15,0],[4,7.15,0],color=GRID,stroke_width=2),T('I  INTELLECTA',25,CYAN,4,weight=BOLD).move_to([-2.7,7.52,0]),T('EP087 / '+label,21,MUTED).move_to([2.95,7.52,0]),at('CONOCIMIENTO EN MOVIMIENTO',-7.5,19,MUTED))
    def construct(self):
        print('MARK 0',self.time,flush=True);self.header('01A')
        self.add(at('Primero: la posición cambia',6.42,44,CYAN),at('Los ángulos dependen del tiempo',5.53,32))
        o=np.array([-2.7,-.30,0]);s=13.5;t=ValueTracker(0)
        q=lambda:(.12+.25*t.get_value(),.55+.34*t.get_value())
        self.add(axes(o,s,-.03,.35),always_redraw(lambda:arm(q(),o,s)))
        self.add(always_redraw(lambda:Dot(tip(q(),o,s),radius=.11,color=W)))
        self.add(always_redraw(lambda:at(f't = {t.get_value():.1f} s   ·   q₁ = {q()[0]:.2f} rad   ·   q₂ = {q()[1]:.2f} rad',-2.12,30,AMBER)))
        self.add(at('q₁(t), q₂(t): ángulos articulares [rad]',-3.26,32))
        self.play(t.animate.set_value(2.0),run_time=2.8,rate_func=linear)
        self.play(FadeIn(at('dq₁/dt, dq₂/dt: velocidades angulares [rad/s]',-4.1,30,CYAN)),run_time=.7)
        self.play(FadeIn(at('x(t), y(t): posición de la punta [m]',-5.0,32)),run_time=.6)
        self.play(FadeIn(at('dx/dt, dy/dt: velocidad lineal [m/s]',-5.85,33,CYAN)),run_time=.6)
        self.wait(5.0)
        print('MARK 1',self.time,flush=True);self.header('01B')
        self.add(at('Derivá respecto del tiempo',6.5,43,CYAN),at('L₁ y L₂ son constantes',5.66,32,MUTED))
        eq=VGroup(at('x = L₁ cos q₁ + L₂ cos(q₁ + q₂)',4.65,36),at('y = L₁ sin q₁ + L₂ sin(q₁ + q₂)',3.92,36))
        self.play(Write(eq),run_time=1.1)
        self.play(FadeIn(at('d cos(q₁(t))/dt = −sin(q₁(t)) dq₁/dt',2.85,35,CYAN)),run_time=.8)
        self.play(FadeIn(at('d(q₁+q₂)/dt = dq₁/dt + dq₂/dt',2.05,34,AMBER)),run_time=.8)
        self.play(FadeIn(at('dx/dt = −L₁ sin q₁ · dq₁/dt',.85,36)),FadeIn(at('− L₂ sin(q₁+q₂) · (dq₁/dt + dq₂/dt)',.10,34)),run_time=1)
        self.play(FadeIn(at('dy/dt = L₁ cos q₁ · dq₁/dt',-.95,36)),FadeIn(at('+ L₂ cos(q₁+q₂) · (dq₁/dt + dq₂/dt)',-1.7,34)),run_time=1)
        self.add(at('Agrupá los coeficientes de cada velocidad angular:',-3.05,31,MUTED))
        self.play(FadeIn(at('dx/dt = J₁₁ dq₁/dt + J₁₂ dq₂/dt',-3.92,35,CYAN)),FadeIn(at('dy/dt = J₂₁ dq₁/dt + J₂₂ dq₂/dt',-4.75,35,AMBER)),run_time=.8)
        self.add(at('Esos cuatro coeficientes forman J(q).',-5.70,34))
        self.wait(7.0)
        print('MARK 2',self.time,flush=True)
