"""Audit actual mathematical functions and exact displayed Python examples in revised cycle."""
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
import ast,json,hashlib,math,contextlib,io
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
r=Path(__file__).resolve().parent; s=r/'Senales_v3.py'; tree=ast.parse(s.read_text()); ns={'np':np}
names=['lissajous','phasor','beat_signal','beat_product','sensor_values']
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(s),'exec'),ns)
liss,ph,beat,prod,sensor=[ns[n] for n in names]
# EP091: analytic rectangular, polar, Euler, periodic and common-frequency addition.
z=3+4j; phase=math.degrees(math.atan2(z.imag,z.real)); assert abs(z)==5 and abs(phase-53.13010235415598)<1e-12
t=np.linspace(0,.04,4001); q=ph(t)
err_s=float(np.max(abs(q.real-np.cos(100*np.pi*t))));assert err_s<1e-12
assert abs(ph(1/(50*4))-1j)<1e-12
assert np.max(abs(ph(t+.02)-ph(t)))<1e-12
a=ph(t,50,3,0)+ph(t,50,4,np.pi/2); ref=ph(t,50,5,np.angle(z)); e_ph=float(np.max(abs(a-ref)));assert e_ph<1e-12
# EP092: exact phase geometries, ellipse intercept and possible principal inverse candidates.
tt=np.linspace(0,1,3001)
x,y=liss(tt,1,1,1,1,0);assert np.allclose(x,y)
x,y=liss(tt,1,1,1,1,np.pi); assert np.allclose(x,-y)
x,y=liss(tt,1,1,1,1,np.pi/2); e_circle=float(np.max(abs(x*x+y*y-1)));assert e_circle<1e-12
x0,y0=liss(np.array([.25,.75]),1,1,2,2,np.pi/6);assert np.allclose(x0,0,atol=1e-12) and np.allclose(abs(y0),1)
principal=math.degrees(math.asin(abs(y0[0])/2));assert abs(principal-30)<1e-10
candidates=[30,150,210,330];assert all(abs(abs(math.sin(math.radians(v)))-.5)<1e-12 for v in candidates)
periods={}
for a,b in [(1,2),(2,3),(3,4),(100,150)]:
 P=1/math.gcd(a,b);p,q=liss(np.linspace(0,P,1001),a,b);u,v=liss(np.linspace(P,2*P,1001),a,b)
 assert np.max(abs(p-u))<1e-12 and np.max(abs(q-v))<1e-12;periods[f'{a}:{b}']=P
assert abs(periods['100:150']-.02)<1e-12
def get_lines(cls,n):
 node=next(a for a in tree.body if isinstance(a,ast.ClassDef) and a.name==cls)
 return ast.literal_eval(next(x.value for x in ast.walk(node) if isinstance(x,ast.Assign) and any(isinstance(k,ast.Name) and k.id=='lines' for k in x.targets) and isinstance(x.value,ast.List) and len(x.value.elts)==n))
