"""ES003 v7 continuation; same v6 visual design, input relabeled per user. Manim CE 0.19, silent."""
from manim import *
import numpy as np
from toy_llm_v7 import *
from timing_v8 import NarrativeTiming
from ES003_v8_apertura import BG,CY,AM,MI,WH,SO,BL,MAG,DARK,text,ring,glow_ring,glow_path,ball,acc_arc
config.frame_width=9;config.frame_height=16;config.pixel_width=720;config.pixel_height=1280;config.frame_rate=24;config.background_color=BG
COL=[BL,MAG,CY,SO,AM,MI];LAB=['¿','Tomamos','café','?','sí','no'];P0=D['probs'];XX=[-2.85,-.95,.95,2.85]

def p(x,y,z=0.):return np.array([x,y,z])
def fmt(x,n=3):
 if abs(x)<.5*10**(-n):x=0
 return f'{x:.{n}f}'.replace('-', '−').replace('.',',')
def vec(x,n=3):return '['+'; '.join(fmt(float(v),n) for v in x)+']'
def line(a,b,c=CY,width=3,opacity=1.):return Line(a,b,stroke_color=c,stroke_width=width,stroke_opacity=opacity)
def arrow(a,b,c=CY,w=4):return Arrow(a,b,buff=0,color=c,stroke_width=w,max_tip_length_to_length_ratio=.19)
def curve(a,b,c,z=1.0):
 a=np.array(a);b=np.array(b);return CubicBezier(a,a+(b-a)*.30+p(0,0,z),a+(b-a)*.68+p(0,0,z),b).set_stroke(c,3)
def glow_dot(a,c=CY,r=.13):return VGroup(Dot(a,radius=r*2,color=c,fill_opacity=.14),Dot(a,radius=r,color=c,fill_opacity=1))
def make_prism(a,w,h=.44,d=.24,c=CY):
 w=max(.01,float(w));return Prism(dimensions=[w,h,d],fill_color=c,fill_opacity=.90,stroke_color=c,stroke_width=.3).move_to(a)

class Cinema(NarrativeTiming,ThreeDScene):
 def setup_stage(self,phi=25,theta=-90,zoom=1.0):
  self.set_camera_orientation(phi=phi*DEGREES,theta=theta*DEGREES,zoom=zoom)
  try:self.renderer.camera.light_source.move_to([-4,3,7])
  except Exception:pass
  rng=np.random.default_rng(8787);stars=VGroup(*[Dot(p(float(rng.uniform(-4.3,4.3)),float(rng.uniform(-7.7,7.7)),-2.2),radius=float(rng.uniform(.008,.018)),color=BL,fill_opacity=float(rng.uniform(.08,.24))) for i in range(38)])
  grid=VGroup(*[line(p(x,-7.5,-2.5),p(x,7.5,-2.5),BL,.7,.08) for x in np.linspace(-4.1,4.1,7)],*[line(p(-4.3,y,-2.5),p(4.3,y,-2.5),BL,.7,.07) for y in np.linspace(-7.2,7.2,11)]);self.add(stars,grid)
  self.fixed(text('INTELLECTA  /  ES003',22,CY,True,x=-2.40,y=7.37),text('DECODER CAUSAL · TOY',21,SO,True,x=2.49,y=7.37)); self.tracer=VGroup(Circle(radius=.20,color=AM,stroke_width=2).move_to([0,7.37,0]),text('?',21,AM,True,x=0,y=7.37,w=.30));self.fixed(self.tracer)
 def fixed(self,*m):self.add_fixed_in_frame_mobjects(*m)
 def orient(self,*m):self.add_fixed_orientation_mobjects(*m)
 def title(self,s,hint=''):
  self.fixed(text(s,43,WH,True,y=6.44));
  if hint:self.fixed(text(hint,28,SO,False,y=5.52))
 def footer(self,s,hint='',y=-5.75):
  self.fixed(text(s,34,AM,True,y=y));
  if hint:self.fixed(text(hint,26,SO,False,y=y-.71))
 def label3(self,s,a,c=WH,size=32,w=1.75):
  t=text(s,size,c,True,w=w).move_to(a);
  if c!=BG:t.set_stroke(BG,width=3,background=True)
  self.orient(t);return t
 def pulse(self,path,c=CY,t=.55,r=.125):
  d=glow_dot(path.get_start(),c,r);self.add(d);self.play(MoveAlongPath(d,path,rate_func=linear),run_time=t);self.remove(d)
 def node(self,center,r,c):
  b=ball(np.array(center),r,c);self.add(b);return b
 def fade(self,*m,rt=.32):self.play(*[FadeOut(q) for q in m],run_time=rt)

