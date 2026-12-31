"""Manim CE 0.19; EP035 piloto editorial v2. Exact approved R05 trajectories."""
from manim import *
import numpy as np
from pathlib import Path
config.frame_width=9
config.frame_height=16
config.pixel_width=540
config.pixel_height=960
config.frame_rate=24
config.background_color='#071A28'
BG='#071A28'; C='#35E4DE'; A='#FFC66D'; P='#F283B8'; W='#F5F8FA'; M='#9CB8C6'; GRID='#254455'
COL=(C,A,P)
d=np.load(Path(__file__).parent/'ep035_original/trajectories.npz')
TT=d['t']; AA=d['a'][:,:9].reshape(-1,3,3); BB=d['b'][:,:9].reshape(-1,3,3)
EE=d['e'][:,:9].reshape(-1,3,3); TE=d['te']
DIFF=np.linalg.norm((AA-BB).reshape(-1,9),axis=1)
def text(s,x,y,sz=34,col=W,bold=False,maxw=8.0):
    t=Text(s,font='DejaVu Sans',font_size=sz,color=col,weight=BOLD if bold else NORMAL)
    if t.width>maxw:t.scale_to_fit_width(maxw)
    return t.move_to([x,y,0])
def coord(t,a,ts):
    u=np.clip(float(t),ts[0],ts[-1]); k=min(len(ts)-2,np.searchsorted(ts,u,'right')-1); k=max(k,0)
    v=(u-ts[k])/(ts[k+1]-ts[k]);return k,a[k]*(1-v)+a[k+1]*v

class Base(ThreeDScene):
    def setup(self):
        super().setup()
        self.set_camera_orientation(phi=60*DEGREES,theta=-65*DEGREES,zoom=1,focal_distance=1e8)
        self.add_fixed_in_frame_mobjects(text('INTELLECTA',-2.95,7.3,24,C,True,maxw=2.7),text('EP035  /  MECÁNICA',2.4,7.3,19,M,maxw=3.4))
    def fix(self,*o):
        self.add_fixed_in_frame_mobjects(*o); return o
    def center(self,x,y):
        # Camera-coordinate translation, exact common orthographic limit (no scale change).
        return self.camera.generate_rotation_matrix().T@np.array([x,y,0.])
    def grid(self,center,scale,half=2.0,labels=True):
        c=np.array(center);lines=[]
        def q(x,y,z):return c+scale*np.array([x,y,z])
        for u in np.arange(-half,half+.01,.5):
            lines += [Line(q(u,-half,0),q(u,half,0),stroke_width=.9,color=GRID,stroke_opacity=.65),Line(q(-half,u,0),q(half,u,0),stroke_width=.9,color=GRID,stroke_opacity=.65)]
        lines += [Line(q(-half,0,0),q(half,0,0),stroke_width=1.4,color=M,stroke_opacity=.75),Line(q(0,-half,0),q(0,half,0),stroke_width=1.4,color=M,stroke_opacity=.75),Line(q(0,0,0),q(0,0,1.),stroke_width=2.1,color=M,stroke_opacity=.75)]
        self.add(*lines)
        if labels:
            for pos,lab in [(q(half+.10,0,0),'x'),(q(0,half+.10,0),'y'),(q(0,0,1.14),'z')]:
                ob=Text(lab,font_size=22,color=M).move_to(pos)
                self.add_fixed_orientation_mobjects(ob)
    def motion(self,arr,times,tracker,center,sc,coll=COL,tail=4.3,opacity=1.,projection=True,r=.13,trail_width=3.2):
        c=np.array(center); out=[]
        def curr():return coord(tracker.get_value(),arr,times)
        def fn(q):return c+sc*np.asarray(q)
        for i,col in enumerate(coll):
            _,qq=curr(); pos=fn(qq[i])
            trail=VMobject(stroke_color=col,stroke_width=trail_width,stroke_opacity=.72*opacity)
            def update_trace(m,i=i):
                k,q=curr();start=max(0,int(k-tail/(times[1]-times[0])))
                pts=np.vstack([arr[start:k+1:4,i],q[i]])
                if len(pts)<2:pts=np.vstack([pts,pts[-1]+np.array([1e-5,0,0])])
                if np.linalg.norm(pts[0]-pts[-1])<1e-10 and len(pts)==2:pts[-1]+=np.array([1e-5,0,0])
                m.set_points_as_corners(c+sc*pts)
            update_trace(trail);trail.add_updater(update_trace)
            self.add(trail);out.append(trail)
            if projection:
                ref=Line(pos,pos+RIGHT*1e-5,color=col,stroke_width=2.2,stroke_opacity=.78*opacity)
                def update_ref(m,i=i):
                    _,q=curr();p=q[i];b=fn([p[0],p[1],0.]);a=fn(p)
                    m.put_start_and_end_on(b,a if abs(p[2])>1e-6 else a+UP*1e-5)
                update_ref(ref);ref.add_updater(update_ref);self.add(ref);out.append(ref)
            sp=Sphere(radius=r,resolution=(9,6),checkerboard_colors=False,fill_color=col,fill_opacity=opacity,stroke_width=0)
            sp.move_to(pos);sp.set_color(col);sp.set_fill(opacity=opacity)
            sp.add_updater(lambda m,i=i:m.move_to(fn(curr()[1][i])))
            self.add(sp);out.append(sp)
        return out
    def clean(self,obs):
        for x in obs:x.clear_updaters()
    def live(self,tracker,fun,x,y,size=30,color=W,period=.25):
        cur=[None]
        def refresh(m):
            u=tracker.get_value()
            key=int(u/period+1e-7)
            if key!=cur[0]:
                cur[0]=key;m.become(text(fun(u),x,y,size,color,True))
        item=text(fun(tracker.get_value()),x,y,size,color,True); item.add_updater(refresh)
        self.fix(item);return item

