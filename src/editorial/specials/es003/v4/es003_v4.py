"""Intellecta ES003 v4: dynamic, causal, exact single-head post-norm toy. Silent."""
from manim import *
import numpy as np
from toy_llm_v4 import *
config.frame_width=9;config.frame_height=16;config.pixel_width=540;config.pixel_height=960;config.frame_rate=24
BG='#071A28'; CY='#35E4DE'; AM='#FFC66D'; WH='#F5F8FA'; SO='#A4BDC8'; GR='#355567'; PK='#FF82B3'; DARK='#0C2A38'; TEAL='#167C81'; GLOW='#115B68'; BLUE='#7EB7FF'
config.background_color=BG
p=lambda x,y:np.array([x,y,0.])
COL=[BLUE,PK,CY,SO,AM,'#7EECAD']
LAB=['¿','Es','[esp]digital','?','sí','no']

def T(s,y=0,size=36,c=WH,bold=False,x=0,width=8.1):
 a=Text(s,font='DejaVu Sans',font_size=size,color=c,weight='BOLD' if bold else 'NORMAL',line_spacing=.9)
 if a.width>width:a.scale_to_fit_width(width)
 return a.move_to(p(x,y))
def R(x,y,w,h,c=CY,fill=DARK,r=.15,sw=2):
 return RoundedRectangle(width=w,height=h,corner_radius=r,stroke_color=c,stroke_width=sw,fill_color=fill,fill_opacity=1).move_to(p(x,y))
def box(s,x,y,w,h,c=CY,size=30,fill=DARK):
 return VGroup(R(x,y,w,h,c,fill),T(s,y,size,c,True,x,w-.18))
def fmt(x,nd=3):
 if abs(x)<.5*10**(-nd):x=0
 return f'{x:.{nd}f}'.replace('-', '−').replace('.',',')
def vec(x,nd=3):return '['+'; '.join(fmt(v,nd) for v in x)+']'
def ar(a,b,c=CY,w=4):
 return Arrow(a,b,buff=0,color=c,stroke_width=w,max_tip_length_to_length_ratio=.19)