class S01Embed(Cinema):
 def construct(self):
  self.setup_stage(phi=30);self.title('Abramos la máquina','IDs ficticios · «café» lleva un espacio inicial.')
  ys=3.68;tokens=[];labs=[]
  for i,x in enumerate(XX):
   q=self.node(p(x,ys,.25),.42,COL[i]);tokens.append(q);labs.append(self.label3(LAB[i],p(x,ys+.87,.35),COL[i],34,1.75));self.label3(str(i),p(x-.34,ys-.74,.30),SO,25,.6)
  tokens[-1].add(glow_ring(p(XX[-1],ys,.25),.57,AM));self.play(Indicate(tokens[-1][0],color=AM,scale_factor=1.06),run_time=.25)
  # Every token flows into one shared embedding manifold. Gates in x-z plane, x-dimension arrows on real 2D plane.
  fields=VGroup(*[glow_ring(p(x,1.95,0),.64,COL[i]) for i,x in enumerate(XX)]);self.add(fields)
  paths=[curve(p(x,ys,.25),p(x,1.38,0),COL[i],.6) for i,x in enumerate(XX)];rails=VGroup(*[glow_path(q,COL[i]) for i,q in enumerate(paths)]);self.play(Create(rails),run_time=.50)
  self.move_camera(phi=23*DEGREES,theta=-84*DEGREES,added_anims=[*[(MoveAlongPath(b,path,rate_func=linear)) for b,path in zip(tokens,paths)],Rotate(fields,.02,axis=UP)],run_time=.8)
  vals=[]
  for i,x in enumerate(XX):vals.append(self.label3(vec(D['X'][i],0),p(x,.22,.18),COL[i],29,1.85))
  self.play(*[Flash(b[0],color=COL[i],flash_radius=.47,num_lines=8) for i,b in enumerate(tokens)],run_time=.42)
  # Explicit planar space below; arrows share one origin, not fictitious depth components.
  origin=p(-.5,-3.43,.0);s=1.65
  axes=VGroup(arrow(origin+p(-2.10,0),origin+p(2.80,0),SO,2.7),arrow(origin+p(0,-.66),origin+p(0,2.77),SO,2.7))
  plane=VGroup(*[line(origin+p(i*s,-.60),origin+p(i*s,2.5),BL,1.1,.20) for i in [-1,0,1]],*[line(origin+p(-2.1,i*s),origin+p(2.7,i*s),BL,1.1,.20) for i in [0,1]])
  self.add(plane);self.play(Create(axes),run_time=.35)
  self.label3('x₁',origin+p(2.72,-.34,.10),SO,24,.7);self.label3('x₂',origin+p(-.38,2.62,.1),SO,24,.7)
  vecs=VGroup(*[arrow(origin,origin+p(*D['X'][i])*s,COL[i],5) for i in range(3)])
  self.move_camera(phi=13*DEGREES,theta=-90*DEGREES,added_anims=[LaggedStart(*[GrowArrow(q) for q in vecs],lag_ratio=.2)],run_time=.95)
  self.fixed(text('X₁ = X₄',27,SO,True,y=-4.62));self.footer('Xᵢ = E[tᵢ,:] + Pᵢ','Embeddings + posición · plano real de dimensión 2.')
  self.play(Indicate(vals[0],color=BL,scale_factor=1.08),Indicate(vals[3],color=SO,scale_factor=1.08),run_time=.5);self.wait(1.85)