class Apertura(Base):
    def construct(self):
        self.fix(text('¿Mover apenas 0,0001',0,6.32,46,W,True),text('cambia una órbita?',0,5.49,53,W,True))
        ca=self.center(0,2.82);cb=self.center(0,-1.43)
        self.fix(text('A  •  inicio original',-2.20,4.80,28,C,True,maxw=3.6),
                 text('B  •  ±0,0001 en x',-2.2,.39,28,A,True,maxw=3.6),
                 text('Misma escala, cámara, velocidades y ley',0,-4.01,28,M),
                 text('Líneas verticales = altura z',0,-4.62,26,M))
        self.grid(ca,1.29);self.grid(cb,1.29)
        tr=ValueTracker(0.);obs=self.motion(AA,TT,tr,ca,1.29,tail=4.8,r=.19)+self.motion(BB,TT,tr,cb,1.29,tail=4.8,r=.19)
        self.fix(text('t simulado: 0 → 24 · adimensional',0,-5.2,29,M))
        live=self.live(tr,lambda u: f'D(t) = {np.interp(u,TT,DIFF):.5f}'.replace('.',','),0,-5.95,35,W)
        self.play(tr.animate.set_value(24),run_time=5.55,rate_func=linear)
        self.clean(obs);live.clear_updaters();self.remove(live)
        self.fix(text('¡2.341 veces más separación!',0,-5.95,38,A,True),text('D(24) / D(0) ≈ 2341',0,-6.52,28,W))
        self.wait(1.45)

class Superposicion(Base):
    def construct(self):
        head=text('La misma ley, otro futuro',0,6.18,42,W,True)
        self.fix(head,text('Repetición ampliada · t = 12 → 24',0,5.37,27,M))
        self.fix(text('A original',-2.28,4.55,30,C,True),text('B perturbado',2.28,4.55,30,A,True))
        center=self.center(0,.7); sc=1.83
        self.grid(center,sc,1.65)
        tr=ValueTracker(12.)
        obs=self.motion(AA,TT,tr,center,sc,coll=(C,C,C),tail=3.9,r=.17,projection=True,trail_width=3.0)
        obs+=self.motion(BB,TT,tr,center,sc,coll=(A,A,A),tail=3.9,r=.128,projection=False,trail_width=2.8)
        for i in range(3):
            _,qa=coord(12,AA,TT);_,qb=coord(12,BB,TT)
            l=Line(center+sc*qa[i],center+sc*qb[i],stroke_width=2,color=W,stroke_opacity=.7)
            def upd(o,i=i):
                _,aa=coord(tr.get_value(),AA,TT);_,bb=coord(tr.get_value(),BB,TT)
                o.put_start_and_end_on(center+sc*aa[i],center+sc*bb[i])
            l.add_updater(upd);self.add(l);obs.append(l)
        self.fix(text('D(t): diferencia entre posiciones',0,-3.32,31,W,True),text('D(t) = √(Σᵢ ‖rᵢᴬ−rᵢᴮ‖²)',0,-3.96,34,M))
        live=self.live(tr,lambda u:f'D(t) = {np.interp(u,TT,DIFF):.5f}'.replace('.',','),0,-4.66,37,W)
        self.play(tr.animate.set_value(24),run_time=6.15,rate_func=linear)
        self.clean(obs);live.clear_updaters()
        self.fix(text('aᵢ = G Σⱼ≠ᵢ mⱼ (rⱼ−rᵢ)/‖rⱼ−rᵢ‖³',0,-5.43,30,C,True),
                 text('G = m₁ = m₂ = m₃ = 1  ·  modelo adimensional',0,-6.12,25,M),
                 text('Ecuaciones acopladas: gravedad de Newton',0,-6.65,23,M))
        self.wait(3.2)

class Particular(Base):
    def construct(self):
        # Figure-eight is intentionally a planar solution; top view for geometry.
        self.set_camera_orientation(phi=16*DEGREES,theta=-90*DEGREES,zoom=1,focal_distance=1e8)
        self.fix(text('Hay órbitas periódicas',0,6.2,45,W,True),
                 text('Existe una coreografía periódica',0,5.34,31,C,True),
                 text('Figura de ocho · masas iguales · z = 0',0,4.65,27,M))
        center=self.center(0,.95);scale=3.03
        # An actual trajectory of one body over one period used as a labelled reference.
        pts=center+scale*EE[::3,0,:]
        self.add(VMobject(stroke_color=GRID,stroke_width=2).set_points_as_corners(pts))
        self.grid(center,scale,.95,labels=False)
        tr=ValueTracker(0.)
        obs=self.motion(EE,TE,tr,center,scale,tail=2*TE[-1],r=.18,projection=False)
        self.fix(text('Chenciner y Montgomery (2000)',0,-2.55,30,M),text('Caso PARTICULAR en el plano',0,-3.26,39,A,True),
                 text('Sensibilidad ≠ prueba general de caos',0,-4.16,32,W,True),
                 text('La misma ley admite distintas soluciones.',0,-4.83,28,M))
        self.play(tr.animate.set_value(TE[-1]),run_time=6.45,rate_func=linear)
        self.clean(obs);self.wait(1.6)