code92='\n'.join(get_lines('EP092V3',8))
ctx={};exec(compile(code92,'example_EP092','exec'),ctx)
xc,yc=liss(ctx['t'],100,150);assert np.allclose(ctx['x'],xc) and np.allclose(ctx['y'],yc) and plt.gca().get_aspect()==1.0;n92=len(ctx['t']);plt.close('all')
# EP093: actual traced sum; independent product identity; envelope peak and nodes.
t=np.linspace(0,1,8001); e_beat=float(np.max(abs(beat(t)-prod(t))));assert e_beat<1e-11
assert 444-440==4 and (444+440)/2==442
peaks=np.arange(5)/4;zeros=(np.arange(4)+.5)/4
assert np.allclose(2*abs(np.cos(np.pi*4*peaks)),2) and np.allclose(2*abs(np.cos(np.pi*4*zeros)),0,atol=1e-12)
fs,t,T,f,theta,y=sensor();assert fs==8000 and len(t)==8000 and t[0]==0 and np.isclose(t[-1],7999/8000)
assert abs(f[-1]-599.975)<1e-10 and abs(f[0]-400)<1e-12
step=2*np.pi*f/fs;delta=np.diff(np.r_[0,theta]);e_phase=float(np.max(abs(step-delta)));assert e_phase<1e-11
# Independent arithmetic sum of frequency ramp and resulting phase.
n=np.arange(8000); theta_ref=(2*np.pi/fs)*(400*(n+1)+(200/fs)*n*(n+1)/2)
e_theta=float(np.max(abs(theta-theta_ref)));assert e_theta<1e-10
assert np.allclose(y,.2*np.sin(theta_ref),atol=1e-10)
code93='\n'.join(get_lines('EP093V3',7));ctx={};exec(compile(code93,'example_EP093','exec'),ctx);assert np.allclose(ctx['y'],y) and np.allclose(ctx['f'],f)
# Source hashes, CS dimensions, font coverage.
csdir=r/'CS034';cs=[]
for p in sorted(csdir.glob('CS034_v3_*.png')):
 im=Image.open(p);assert im.size==(1080,1350);cs.append({'file':p.name,'size':list(im.size),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
assert len(cs)==4
astr=ast.parse((csdir/'generate_CS034.py').read_text())
chars={c for tree2 in (tree,astr) for nd in ast.walk(tree2) if isinstance(nd,ast.Constant) and isinstance(nd.value,str) for c in nd.value if ord(c)>=128}
fname='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';cmap=TTFont(fname).getBestCmap()
missing=sorted(c for c in chars if ord(c) not in cmap)
assert not missing,missing
out={"status":"PASS numerical; preliminary silent; physical-data sonification NOT asserted","source_sha256":hashlib.sha256(s.read_bytes()).hexdigest(),
"refs":[{"source":"MIT OCW Signals and Systems (Oppenheim), lecture 2: continuous-time sinusoids, complex exponentials and Euler","url":"https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/defeabeacb2b0ffecfbda27d7cc0b1dd_MITRES_6_007S11_lec02.pdf"},
{"source":"Tektronix TBS2000B manual: XY amplitude CH1 horizontal, CH2 vertical, relationships between phases and frequencies","url":"https://download.tek.com/manual/TBS2000BSeriesUserManual%3D1%3DTraditional_US_Letter_PDF%3DEN-US%5B1%5D_077152500.pdf#page=106"},
{"source":"University of Maryland physics: Lissajous frequency ratios, phase geometry","url":"https://www.physics.umd.edu/hep/drew/music/beats.html"},
{"source":"OpenStax University Physics 1, 17.6 Beats, sum-product identity and beat frequency","url":"https://openstax.org/books/university-physics-volume-1/pages/17-6-beats"},
{"source":"University of Maine ECE486, Numerically Controlled Oscillators: phase accumulator and changing frequency","url":"https://web.eece.maine.edu/~hummels/classes/ece486/docs/NCO_tutorial.pdf#page=1"},
{"source":"Georgia Tech DSP First, chirp and derivative of phase","url":"https://dspfirst.gatech.edu/archives/statemnt/sp_01/pset03_7.pdf#page=1"}],
"EP091":{"abs":abs(z),"phase_deg":phase,"f_hz":50,"T_ms":20,"omega_rad_s":100*np.pi,"phasor_reference_error":e_ph,"real_projection_error":err_s,"convention":"peak; same frequency only"},
"EP092":{"circle_error":e_circle,"equal_amplitude_frequency_scale":True,"intercepts_V":y0.tolist(),"B_V":2,"principal_deg":principal,"ratio_only_candidates_mod_360":candidates,"period_s":periods,"python_example_executed":code92,"python_points":n92},
"EP093":{"beat_identity_error":e_beat,"beat_hz":4,"mean_hz":442,"envelope_peak_times_s":peaks.tolist(),"envelope_zero_times_s":zeros.tolist(),"fs":fs,"n":len(t),"T_last_C":float(T[-1]),"f_last_hz":float(f[-1]),"phase_increment_error_rad":e_phase,"phase_analytic_error_rad":e_theta,"theta_initial":"theta[-1]=0","code_executed":code93},
"CS034":cs,"CS_source_sha256":hashlib.sha256((csdir/'generate_CS034.py').read_bytes()).hexdigest(),"unicode_glyphs":sorted(chars),"glyph_missing":missing}
(r/'QA_SENALES_v3_teorica.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(json.dumps(out,indent=2,ensure_ascii=False))