class S02Query(Cinema):
 def construct(self):
  self.setup_stage(phi=25);self.title('El último token consulta','Q: consulta · K: clave · V: valor')
  keys=[];labels=[]
  for i,x in enumerate(XX):
   self.label3(LAB[i],p(x,4.67,.26),COL[i],30,1.8);q=self.node(p(x,3.02,.22),.46,COL[i]);keys.append(q);labels.append(self.label3(vec(D['K'][i],0),p(x,3.91,.18),COL[i],28,1.7))
  query=p(0,-.58,.23);self.node(query,.73,AM);self.label3('Q₄ = '+vec(D['Q'][3],0),p(0,-1.75,.2),AM,31,5.1)
  paths=[curve(query,p(x,3.02,.22),COL[i],1.0) for i,x in enumerate(XX)]
  rays=VGroup(*[glow_path(path,COL[i]) for i,path in enumerate(paths)]);self.play(Create(rays),run_time=.60)
  ds=[glow_dot(query,COL[i],.13) for i in range(4)];self.add(*ds)
  self.move_camera(phi=34*DEGREES,theta=-84*DEGREES,added_anims=[*[MoveAlongPath(d,q,rate_func=linear) for d,q in zip(ds,paths)]],run_time=.85);self.remove(*ds)
  for i,qpath in enumerate(paths): self.pulse(qpath,COL[i],t=.36,r=.11)
  # Scores written from exact dot products; no interpretation of semantic similarity beyond model compatibility.
  scores=[]
  for i,x in enumerate(XX):
   t=text(fmt(float(D['S'][3,i])),34,COL[i],True,x=x,y=-3.17,w=1.72);self.fixed(t);scores.append(t)
  self.fixed(text('S₄ : puntuaciones',27,SO,True,y=-2.49))
  self.play(*[Flash(k[0],color=COL[i],flash_radius=.58,num_lines=10) for i,k in enumerate(keys)],run_time=.45)
  self.fixed(text('Q=XW_Q · K=XW_K · V=XW_V',29,SO,True,y=-4.54));self.footer('S = QKᵀ / √d_k','d_k=2 · W_Q=W_K=I (toy).')
  self.move_camera(phi=24*DEGREES,theta=-90*DEGREES,added_anims=[Indicate(scores[1],color=MAG,scale_factor=1.1)],run_time=.62);self.wait(2.0)

class S03Mask(Cinema):
 def construct(self):
  self.setup_stage(phi=19);self.title('El futuro está cerrado','La consulta recorre el prefijo: nada de mirar adelante.')
  ky=3.56;gy=1.94;qy=.39;bottom=-3.66;barh=2.24
  for i,x in enumerate(XX):
   self.label3(LAB[i],p(x,4.44,.2),COL[i],28,1.8);self.node(p(x,ky,.25),.37,COL[i])
  gates=VGroup(*[glow_ring(p(x,gy,.05),.60,CY if i==0 else MAG) for i,x in enumerate(XX)]);self.add(gates)
  q=self.node(p(XX[0],qy,.32),.36,AM)
  # Four actual probability columns, geometric heights in common scale.
  rails=VGroup(*[line(p(x,bottom),p(x,bottom+barh),SO,1.4,.28) for x in XX]);self.add(rails)
  def exact_state(i):
   labs=[];wlabels=[];beams=[];bars=[]
   for j,x in enumerate(XX):
    labs.append(text('0' if j<=i else '−∞',30,CY if j<=i else MAG,True,w=1.2).move_to(p(x,gy+.56,.20)).set_stroke(BG,width=3,background=True))
    v=float(D['A'][i,j]);wlabels.append(text(fmt(v),27,COL[j] if j<=i else SO,True,w=1.7).move_to(p(x,bottom-.45,.2)))
    bars.append(Prism(dimensions=[.95,max(.009,barh*v),.28],fill_color=COL[j],fill_opacity=0 if v==0 else .90,stroke_width=.2 if v else 0,stroke_color=COL[j]).move_to(p(x,bottom+barh*v/2,.12)))
    if j<=i:beams.append(VMobject().set_points_smoothly([p(XX[i],qy,.32),p(x,gy,.05),p(x,ky,.25)]).set_stroke(COL[j],2.2+4*v))
   label=text(f'consulta {i+1}',29,AM,True,w=1.68).move_to(p(XX[i],-.33,.3));return labs,wlabels,beams,bars,label
  labs,wl,beams,bars,label=exact_state(0);self.orient(*labs,*wl,label);self.add(*bars);self.play(*[Create(b) for b in beams],run_time=.45);self.wait(.40)
  for i in range(1,4):
   # Delete old figures before any geometric interpolation, so no stale labels.
   self.remove(*labs,*wl,*beams,label);newlabs,newwl,newb,newbars,newlabel=exact_state(i)
   self.play(q.animate.move_to(p(XX[i],qy,.32)),gates[i].animate.set_color(CY),*[ReplacementTransform(a,b) for a,b in zip(bars,newbars)],run_time=.45)
   labs,wl,beams,bars,label=newlabs,newwl,newb,newbars,newlabel;self.orient(*labs,*wl,label);self.play(*[Create(b) for b in beams],run_time=.32);self.wait(.37)
  self.fixed(text('Mᵢⱼ = 0 si j≤i; −∞ si j>i',30,WH,True,y=-4.82));self.footer('A = softmax por fila(S + M)','Futuro: peso 0. Cada fila suma 1 antes de redondear.')
  self.play(Indicate(q[0],color=AM,scale_factor=1.08),run_time=.45);self.wait(1.7)

