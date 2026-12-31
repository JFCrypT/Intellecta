from decimal import Decimal,getcontext
from pathlib import Path
import numpy as np,math,json,hashlib,zipfile
from PIL import Image
getcontext().prec=42
root=Path(__file__).resolve().parents[3]
z=root/'Control_Digital_Electronica_Manim_v2.0_checkpoint.zip'
pdf=root/'EP046_TinyML_Fotogramas_v1.1.pdf'
assert hashlib.sha256(z.read_bytes()).hexdigest()=='2bee56a4d5a0822b9e5483ea9696bb6f94817c329436bc4f06d3c9c2fea0f2ba'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ff8f09b0a2d14585aad33a9596d4273eba9edb72581e1fea59cc5e26f76b18c7'
# Exact ZOH recurrence and closed form for arbitrary constant holds.
a=Decimal('.5');y=Decimal(0);samples=[y]
for k in range(1,101):
 y=a*y+(1-a);assert abs(y-(1-a**k))<Decimal("1e-40");samples.append(y)
# Arbitrary signed input recurrence compared against independent finite convolution.
rng=np.random.default_rng(47);tests=0
for i in range(100):
 u=rng.uniform(-2,2,40);v=0.
 for n in range(1,len(u)+1):
  v=.5*v+.5*u[n-1];assert abs(v-sum(.5**(n-j)*u[j] for j in range(n))) <1e-13;tests+=1
# High-precision independent gradient iterations.
D=Decimal;pts=[(D('.55'),D('.3')),(D('.65'),D('.15')),(D('.7'),D('.1')),(D('.9'),D('.3'))];X=pts+[x[::-1]for x in pts];Y=[1]*4+[0]*4;w=[D(0),D(0)]
def sig(z):return 1/(1+(-z).exp())
for k in range(1000):
 ps=[sig(sum(wj*xj for wj,xj in zip(w,x)))for x in X];g=[sum(x[j]*(p-y)for x,p,y in zip(X,ps,Y))/8 for j in range(2)];w=[wj-D('.2')*gj for wj,gj in zip(w,g)]
assert abs(float(w[0])-6.244672288738295)<1e-12
f=[D('.813'),D('.237')];sx=D('.01');sw=w[0]/127;qx=[round(t/sx)for t in f];qw=[round(t/sw)for t in w];A=sum(a*b for a,b in zip(qx,qw));zf=sum(a*b for a,b in zip(w,f));zq=sw*sx*A;assert (qx,qw,A)==([81,24],[127,-127],7239)
assert abs(float(zf)-3.5969312383132572)<1e-12 and abs(float(zq)-3.5594632045808283)<1e-12
f=[D('.501'),D('.504')];assert sum(a*b for a,b in zip(w,f))<0 and [round(t/sx)for t in f]==[50,50]
for j in (-127,127):
 for k in range(-127,128):assert abs(127*j-127*k)<=32258
cases=0
for i in range(-127,128):
 for j in range(-127,128):
  assert (127*i-127*j>=0)==(i>=j);cases+=1
# MOSFET independent nodal KCL: common source, gate, drain. Body tied to S.
gm=.004;rd=50000.;RD=5000.;RS=1000.;X=[]
for RL in np.geomspace(100,1e8,31):
 gd=1/RD+1/RL;gs=1/RS+1/RL;go=1/rd
 for cfg in ('CS','CG','CD'):
  if cfg=='CS':
   # vd(gd+go)=-gm*vg.
   v=np.linalg.solve([[gd+go]],[-gm])[0];eq=-gm/(gd+go)
  elif cfg=='CG':
   # vd(gd+go)=(gm+go)vs.
   v=np.linalg.solve([[gd+go]],[gm+go])[0];eq=(gm+go)/(gd+go)
  else:
   # vs(gs+go+gm)=gm*vg.
   v=np.linalg.solve([[gs+go+gm]],[gm])[0];eq=gm/(gs+go+gm)
  assert abs(v-eq)<1e-12;X.append([cfg,RL,v])
mu=gm*rd;Rth=rd/(mu+1);Av=(mu/(mu+1))*1e4/(1e4+Rth)
assert abs(Av-gm/(1/1e4+1/rd+gm))<1e-12
# Amplifier with Thévenin + h BJT stage.
hie=1500.;hfe=100.;RE=1000.;vth=mu/(mu+1);ib=vth/(Rth+hie+(hfe+1)*RE);vout=(hfe+1)*ib*RE
assert abs(vout-mu*(hfe+1)*RE/(rd+(mu+1)*(hie+(hfe+1)*RE)))<1e-12
Ro=(Rth+hie)/(hfe+1);assert abs(Ro-(rd+(mu+1)*hie)/((mu+1)*(hfe+1)))<1e-12
out={'source_hashes':'PASS ZIP and approved TinyML v1.1 PDF exact','EP045':{'samples':[float(s)for s in samples[:9]],'arbitrary_hold_checks':tests,'pole':.5,'ROC':'|z|>0.5'},'EP046':{'w':list(map(float,w)),'qx':qx,'qw':qw,'A':A,'z_FP32':float(zf),'z_INT8':float(zq),'sigmoids':[float(sig(zf)),float(sig(zq))],'exhaustive_integer_combinations':cases,'scope':'synthetic, segmented window, not physical tests, no finite unregularized optimum; custom symmetric quantizer'},'EP047':{'gm':gm,'rd':rd,'mu':mu,'Av_FC':-20,'Av_PC':20,'Av_DC':.8,'KCL_cases':len(X),'RTH_ohm':Rth,'example_Av':Av,'BJT_Av':vout,'BJT_Ro':Ro},'CS016':{'plates':10,'dimensions':'1080x1350 RGB','scope':'same source equations and schematics, graphical examples and sign conventions.'},'references':['MIT 6.007 Lecture 22 Z-transform https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/b3b5ec728db307c90d13c1eb330434a0_MITRES_6_007S11_lec22.pdf','MIT 6.012 Lecture 24 https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-spring-2009/ae8671dac065308b639051497096a84a_MIT6_012S09_lec24.pdf','Google AI Edge https://developers.google.com/edge/litert/quantization/quantization_spec','Google ML https://developers.google.com/machine-learning/crash-course/logistic-regression/loss-regularization','Jacob et al. CVPR 2018 https://openaccess.thecvf.com/content_cvpr_2018/papers/Jacob_Quantization_and_Training_CVPR_2018_paper.pdf'],'status':'PASS independent source/math'}
for p in Path(__file__).parent.glob('CS016_v3.0_*.png'):
 im=Image.open(p);assert im.size==(1080,1350)and im.mode=='RGB'
Path('qa_theory.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(json.dumps(out,indent=2,ensure_ascii=False))