def pulse_path(points,col=AM,r=.12):return VMobject().set_points_as_corners(points),Dot(points[0],radius=r,color=col)
class ES003v4(Scene):
 def brand(self):
  self.b=VGroup(T('INTELLECTA  /  ES003',7.36,22,CY,True,-2.22),T('MODELO DIDÁCTICO',7.36,21,SO,True,2.38),Line(p(-3.9,6.99),p(3.9,6.99),stroke_color=GR,stroke_width=1.4));self.add(self.b)
 def h(self,title,sub='',y=6.05):
  self.add(T(title,y,46,WH,True));
  if sub:self.add(T(sub,y-1.02,28,SO,False))
 def foot(self,title,sub='',y=-5.55):
  a=T(title,y,35,AM,True);self.add(a)
  if sub:self.add(T(sub,y-.68,26,SO,False))
  return a
 def clear(self):
  old=[m for m in self.mobjects if m is not self.b]
  self.play(FadeOut(Group(*old),shift=DOWN*.15),run_time=.23)
 def stream(self,points,col=AM,r=.13,rt=.5):
  path,dot=pulse_path(points,col,r);self.add(dot);self.play(MoveAlongPath(dot,path,rate_func=linear),run_time=rt);self.remove(dot)
 def chips(self,y=2.5,w=1.86):
  return VGroup(*[box(LAB[i],(i-1.5)*w,y,w-.08,.76,COL[i],29) for i in range(4)])
 def construct(self):
  self.brand();self.hook();self.clear();self.tokenize();self.clear();self.attention();self.clear();self.mask();self.clear();self.sum_values();self.clear();self.block();self.clear();self.logits();self.clear();self.choose();self.clear();self.repeat()
 def hook(self):
  # First frame shows two active terminals, common prefix + rule only.
  self.h('¿Mismo texto, dos respuestas?','Misma red · mismos pesos · mismo texto')
  terminals=[];answers=[];dots=[]
  for y,label,col in [(2.60,'REGLA 1',AM),(-.62,'REGLA 2','#7EECAD')]:
   pane=R(0,y,7.9,2.75,col,DARK,.23,2.8);self.add(pane,T(label,y+1,25,col,True,-2.74),T('¿Es digital?',y+.31,36,WH,True),Line(p(-3.40,y-.22),p(3.40,y-.22),stroke_color=GR,stroke_width=2))
   dots.append(Dot(p(-3.23,y-.78),radius=.12,color=col));answers.append(T('sí' if y>0 else 'no',y-.77,66,col,True));terminals.append(pane)
  self.add(*dots)
  paths=[Line(p(-3.23,1.82),p(-.65,1.82)),Line(p(-3.23,-1.40),p(-.65,-1.40))]
  self.play(*[MoveAlongPath(d,q,rate_func=linear) for d,q in zip(dots,paths)],run_time=.65)
  self.play(*[GrowFromCenter(q) for q in answers],*[FadeOut(d) for d in dots],run_time=.42)
  self.play(Flash(answers[0],color=AM,flash_radius=.47),Flash(answers[1],color='#7EECAD',flash_radius=.47),run_time=.43)
  # Rule labels become meaningful early. Same exact model distribution.
  l1=T('máximo',3.60,24,AM,True,2.80);l2=T('muestreo',.38,24,'#7EECAD',True,2.80);self.play(FadeIn(l1),FadeIn(l2),run_time=.35)
  # One common probability distribution; reveal why result is surprising.
  pr=D['probs'];parts=[(float(pr[:4].sum()),SO),(float(pr[4]),AM),(float(pr[5]),'#7EECAD')];left=-3.78;span=7.56;yy=-2.82;cum=0.;bars=[]
  for q,col in parts:
   bars.append(Rectangle(width=span*q,height=.66,fill_color=col,fill_opacity=1,stroke_width=0).move_to(p(left+span*(cum+q/2),yy)));cum+=q
  self.add(T('MISMA DISTRIBUCIÓN DE PROBABILIDADES',-2.28,24,SO,True))
  self.play(LaggedStart(*[GrowFromEdge(b,LEFT) for b in bars],lag_ratio=.11),run_time=.57)
  self.add(T('otros 14%',-3.45,23,SO,True,-3.04,width=2.17),T('sí 62,9%',-3.45,32,AM,True,-.33),T('no 23,1%',-3.45,30,'#7EECAD',True,2.88))
  self.add(T('¿Cómo salió «no» si «sí» ganaba?',-4.53,43,WH,True),T('Veamos qué calcula antes del próximo token.',-5.35,29,AM,True))
  self.add(T('Toy: pesos fijos a mano, no un chatbot real.',-6.22,25,SO));self.play(Indicate(answers[0],scale_factor=1.04,color=AM),Indicate(answers[1],scale_factor=1.04,color='#7EECAD'),run_time=.8);self.wait(1.15)
 def tokenize(self):
  self.h('Abramos la caja negra','El texto entra por piezas, no por letras solamente.')
  main=T('¿Es digital?',3.62,51,WH,True);self.add(main)
  chips=self.chips(2.47)
  self.play(LaggedStart(*[GrowFromCenter(c) for c in chips],lag_ratio=.13),main.animate.set_opacity(.35),run_time=.90)
  ids=VGroup(*[T(str(i),1.68,30,COL[i],True,(i-1.5)*1.86) for i in range(4)]);self.play(FadeIn(ids,shift=DOWN*.12),run_time=.36)
  self.add(T('IDs ficticios · [esp] = espacio',4.28,25,SO))
  # Semantic flow: token chips link to vector cards, then vector arrows draw.
  for i in range(4):
   x=(i-1.5)*1.86;arr=ar(p(x,1.37),p(x,.51),COL[i],3);self.add(arr)
  cards=VGroup(*[box(vec(D['X'][i],0),(i-1.5)*1.86,-.12,1.72,.86,COL[i],26) for i in range(4)])
  self.play(LaggedStart(*[FadeIn(c,shift=DOWN*.26) for c in cards],lag_ratio=.12),run_time=.64)
  origin=p(0,-2.88);axis=VGroup(ar(p(-1.85,-2.88),p(1.9,-2.88),GR,2.4),ar(p(0,-4.35),p(0,-1.32),GR,2.4));self.add(axis)
  scl=1.22;vs=VGroup(*[ar(origin,origin+p(*D['X'][i])*scl,COL[i],3.5) for i in range(3)])
  self.play(LaggedStart(*[GrowArrow(v) for v in vs],lag_ratio=.1),run_time=.7)
  self.add(T('X₁ = X₄',-4.38,26,SO,True));self.foot('Xᵢ = E[tᵢ,:] + Pᵢ','Vector de token + posición · dimensión 2 (ejemplo)')
  self.wait(1.2)
 def attention(self):
  self.h('¿A qué parte presta atención?','El último token consulta todo su prefijo.')
  chips=self.chips(3.55);self.add(chips)
  xx=[(i-1.5)*1.86 for i in range(4)]
  # Query is last position; all 4 keys are visible and different strength.
  query=box('Q₄ = [1; 0]',0,-.02,5.1,.93,AM,34);self.add(query)
  self.play(Indicate(chips[3],color=AM,scale_factor=1.08),run_time=.48)
  keys=VGroup(*[box(vec(D['K'][i],0),xx[i],2.18,1.61,.75,COL[i],25) for i in range(4)])
  self.play(LaggedStart(*[FadeIn(c,shift=DOWN*.18) for c in keys],lag_ratio=.08),run_time=.55)
  self.add(T('K = XW_K',2.88,26,SO,True))
  # Colored query pulses hit keys, scores appear as a real computation.
  lines=VGroup(*[Line(p(0,.51),p(xx[i],1.77),stroke_width=2+float(D['S'][3,i])*3,color=COL[i]) for i in range(4)])
  self.play(Create(lines),run_time=.62)
  dots=[Dot(p(0,.50),radius=.10,color=COL[i]) for i in range(4)];self.add(*dots)
  self.play(*[MoveAlongPath(d,Line(p(0,.50),p(xx[i],1.75)),rate_func=linear) for i,d in enumerate(dots)],run_time=.54);self.remove(*dots)
  # Scores in separated row below the query.
  scores=VGroup(*[box(fmt(float(s)),xx[i],-1.65,1.70,.76,COL[i],29) for i,s in enumerate(D['S'][3])]);self.play(LaggedStart(*[GrowFromCenter(c) for c in scores],lag_ratio=.08),run_time=.65)
  self.add(T('S₄ = q₄ Kᵀ / √2',-2.52,37,AM,True),T('Pero atención: ¿puede consultar el futuro?',-3.45,32,WH,True))
  self.foot('Q=XW_Q  ·  K=XW_K  ·  V=XW_V','Q consulta, K clave, V valor. Aquí W_Q=W_K=I.');self.wait(1.3)
 def mask(self):
  self.h('El futuro está bloqueado','La consulta avanza; solo ve su prefijo.')
  xs=[-2.75,-.92,.92,2.75];chips=self.chips(3.42,1.83);self.add(chips)
  self.add(T('POSICIONES / CLAVES',2.55,23,SO,True))
  # Query travels from position 1 to 4; red gates and real softmax weights update.
  gate_y=1.55;wx=.75
  gates=VGroup(*[R(x,gate_y,1.53,.65,CY if j==0 else PK,GLOW if j==0 else '#473345',.1,2) for j,x in enumerate(xs)]);self.add(gates)
  gate_labels=VGroup(*[T('0' if j==0 else '−∞',gate_y,29,CY if j==0 else PK,True,x) for j,x in enumerate(xs)]);self.add(gate_labels)
  qdot=Dot(p(xs[0],.02),radius=.23,color=AM);self.add(qdot);label=T('consulta 1',-.52,29,AM,True,x=xs[0],width=1.75);self.add(label)
  bars_bg=VGroup(*[Rectangle(width=1.22,height=2.35,fill_opacity=1,fill_color=DARK,stroke_color=GR,stroke_width=1.2).move_to(p(x,-2.20)) for x in xs]);self.add(bars_bg)
  prevbars=[];prevvals=[];prevlinks=[]
  for i in range(4):
   links=[Line(p(xs[i],.27),p(xs[j],1.20),color=COL[j],stroke_width=2+6*D['A'][i,j]) for j in range(i+1)]
   newbars=[Rectangle(width=1.18,height=max(.008,2.30*D['A'][i,j]),fill_color=COL[j],fill_opacity=1,stroke_width=0).move_to(p(xs[j],-3.35+1.15*D['A'][i,j])) for j in range(4)]
   newvals=[T(fmt(float(D['A'][i,j]),3),-3.77,27,COL[j] if j<=i else SO,True,xs[j],width=1.62) for j in range(4)]
   if i==0:self.play(*[GrowFromEdge(b,DOWN) for b in newbars],*[Create(l) for l in links],*[FadeIn(v) for v in newvals],run_time=.55)
   else:
    newlabels=VGroup(*[T('0' if j<=i else '−∞',gate_y,29,CY if j<=i else PK,True,xs[j]) for j in range(4)])
    # Switch every dependent exact value as one state; transitional movement with the values hidden.
    self.play(*[FadeOut(a) for a in prevvals],*[FadeOut(l) for l in prevlinks],FadeOut(gate_labels),FadeOut(label),run_time=.15)
    self.play(qdot.animate.move_to(p(xs[i],.02)),*[gates[j].animate.set_stroke(CY).set_fill(GLOW) if j<=i else gates[j].animate.set_stroke(PK).set_fill('#473345') for j in range(4)],*[ReplacementTransform(a,b) for a,b in zip(prevbars,newbars)],run_time=.46)
    gate_labels=newlabels;label=T(f'consulta {i+1}',-.52,29,AM,True,x=xs[i],width=1.75)
    self.play(FadeIn(label),FadeIn(gate_labels),*[FadeIn(v) for v in newvals],*[Create(l) for l in links],run_time=.40)
   self.wait(.27)
   prevbars=newbars;prevvals=newvals;prevlinks=links
  self.add(T('Mᵢⱼ=0 si j≤i; −∞ si j>i',-4.60,29,WH,True))
  self.foot('A = softmax por fila(S + M)','Cada fila suma 1 antes de redondear. Futuro → peso 0.');self.wait(1.2)
 def sum_values(self):
  self.h('¿Qué se lleva cada consulta?','El peso decide cuánto aporta cada V, no K.')
  xx=[(i-1.5)*1.86 for i in range(4)]
  bars=VGroup(*[box(fmt(float(D['A'][3,i]),3),xx[i],3.68,1.74,.71,COL[i],28) for i in range(4)]);self.add(bars)
  vals=VGroup(*[box(vec(D['V'][i],0),xx[i],2.49,1.74,.83,COL[i],26) for i in range(4)])
  self.play(LaggedStart(*[FadeIn(v,shift=DOWN*.2) for v in vals],lag_ratio=.09),run_time=.65)
  for i in range(4): self.add(T('×',3.09,25,AM,True,xx[i]))
  # True geometric sum of four weighted value vectors, same scale and origin.
  origin=p(-2.75,-3.70);s=2.62
  a1=ar(origin,p(3.12,-3.70),SO,2.6);a2=ar(origin,p(-2.75,1.17),SO,2.6); self.add(a1,a2,T('v₁',-4.08,23,SO,x=3.0),T('v₂',.86,23,SO,x=-3.32))
  for k in [1,2]:self.add(Line(origin+p(k*s,0),origin+p(k*s,4.8),color=GR,stroke_width=1),T(str(k),-4.05,23,SO,x=origin[0]+k*s))
  self.add(Line(origin+p(0,s),origin+p(5.75,s),color=GR,stroke_width=1),T('1',origin[1]+s,23,SO,x=-3.10))
  pos=origin.copy()
  segs=[]
  for i in range(4):
   end=pos+p(*(D['A'][3,i]*D['V'][i]))*s
   arrow=ar(pos,end,COL[i],6);self.play(GrowArrow(arrow),Indicate(vals[i],color=COL[i],scale_factor=1.08),run_time=.58)
   self.add(Dot(end,radius=.06,color=COL[i]));segs.append(arrow);pos=end
  resultant=ar(origin,pos,AM,7);self.play(GrowArrow(resultant),run_time=.65)
  self.add(T('O₄ ≈ '+vec(D['O'][3]),-4.56,35,AM,True))
  self.foot('O = A V W_O  ·  W_O=I','V=XW_V, W_V=diag(2,4). Cuatro contribuciones.');self.wait(1.4)
 def block(self):
  self.h('Dentro del bloque','Hay más que atención. Mirá las rutas de los vectores.')
  # Distinct residual bypasses with moving signal, then nonlinear transform.
  x=box('X₄ = [1; 0]',0,3.43,4.7,.76,CY,31);o=box('O₄ ≈ '+vec(D['O'][3]),0,2.10,6.6,.78,AM,31)
  self.add(x);self.play(FadeIn(o,shift=DOWN*.2),run_time=.42)
  s1=box('X₄+O₄ ≈ '+vec(D['R1'][3]),0,.72,6.75,.78,CY,28);h1=box('LN ≈ '+vec(D['H1'][3]),0,-.65,5.45,.80,CY,30)
  bypass=[p(-2.35,3.43),p(-3.72,3.43),p(-3.72,.72),p(-3.38,.72)];path=VMobject().set_points_as_corners(bypass).set_stroke(CY,3);self.play(Create(path),run_time=.44);self.stream(bypass,CY,.12,.64)
  self.play(GrowArrow(ar(p(0,1.68),p(0,1.14),AM)),FadeIn(s1,shift=DOWN*.15),run_time=.43)
  self.play(GrowArrow(ar(p(0,.30),p(0,-.20),CY)),FadeIn(h1,shift=DOWN*.15),run_time=.43)
  mlp=box('MLP ≈ '+vec(D['F'][3]),0,-1.99,6.0,.78,PK,30);h2=box('h₄ ≈ '+vec(D['H2'][3]),0,-3.67,6.5,.83,AM,32)
  self.play(GrowArrow(ar(p(0,-1.08),p(0,-1.56),PK)),FadeIn(mlp,shift=DOWN*.14),run_time=.47)
  by2=[p(2.72,-.65),p(3.73,-.65),p(3.73,-3.67),p(3.25,-3.67)];path2=VMobject().set_points_as_corners(by2).set_stroke(CY,3);self.play(Create(path2),run_time=.40);self.stream(by2,CY,.12,.62)
  self.play(GrowArrow(ar(p(0,-2.41),p(0,-3.19),PK)),FadeIn(h2,shift=DOWN*.15),run_time=.48)
  self.add(T('H₁=LN(X+O)   ·   H₂=LN(H₁+MLP(H₁))',-4.57,28,WH,True))
  self.add(T('LN(v) = (v−μ) / √(σ²+ε)',-5.28,30,AM,True),T('MLP = ReLU(H₁W₁)W₂',-5.94,30,PK,True),T('ε=10⁻⁵ · W₁=I, W₂=0,5I · un bloque post-norm',-6.57,24,SO));self.wait(2.2)
 def logits(self):
  self.h('Ahora compiten todos los tokens','El último vector se proyecta al vocabulario.')
  self.add(box('h₄ ≈ '+vec(D['H2'][3]),0,3.75,5.7,.79,CY,32))
  z=D['Z'][-1];pr=D['probs'];ys=[2.20-i*.83 for i in range(6)];x0=.17;sc=1.10
  for i,y in enumerate(ys):
   self.add(T(LAB[i],y,27,COL[i],True,x=-3.10,width=1.54))
  loglabel=T('logits',2.98,25,SO,True);axisline=Line(p(x0,-2.45),p(x0,2.52),color=SO,stroke_width=2);self.add(loglabel,axisline)
  bs=[];vs=[]
  for i,y in enumerate(ys):
   v=float(z[i]);w=max(.02,abs(v)*sc);b=Rectangle(width=w,height=.48,color=COL[i],fill_color=COL[i],fill_opacity=1,stroke_width=0).move_to(p(x0+v*sc/2,y));bs.append(b);vs.append(T(fmt(v,2),y,26,COL[i],True,x=3.09,width=1.42))
  self.play(LaggedStart(*[GrowFromEdge(b,RIGHT if v<0 else LEFT) for b,v in zip(bs,z)],lag_ratio=.12),*[FadeIn(v) for v in vs],run_time=1.15)
  zform=T('z = h W_salida + b',-3.03,35,AM,True);self.add(zform)
  self.wait(.43)
  # One purposeful transform: probability bars have common baseline, actual softmax.
  nbs=[];nvs=[];baseline=-1.65;span=4.0
  rule=T('SOFTMAX → PROBABILIDADES',-3.03,32,AM,True);self.play(FadeOut(zform),FadeOut(loglabel),*[FadeOut(v) for v in vs],run_time=.14);self.play(FadeIn(rule),FadeIn(T('p',2.98,25,SO,True)),axisline.animate.shift(LEFT*(x0-baseline)),run_time=.27)
  for i,y in enumerate(ys):
   q=float(pr[i]);nb=Rectangle(width=max(.015,span*q),height=.48,color=COL[i],fill_color=COL[i],fill_opacity=1,stroke_width=0).move_to(p(baseline+span*q/2,y));nbs.append(nb);nvs.append(T(fmt(q*100,1)+'%',y,27,COL[i],True,x=3.09,width=1.66))
  self.play(*[ReplacementTransform(a,b) for a,b in zip(bs,nbs)],run_time=.89);self.play(*[FadeIn(v) for v in nvs],run_time=.21)
  ring=SurroundingRectangle(VGroup(nbs[4],nvs[4]),buff=.14,color=AM,stroke_width=3.5);self.play(Create(ring),run_time=.40)
  self.foot('pⱼ = exp(zⱼ) / Σ exp(zₖ)','Temperatura 1 · Suma = 1 antes de redondear.');self.wait(1.5)
 def choose(self):
  self.h('La misma distribución','Pero la decisión no tiene por qué ser la misma.')
  pr=D['probs'];start=-3.72;span=7.44;y=2.80;cum=np.r_[0.,np.cumsum(pr)]
  seg=VGroup(*[Rectangle(width=span*q,height=.79,fill_color=COL[i],fill_opacity=1,stroke_width=0).move_to(p(start+span*(cum[i]+q/2),y)) for i,q in enumerate(pr)]);self.play(LaggedStart(*[GrowFromEdge(s,LEFT) for s in seg],lag_ratio=.05),run_time=.72)
  self.add(T('0',y-.69,25,SO,True,start),T('1',y-.69,25,SO,True,-start),T('sí',y,40,BG,True,start+span*(cum[4]+pr[4]/2)),T('no',y,34,BG,True,start+span*(cum[5]+pr[5]/2)))
  # Greedy highlights the largest segment, sampling arrow at u=0.85.
  rect=SurroundingRectangle(seg[4],color=AM,stroke_width=4,buff=.08);self.play(Create(rect),run_time=.42)
  g=box('GREEDY → sí',0,.55,6.7,.94,AM,40);self.play(FadeIn(g,shift=DOWN*.15),run_time=.45)
  tr=ValueTracker(0.);pointer=always_redraw(lambda:ar(p(start+span*tr.get_value(),1.22),p(start+span*tr.get_value(),2.28),WH,5));self.add(pointer)
  self.play(tr.animate.set_value(.85),run_time=1.25,rate_func=linear)
  self.add(T('u = 0,85',1.64,26,WH,True,x=2.48));self.play(Flash(pointer,color='#7EECAD',flash_radius=.40),run_time=.35)
  s=box('MUESTREO → no',0,-.82,7.2,.97,'#7EECAD',38);self.play(FadeIn(s,shift=DOWN*.2),run_time=.45)
  self.add(T('Acumulada hasta «sí»: 0,769',-1.91,29,SO,True),T('0,769 ≤ 0,85 < 1 → «no»',-2.75,35,'#7EECAD',True))
  self.foot('Solo cambió la regla de selección','Para ilustrar muestreo se fijó u=0,85; normalmente u es aleatorio.');self.wait(1.4)
 def repeat(self):
  self.h('Cada token vuelve a empezar','La salida se anexa al prefijo. Y vuelve a calcularse.')
  inp=box('¿Es digital?',0,3.75,7.55,.96,WH,41);self.add(inp)
  both=[box('sí',-2.1,1.89,2.5,.9,AM,49),box('no',2.1,1.89,2.5,.9,'#7EECAD',49)]
  for q,c in zip(both,[AM,'#7EECAD']):self.add(ar(p(0,3.24),q[0].get_top(),c,4))
  self.play(*[GrowFromCenter(q) for q in both],run_time=.60)
  self.add(T('Dos nuevos prefijos posibles',.96,29,SO,True))
  r1=box('¿Es digital? sí',0,.04,7.66,.92,AM,31);r2=box('¿Es digital? no',0,-1.19,7.66,.92,'#7EECAD',31)
  self.play(Indicate(both[0],color=AM,scale_factor=1.04),FadeIn(r1,shift=DOWN*.18),run_time=.4);self.play(Indicate(both[1],color='#7EECAD',scale_factor=1.04),FadeIn(r2,shift=DOWN*.18),run_time=.4)
  # Both possible *new* inputs go back into the model. No arrow returning to stale prefix.
  model=box('MODELO: próxima distribución',0,-3.42,7.08,.9,CY,32)
  paths=[[p(-3.83,.04),p(-4.12,.04),p(-4.12,-3.42),p(-3.55,-3.42)],[p(3.83,-1.19),p(4.12,-1.19),p(4.12,-3.42),p(3.55,-3.42)]]
  wires=[VMobject().set_points_as_corners(path).set_stroke(c,3) for path,c in zip(paths,[AM,'#7EECAD'])];self.play(*[Create(w) for w in wires],FadeIn(model),run_time=.55)
  pulses=[pulse_path(path,c,.12) for path,c in zip(paths,[AM,'#7EECAD'])];self.add(*[q[1] for q in pulses]);self.play(*[MoveAlongPath(q[1],q[0],rate_func=linear) for q in pulses],run_time=.75);self.remove(*[q[1] for q in pulses])
  self.add(T('El próximo cálculo usa el prefijo elegido.',-4.37,29,SO))
  self.foot('Un token a la vez','Texto → vectores → atención → logits → elección. Repetir.');self.wait(1.75)