class S04Values(Cinema):
 def construct(self):
  self.setup_stage(phi=24);self.title('La atención suma valores','No suma claves. Multiplica cada V por su peso.')
  for i,x in enumerate(XX):
   self.node(p(x,3.57,.2),.32,COL[i]);self.label3(fmt(float(D['A'][3,i])),p(x,4.29,.2),COL[i],28,1.65);self.label3(vec(D['V'][i],0),p(x,2.76,.2),COL[i],27,1.6)
  origin=p(-2.90,-3.63,0.0);scale=2.58
  grid=VGroup(*[line(origin+p(k*scale,0),origin+p(k*scale,4.85),BL,1,.22) for k in [1,2]],*[line(origin+p(0,k*scale),origin+p(5.8,k*scale),BL,1,.22) for k in [1]])
  axes=VGroup(arrow(origin,origin+p(5.98,0),SO,2.3),arrow(origin,origin+p(0,4.95),SO,2.3));self.add(grid,axes)
  self.label3('v₁',origin+p(5.85,-.31,.04),SO,25,.7);self.label3('v₂',origin+p(-.40,4.74,.04),SO,25,.7)
  for k in [1,2]:self.label3(str(k),origin+p(k*scale,-.31,.04),SO,21,.55)
  self.label3('1',origin+p(-.35,scale,.04),SO,21,.55)
  pos=origin.copy()
  for i,x in enumerate(XX):
   delta=D['A'][3,i]*D['V'][i];end=pos+p(*delta)*scale
   wire=curve(p(x,3.57,.2),pos,COL[i],1.0);w=glow_path(wire,COL[i]);self.add(w);d=glow_dot(wire.get_start(),COL[i],.09);self.add(d);self.play(MoveAlongPath(d,wire,rate_func=linear),run_time=.31);self.remove(d,w)
   a=arrow(pos,end,COL[i],6.0);self.play(GrowArrow(a),run_time=.42);self.add(Dot(end,radius=.055,color=COL[i]));pos=end
  r=arrow(origin,pos,AM,7.0);self.move_camera(phi=10*DEGREES,theta=-90*DEGREES,added_anims=[GrowArrow(r)],run_time=.65)
  self.fixed(text('O₄ ≈ '+vec(D['O'][3]),36,AM,True,y=-4.61));self.footer('O = A V W_O','W_O=I · W_V=diag(2,4) · cuatro contribuciones.')
  self.play(Indicate(r,color=AM,scale_factor=1.03),run_time=.65)
  self.wait(1.95)

