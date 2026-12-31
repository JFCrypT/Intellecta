"""ES001 v7: one message follows one causal chain. Timing follows measured narration."""
from manim import *
import json,math,numpy as np
from pathlib import Path
from es001_extension import MarteFullExtension,planet,pulse,curve,block,relay,rover,ptxt,G,BLUE
from es001_hook_source import INK,CYAN,AMBER,CORAL,DIM,streak,dish,xyzring
config.background_color="#020611";config.frame_width=9;config.frame_height=16
class MarteNarrativo(MarteFullExtension):
    def setup(self):
        super().setup();self.schedule=json.loads(Path("schedule.json").read_text());self.markers=[];self.head=None;self.tags=[]
    def period(self,i):return float(self.schedule["blocks"][i-1]["end"]-self.schedule["blocks"][i-1]["start"])
    def replace_head(self,h,sub=None,rt=.25):
        for m in self.tags:self.drop(m)
        self.tags=[]
        self.head=self.fix(ptxt(h,5.90,58,INK));self.tags.append(self.head)
        if sub:
            s=self.fix(ptxt(sub,4.94,36,CYAN));self.tags.append(s)
        for m in self.tags:m.set_opacity(0)
        self.play(*[m.animate.set_opacity(1)for m in self.tags],run_time=rt)
    def caption(self,label,y=-4.0,size=75,c=INK):
        return self.fix(ptxt(label,y,size,c))
    def clear(self,*mobs):
        for m in mobs:
            m.clear_updaters();self.remove(m)
    def advance(self,a,b,col,d,phi,theta,zoom):
        # Keep one luminous envelope; camera motion, trail and position evolve jointly.
        self.travel(a,b,col,d,phi,theta,zoom)
    def endblock(self,n):
        self.markers.append({"block":n,"actual_end":self.time,"target_end":self.schedule["blocks"][n-1]["end"]})
    def construct(self):
        self.start();self.set_camera_orientation(phi=61*DEGREES,theta=-91*DEGREES,zoom=1.55)
        E=np.array([-2.40,.28,-.32]);M=np.array([2.48,-.13,.45]);R1=1.55;R2=1.05
        e=planet(R1,"earth",E,(16,32));m=planet(R2,"mars",M,(15,30));u=(M-E)/np.linalg.norm(M-E)
        a=E+u*R1;b=M-u*R2
        antenna=dish(a-RIGHT*.34);antenna.scale(.72,about_point=a-RIGHT*.34)
        ehalo=Sphere(radius=R1*1.025,resolution=(10,20),fill_color=CYAN,checkerboard_colors=[CYAN,CYAN],fill_opacity=.04,stroke_width=0).move_to(E)
        self.add(e,ehalo,m,antenna)
        h=self.caption("¿UN MENSAJE A MARTE?",5.88,62,INK);self.tags=[h]
        question=self.caption("¿Cuánto tardará en llegar?",4.90,37,CYAN);self.tags.append(question)
        line=streak(a,b,CYAN,.26);self.add(line)
        # 1: immediate departure and delayed arrival, then orbit/distance evidence.
        d=self.period(1)
        s=pulse(a,CYAN,.145);self.add(s)
        rings=VGroup(*[xyzring(.15+.12*i,a+RIGHT*.13*i,CYAN,.60/(1+i),3)for i in range(3)])
        self.add(rings);self.move_camera(phi=57*DEGREES,theta=-79*DEGREES,zoom=1.23,run_time=.065*d,added_anims=[rings.animate.scale(2.6).set_opacity(0)],rate_func=smooth);self.clear(rings,s)
        self.advance(a,b,CYAN,.30*d,62,-103,1.04);self.impact(b,CORAL,dur=.025*d)
        k=self.caption("18 MIN",-3.81,110,AMBER);subl=self.caption("SOLO PARA LLEGAR",-4.85,38,INK)
        self.play(FadeIn(k),FadeIn(subl),run_time=.035*d)
        self.clear(antenna,ehalo,line)
        self.replace_head("EL LÍMITE ES LA LUZ","299.792 km/s en el vacío",.045*d)
        re,rm=1.65,3.1;inc=.27
        oe=lambda t:np.array([re*np.cos(t),re*np.sin(t),0.])
        om=lambda t:np.array([rm*np.cos(t),rm*np.sin(t)*np.cos(inc),rm*np.sin(t)*np.sin(inc)])
        sun=planet(.53,"sun",ORIGIN,(12,24));o1=curve(oe,BLUE,.65,2.3);o2=curve(om,CORAL,.65,2.3)
        self.add(sun,o1,o2);self.move_camera(phi=29*DEGREES,theta=-84*DEGREES,zoom=1.07,run_time=.10*d,added_anims=[e.animate.scale(.35).move_to(oe(.16)),m.animate.scale(.45).move_to(om(.16))],rate_func=smooth)
        self.drop(k);self.drop(subl)
        t=ValueTracker(.16);m.add_updater(lambda q:q.move_to(om(t.get_value())))
        orbitlink=always_redraw(lambda:streak(e.get_center(),m.get_center(),CYAN,.56));self.add(orbitlink)
        law=self.caption("t = d/c",-3.55,72,INK);range1=self.caption("≈ 3–22,4 min por tramo",-4.58,43,AMBER);source=self.caption("Rango aproximado NASA",-5.50,29,DIM)
        self.move_camera(phi=48*DEGREES,theta=-105*DEGREES,zoom=1.02,run_time=.43*d,added_anims=[t.animate.set_value(PI+.16)],rate_func=linear)
        m.clear_updaters();orbitlink.clear_updaters();self.endblock(1)
        # 2: same planets return to route view; response retraces the exact same route.
        d=self.period(2);self.clear(sun,o1,o2,orbitlink);self.drop(law);self.drop(range1);self.drop(source)
        self.replace_head("18 MIN + 18 MIN","Misma distancia en ambos sentidos",.05*d)
        self.move_camera(phi=64*DEGREES,theta=-93*DEGREES,zoom=1.02,run_time=.17*d,added_anims=[e.animate.scale(1/.35).move_to(E),m.animate.scale(1/.45).move_to(M)],rate_func=smooth)
        self.add(line);self.advance(b,a,CORAL,.54*d,60,-77,1.07);self.impact(a,G,dur=.03*d)
        rtt=self.caption("36 MIN",-3.7,113,INK);rttsub=self.caption("IDA Y VUELTA (RTT)",-4.85,38,AMBER)
        self.move_camera(phi=66*DEGREES,theta=-98*DEGREES,zoom=1.02,run_time=.21*d,rate_func=smooth);self.endblock(2)
        # 3–4: same path, same worlds, now pulse turns into 3-way handshake.
        self.drop(rtt);self.drop(rttsub);d=self.period(3)
        self.replace_head("¿Y PARA CONECTARSE?","TCP · tres mensajes",.06*d)
        lab=self.caption("SYN",3.84,74,CYAN);clock=self.caption("0 MIN",-3.75,93,INK)
        arrow=self.caption("TIERRA  →  MARTE",-2.30,31,DIM)
        self.advance(a,b,CYAN,.71*d,56,-82,1.06);self.impact(b,CORAL,dur=.06*d)
        clock=self.swap(clock,ptxt("18 MIN",-3.75,100,AMBER),.05*d)
        self.move_camera(phi=62*DEGREES,theta=-93*DEGREES,run_time=.12*d,rate_func=smooth);self.endblock(3)
        d=self.period(4)
        lab=self.swap(lab,ptxt("SYN-ACK",3.84,69,AMBER),.035*d)
        arrow=self.swap(arrow,ptxt("MARTE  →  TIERRA",-2.30,31,DIM),.025*d)
        self.advance(b,a,CORAL,.32*d,64,-105,1.04);self.impact(a,G,dur=.03*d)
        clock=self.swap(clock,ptxt("36 MIN",-3.75,100,INK),.025*d)
        state=self.caption("TIERRA ESTABLECIDA",-4.88,38,G)
        lab=self.swap(lab,ptxt("ACK",3.84,74,CYAN),.035*d)
        arrow=self.swap(arrow,ptxt("TIERRA  →  MARTE",-2.30,31,DIM),.025*d)
        self.advance(a,b,CYAN,.32*d,60,-78,1.05);self.impact(b,G,dur=.03*d)
        clock=self.swap(clock,ptxt("54 MIN",-3.75,105,AMBER),.025*d)
        state=self.swap(state,ptxt("MARTE ESTABLECIDO",-4.88,38,G),.03*d)
        extra=self.caption("Sin otros retardos ni pérdidas",-5.86,29,DIM)
        self.move_camera(phi=64*DEGREES,theta=-90*DEGREES,run_time=.10*d,rate_func=smooth)
        self.endblock(4)
        # 5: same path splits into two equal-distance channels, identical propagation time.
        d=self.period(5);self.drop(lab);self.drop(clock);self.drop(arrow);self.drop(state);self.drop(extra)
        self.replace_head("¿Y SI MANDAMOS MÁS DATOS?","Igual distancia y propagación",.06*d)
        self.clear(e,m,line)
        lanes=[(-1.24,CYAN,10,.135),(1.24,AMBER,4,.34)]
        time=ValueTracker(0);packets=[];paths=[];endpts=[]
        for y,col,n,space in lanes:
            A=np.array([-3.15,y,0.]);B=np.array([3.15,y,0.]);p=streak(A,B,col,.42);paths.append(p);self.add(p)
            for offset in [-.23,.23]:
                p=Line(A+[0,offset,0],B+[0,offset,0],color=col,stroke_width=2,stroke_opacity=.24);paths.append(p);self.add(p)
            p=block(.48,col,A);q=block(.48,col,B);self.add(p,q);endpts.extend([p,q])
            for k in range(n):
                q=block(.20,col,A,0)
                def shift(o,k=k,A=A,B=B,space=space):
                    ph=time.get_value()-k*space;o.move_to(A+(B-A)*np.clip(ph,0,1));o.set_opacity(1 if 0<=ph<=1 else 0)
                self.add(q);q.add_updater(shift);packets.append(q)
        lo=self.caption("TASA BAJA",3.48,35,AMBER);hi=self.caption("TASA ALTA",-2.82,35,CYAN)
        self.move_camera(phi=35*DEGREES,theta=-79*DEGREES,zoom=1.09,run_time=.56*d,added_anims=[time.animate.set_value(1)],rate_func=linear)
        answer=self.caption("MISMO RETARDO",-4.2,63,INK);proof=self.caption("El primer bit llega al mismo tiempo",-5.14,34,G)
        flashes=[pulse(np.array([3.15,y,0]),G,.21)for y,*_ in lanes];self.add(*flashes)
        self.move_camera(phi=45*DEGREES,theta=-103*DEGREES,zoom=1.11,run_time=.38*d,added_anims=[time.animate.set_value(2.25)],rate_func=linear)
        for p in packets:p.clear_updaters()
        self.endblock(5)
        # 6: flowing blocks are counted into the bandwidth-delay product.
        d=self.period(6);self.drop(lo);self.drop(hi);self.drop(answer);self.drop(proof)
        self.replace_head("¿CUÁNTO HAY EN VUELO?","1 Mbit/s  ×  RTT 36 min",.05*d)
        self.clear(*packets,*paths,*endpts,*flashes)
        count=ValueTracker(0);cubes=[]
        for k in range(27):
            pos=np.array([(k%3-1)*1.03,((k//3)%3-1)*1.03,(k//9-1)*1.03])
            col=interpolate_color(ManimColor("#1367D9"),ManimColor(CYAN),.30+.61*(k//9/2))
            cube=block(.81,col,pos,0);cube.add_updater(lambda o,k=k:o.set_opacity(1 if count.get_value()>=k+1 else 0));self.add(cube);cubes.append(cube)
        digits=VGroup(*[ptxt(f"{10*i} MB",-3.9,98,AMBER).set_opacity(1 if i==0 else 0)for i in range(28)])
        self.fix(digits)
        def num(g):
            i=min(27,int(count.get_value()+1e-7))
            for k,q in enumerate(g):q.set_opacity(1 if k==i else 0)
        digits.add_updater(num)
        expr=self.caption("1.000.000 bit/s × 2.160 s ÷ 8",-5.05,35,INK)
        self.move_camera(phi=54*DEGREES,theta=-120*DEGREES,zoom=1.15,run_time=.76*d,added_anims=[count.animate.set_value(27)],rate_func=linear)
        digits.clear_updaters()
        for p in cubes:p.clear_updaters()
        res=self.caption("270 MB DECIMALES SIN CONFIRMAR",-5.97,32,CYAN)
        self.move_camera(phi=68*DEGREES,theta=-146*DEGREES,zoom=1.12,run_time=.19*d,rate_func=smooth);self.endblock(6)
        # 7: a real orbital obstruction introduces the problem; no magical relay around the Sun.
        d=self.period(7)
        self.drop(digits);self.drop(expr);self.drop(res);self.clear(*cubes)
        self.replace_head("¿Y SI EL ENLACE SE CORTA?","Ejemplo: contacto orbital",.055*d)
        ctr=np.array([.70,0.,0.]);ter=np.array([-3.45,0.,0.]);R=1.45;rr=2.32;inc=PI/4
        orb=lambda t:ctr+rr*np.array([np.cos(t),np.sin(t)*np.cos(inc),np.sin(t)*np.sin(inc)])
        mars=planet(R,"mars",ctr,(18,36));earth=planet(.52,"earth",ter,(13,26));r=rover(ctr+RIGHT*(R+.13));sat=relay(orb(0));orbit=curve(orb,BLUE,.7,3)
        self.add(mars,earth,r,sat,orbit)
        # Blocked ray ends at Mars's surface rather than passing through solid planet.
        source=orb(0);obstruction=ctr+RIGHT*R
        bad=streak(source,obstruction,CORAL,.7);self.add(bad)
        q=pulse(source,CORAL,.12);self.add(q)
        self.move_camera(phi=43*DEGREES,theta=-99*DEGREES,zoom=1.10,run_time=.41*d,added_anims=[q.animate.move_to(obstruction)],rate_func=smooth)
        self.impact(obstruction,CORAL,dur=.05*d);self.clear(q,bad)
        lost=self.caption("SIN CONTACTO",-4.03,76,CORAL);ack=self.caption("La confirmación debe esperar",-5.05,37,INK)
        self.move_camera(phi=48*DEGREES,theta=-85*DEGREES,zoom=1.08,run_time=.485*d,rate_func=smooth)
        self.endblock(7)
        # 8: the same rover/relay setup now shows store-carry-forward.
        d=self.period(8);self.drop(lost);self.drop(ack)
        self.replace_head("RED TOLERANTE A DEMORAS","DTN · guardar y reenviar",.05*d)
        phase=self.caption("RECIBE",-4.08,72,CYAN);sub=self.caption("Bundle del rover",-5.04,36,INK)
        self.advance(ctr+RIGHT*(R+.13),orb(0),AMBER,.15*d,43,-79,1.09);self.impact(orb(0),AMBER,dur=.03*d)
        phase,sub=self.swap_pair(phase,sub,ptxt("GUARDA Y TRANSPORTA",-4.08,66,AMBER),ptxt("Mientras no hay contacto",-5.04,35,INK),.05*d)
        angle=ValueTracker(0);sat.add_updater(lambda q:q.move_to(orb(angle.get_value())))
        bundle=block(.245,AMBER,orb(0)+OUT*.45);bundle.add_updater(lambda q:q.move_to(orb(angle.get_value())+OUT*.45));self.add(bundle)
        self.move_camera(phi=54*DEGREES,theta=-75*DEGREES,zoom=1.12,run_time=.45*d,added_anims=[angle.animate.set_value(PI)],rate_func=linear)
        sat.clear_updaters();bundle.clear_updaters();self.clear(bundle)
        phase,sub=self.swap_pair(phase,sub,ptxt("REENVÍA",-4.08,81,G),ptxt("Cuando aparece contacto",-5.04,36,INK),.045*d)
        forward=streak(orb(PI),ter,CYAN,.40);self.add(forward)
        self.advance(orb(PI),ter+RIGHT*.52,CYAN,.20*d,61,-98,1.06);self.impact(ter+RIGHT*.52,G,dur=.025*d)
        self.endblock(8)
        # 9: loop back to original two planets and message; no absolute bans.
        d=self.period(9)
        self.drop(phase);self.drop(sub);self.clear(r,sat,orbit,forward)
        self.replace_head("TCP/IP NO ES IMPOSIBLE","Lo que cambia es el diseño de la red",.045*d)
        self.move_camera(phi=65*DEGREES,theta=-94*DEGREES,zoom=1.08,run_time=.19*d,added_anims=[earth.animate.scale(1.16/.52).move_to(E),mars.animate.scale(1.05/R).move_to(M)],rate_func=smooth)
        a2=E+u*1.16;b2=M-u*1.05;track=streak(a2,b2,CYAN,.45);self.add(track)
        self.advance(a2,b2,CYAN,.35*d,59,-80,1.06);self.impact(b2,G,dur=.025*d)
        bp=self.caption("BPv7 puede usar TCPCLv4",-3.55,40,INK);last=self.caption("LA LUZ SIGUE TARDANDO.",-4.65,51,AMBER);cav=self.caption("DTN no garantiza entrega ni quita el retardo.",-5.78,29,DIM)
        self.advance(b2,a2,CORAL,.30*d,64,-100,1.04);self.impact(a2,G,dur=.025*d)
        self.move_camera(phi=61*DEGREES,theta=-89*DEGREES,zoom=1.05,run_time=.065*d,rate_func=smooth)
        self.endblock(9)
        Path("visual_boundaries.json").write_text(json.dumps(self.markers,indent=2))