class S05Block(Cinema):
 def construct(self):
  self.setup_stage(phi=22);self.title('El flujo atraviesa el bloque','Una cabeza · un bloque decoder post-LN didáctico')
  # A 3D circuit with two visible bypasses; each signal enters a sum+LN node.
  x=p(-1.65,3.76,.2);o=p(1.65,3.76,.2);h1=p(0,1.42,.35);mlp=p(1.55,-.74,.2);h2=p(0,-2.91,.35)
  self.node(x,.49,CY);self.node(o,.49,AM);self.label3('X₄ '+vec(D['X'][3],0),x+p(0,.91,.12),CY,28,2.9);self.label3('O₄ '+vec(D['O'][3]),o+p(0,.91,.12),AM,26,3.2)
  for a,c in [(x,CY),(o,AM)]:
   q=curve(a,h1,c,1.10);w=glow_path(q,c);self.play(Create(w),run_time=.30);self.pulse(q,c,.30)
  b1=self.node(h1,.67,CY);self.label3('Σ + LN',h1+p(1.98,.12,.20),CY,28,2.1);self.label3('H₁ ≈ '+vec(D['H1'][3]),p(0,.29,.3),CY,29,5.0)
  bypass=CubicBezier(h1,p(-3.38,.9,1),p(-3.38,-2.25,.63),h2).set_stroke(CY,3);mlp_in=curve(h1,mlp,MAG,.85);mlp_out=curve(mlp,h2,MAG,.82)
  self.play(Create(glow_path(bypass,CY)),Create(glow_path(mlp_in,MAG)),run_time=.42)
  self.pulse(mlp_in,MAG,.42);self.node(mlp,.50,MAG);self.label3('MLP',mlp+p(0,0,.57),BG,27,1.4);self.label3(vec(D['F'][3]),mlp+p(.65,-.92,.15),MAG,26,2.45)
  self.play(Create(glow_path(mlp_out,MAG)),run_time=.28);a=glow_dot(h1,CY,.13);b=glow_dot(mlp,MAG,.13);self.add(a,b);self.move_camera(phi=15*DEGREES,theta=-85*DEGREES,added_anims=[MoveAlongPath(a,bypass,rate_func=linear),MoveAlongPath(b,mlp_out,rate_func=linear)],run_time=.68);self.remove(a,b)
  d1=glow_dot(h1,CY,.10);d2=glow_dot(mlp,MAG,.10);self.add(d1,d2);self.play(MoveAlongPath(d1,bypass,rate_func=linear),MoveAlongPath(d2,mlp_out,rate_func=linear),run_time=.8);self.remove(d1,d2)
  b2=self.node(h2,.70,AM);self.label3('Σ + LN',h2+p(1.98,.13,.20),AM,28,2.1);self.label3('h₄ ≈ '+vec(D['H2'][3]),p(0,-4.03,.2),AM,30,5.0)
  self.fixed(text('H₁=LN(X+O) · H₂=LN(H₁+MLP(H₁))',29,WH,True,y=-4.92),text('LN(v)=(v−μ)/√(σ²+ε)',30,CY,True,y=-5.54),text('MLP=ReLU(H₁W₁)W₂',30,MAG,True,y=-6.12),text('ε=10⁻⁵ · W₁=I, W₂=0,5I',24,SO,False,y=-6.69));self.wait(2.25)

class S06Logits(Cinema):
 def construct(self):
  self.setup_stage(phi=15);self.title('Seis tokens compiten','El último vector se proyecta al vocabulario del toy.')
  labels=LAB;z=D['Z'][-1];pp=D['probs'];ys=[3.63-i*1.15 for i in range(6)];stem=p(.15,4.43,0)
  self.label3('h₄ ≈ '+vec(D['H2'][3]),p(0,4.68,.2),CY,31,6.0)
  zero=line(p(.12,-2.72,.0),p(.12,4.05,.0),SO,2.2,.65);self.add(zero)
  for i,y in enumerate(ys):self.label3(labels[i],p(-3.07,y,.18),COL[i],30,1.75)
  bars=[];vl=[]
  for i,(y,v) in enumerate(zip(ys,z)):
   w=max(.01,abs(v)*1.02);b=make_prism(p(.12+v*.51,y,.12),w,.51,.29,COL[i]);bars.append(b);vl.append(text(fmt(float(v),2),27,COL[i],True,w=1.35).move_to(p(3.18,y,.2)))
  self.play(LaggedStart(*[GrowFromEdge(b,RIGHT if v<0 else LEFT) for b,v in zip(bars,z)],lag_ratio=.07),run_time=.55);self.orient(*vl)
  old_title=text('LOGITS',25,SO,True,y=-3.45);old_formula=text('z = h W_salida + b',34,AM,True,y=-5.75);old_hint=text('Puntuaciones con signo; aún no son probabilidades.',26,SO,False,y=-6.46);self.fixed(old_title,old_formula,old_hint)
  # A sweep of light through six candidates, then numerical labels disappear during the transformation.
  paths=[curve(stem,p(.12,y,.12),COL[i],.40) for i,y in enumerate(ys)];ds=[glow_dot(q.get_start(),COL[i],.075) for i,q in enumerate(paths)];self.add(*ds);self.move_camera(phi=24*DEGREES,theta=-87*DEGREES,added_anims=[*[MoveAlongPath(d,q,rate_func=linear) for d,q in zip(ds,paths)]],run_time=.8);self.remove(*ds);self.wait(.65)
  self.remove(*vl,old_title,old_formula,old_hint);self.remove_fixed_in_frame_mobjects(old_title,old_formula,old_hint)
  # Remove exact objects before changing bar coordinates: no stale or overlapping values.
  base=-1.70;span=4.7;new=[]
  for i,(y,v) in enumerate(zip(ys,pp)):
   w=span*v;b=make_prism(p(base+w/2,y,.12),w,.51,.29,COL[i]);new.append(b)
  self.move_camera(phi=12*DEGREES,theta=-90*DEGREES,added_anims=[*[ReplacementTransform(a,b) for a,b in zip(bars,new)],zero.animate.shift(LEFT*(.12-base))],run_time=.85)
  for i,(y,v) in enumerate(zip(ys,pp)):self.label3(fmt(float(v)*100,1)+'%',p(3.18,y,.2),COL[i],29,1.55)
  self.fixed(text('SOFTMAX',30,SO,True,y=-3.45));self.footer('pⱼ = exp(zⱼ) / Σ exp(zₖ)','Temperatura 1 · suma 1 antes de redondear.')
  self.play(Indicate(new[4],color=AM,scale_factor=1.05),run_time=.60);self.play(Indicate(new[5],color=MI,scale_factor=1.07),run_time=.6);self.play(Indicate(new[4],color=AM,scale_factor=1.025),Indicate(new[5],color=MI,scale_factor=1.025),run_time=.6);self.wait(1.95)

class S07Choose(Cinema):
 def construct(self):
  self.setup_stage(phi=16);self.title('Ahora, volvamos a la pregunta','La distribución es la misma para ambas reglas.')
  # Ring (6 individual exact sectors) within single machine. Its unrolling represents cumulative probability.
  center=p(0,2.30,.25);core=self.node(center,.46,CY);circ=Circle(radius=1.72,color=CY,stroke_width=1.2,stroke_opacity=.33).move_to(center);self.add(circ)
  seg=[];acc=PI/2
  for i,q in enumerate(P0):
   a=acc_arc(center,acc,-TAU*float(q),1.90,COL[i],11);seg.append(a);acc-=TAU*float(q)
  self.play(*[Create(a) for a in seg],run_time=.70)
  self.label3('SÍ',p(-2.75,2.28,.25),AM,40,1.6);self.label3('NO',p(2.75,2.28,.25),MI,40,1.6)
  self.fixed(text('MÁXIMO → SÍ (62,9%)',32,AM,True,y=4.63));self.play(Indicate(seg[4],color=AM,scale_factor=1.03),run_time=.55)
  # CDF bar with actual compact ID order; one contiguous interval per candidate.
  yy=-.85;left=-3.69;span=7.38;cum=np.r_[0.,np.cumsum(P0)];rects=[]
  for j,v in enumerate(P0):rects.append(make_prism(p(left+span*(cum[j]+v/2),yy,.13),span*v,.56,.25,COL[j]))
  trails=[curve(a.get_center(),b.get_center(),COL[i],.35) for i,(a,b) in enumerate(zip(seg,rects))];dots=[glow_dot(q.get_start(),COL[i],.07) for i,q in enumerate(trails)];self.add(*dots);self.play(*[MoveAlongPath(d,q,rate_func=linear) for d,q in zip(dots,trails)],run_time=.48);self.remove(*dots);self.play(LaggedStart(*[GrowFromEdge(b,LEFT) for b in rects],lag_ratio=.06),run_time=.47)
  # Exact intervals for yes/no on same bar; four smaller intervals remain separate.
  self.label3('sí',p(left+span*(cum[4]+P0[4]/2),yy,.48),BG,31,2.0);self.label3('no',p(left+span*(cum[5]+P0[5]/2),yy,.48),BG,29,1.25)
  self.label3('0',p(left,yy-.64,.2),SO,23,.60);self.label3('1',p(left+span,yy-.64,.2),SO,23,.60)
  path=Line(p(left,yy-1.15,.3),p(left+span*.85,yy-1.15,.3));mark=glow_dot(path.get_start(),WH,.14);self.add(mark)
  self.play(MoveAlongPath(mark,path,rate_func=linear),run_time=1.0);x=left+span*.85;pointer=arrow(p(x,yy-1.03,.3),p(x,yy-.32,.3),WH,4.2);self.add(pointer)
  self.label3('u=0,85',p(x,yy-1.64,.3),WH,28,1.50)
  self.fixed(text('MUESTREO → NO (23,1%)',36,MI,True,y=-3.62),text('0,769 ≤ 0,85 < 1',32,WH,True,y=-4.40));self.footer('Solo cambió la regla','u fijado para ilustrar el muestreo; normalmente aleatorio.')
  self.wait(1.95)

class S08Repeat(Cinema):
 def construct(self):
  self.setup_stage(phi=28);self.title('El token vuelve al modelo','Cada vez se usa el prefijo ampliado que se eligió.')
  c=p(0,3.22,.20);core=self.node(c,.76,CY);rings=VGroup(*[Circle(radius=1.12+i*.18,color=CY,stroke_width=1.5,stroke_opacity=.67).rotate(.45+i*.60,axis=RIGHT).move_to(c) for i in range(3)]);self.add(rings);self.label3('¿Tomamos café?',p(0,4.58,.18),WH,37,6.9)
  left=p(-2.35,.15,.15);right=p(2.35,.15,.15)
  paths=[curve(c,left,AM,1.05),curve(c,right,MI,1.05)];self.play(*[Create(glow_path(q,c)) for q,c in zip(paths,[AM,MI])],run_time=.40)
  d=[glow_dot(c,AM,.15),glow_dot(c,MI,.15)];self.add(*d);self.play(*[MoveAlongPath(a,b,rate_func=linear) for a,b in zip(d,paths)],run_time=.60);self.remove(*d)
  self.node(left,.54,AM);self.node(right,.54,MI);self.label3('sí',left+p(0,0,.73),BG,43,1.38);self.label3('no',right+p(0,0,.73),BG,43,1.38)
  # The two possible prefices are separate runs, not a paired output. Both enter one next-distribution stage.
  self.label3('¿Tomamos café? sí',left+p(.55,-1.03,.24),AM,28,3.4);self.label3('¿Tomamos café? no',right+p(-.55,-1.03,.24),MI,28,3.4)
  nxt=p(0,-3.35,.25);self.node(nxt,.77,CY);self.label3('p',nxt+p(0,0,.50),BG,44,.9)
  pp=[curve(left,nxt,AM,1.05),curve(right,nxt,MI,1.05)];self.add(pp[0].set_stroke(AM,1.4,opacity=.18));self.play(Create(glow_path(pp[1],MI)),run_time=.40)
  d=glow_dot(right,MI,.14);self.add(d);self.fixed(text('Ejemplo: se eligió «no»',27,MI,True,y=-1.88));self.move_camera(phi=20*DEGREES,theta=-89*DEGREES,added_anims=[MoveAlongPath(d,pp[1],rate_func=linear),Rotate(rings,.78,axis=UP,about_point=c)],run_time=.68);self.remove(d)
  self.fixed(text('NUEVA DISTRIBUCIÓN',29,CY,True,y=-4.67));self.footer('Un token a la vez','No se predice una frase de golpe. Se repite el proceso.')
  loop=CubicBezier(nxt,p(3.55,-3.3,1),p(3.85,2.5,.6),c).set_stroke(MI,3);trail=glow_path(loop,MI);self.play(Create(trail),run_time=.50)
  self.pulse(loop,MI,t=.85,r=.10)
  self.play(Indicate(core[0],color=CY,scale_factor=1.05),run_time=.30)
  self.wait(1.85)
