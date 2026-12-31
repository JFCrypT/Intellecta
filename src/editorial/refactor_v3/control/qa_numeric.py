from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.signal import TransferFunction,step
import numpy as np,json
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
n=0
def ck(v):
 global n;n+=1;assert v
t=np.linspace(0,12,12001);err={}
for z in [0,.25,.5,1,2]:
 sol=solve_ivp(lambda t,y:[y[1],16-8*z*y[1]-16*y[0]],(0,12),[0,0],t_eval=t,rtol=1e-11,atol=1e-12).y[0]
 exact=step(TransferFunction([16],[1,8*z,16]),T=t)[1];err[z]=float(np.max(abs(sol-exact)));ck(err[z]<1e-9)
wd=4*np.sqrt(.75);h=lambda t:1-np.exp(-2*t)*(np.cos(wd*t)+2/wd*np.sin(wd*t))
tp=np.pi/wd;mp=100*(h(tp)-1);ts=brentq(lambda x:h(x)-.98,1.85,2.2)
ck(abs(tp-.90689968)<1e-7);ck(abs(mp-16.30335)<1e-5);ck(abs(ts-2.01908724)<1e-7);ck(np.all(abs(h(t[t>ts])-1)<=.02));ck(h(ts-.001)<.98);ck(abs(1-np.exp(-1)-.6321205588)<1e-10)
L=lambda w:4/(1+1j*w)**3;wc=brentq(lambda x:abs(L(x))-1,.01,10);wp=brentq(lambda x: -3*np.arctan(x)+np.pi,1,3);pm=180-3*np.degrees(np.arctan(wc));gmdb=-20*np.log10(abs(L(wp)))
ck(abs(abs(L(1))-np.sqrt(2))<1e-12);ck(abs(np.angle(L(1),deg=True)+135)<1e-12);ck(abs(wc-1.23281876)<1e-7);ck(abs(pm-27.14163)<1e-5);ck(abs(gmdb-6.0206)<1e-5)
roots={}
for K in [4,8,10]:
 r=np.roots([1,3,3,1+K]);roots[K]=[[float(x.real),float(x.imag)] for x in r];ck(np.max(abs((r+1)**3+K))<1e-12);ck(np.sign(np.max(r.real))==np.sign(K-8) or abs(np.max(r.real))<1e-12)
VCC=10;VBE=.7;RB=930e3;RC=5e3;beta=100;VT=.026;IB=(VCC-VBE)/RB;IC=beta*IB;IE=IC+IB;VCE=VCC-IC*RC;gm=IC/VT;rpi=beta/gm;re=VT/IE
ck(np.isclose(IB,10e-6));ck(np.isclose(IC,1e-3));ck(np.isclose(VCE,5));ck(np.isclose(rpi,(beta+1)*re))
vC=np.linalg.solve([[1/RC]],[-gm])[0];Zi=1/(1/RB+1/rpi);vCB=np.linalg.solve([[1/RC]],[gm])[0];vE=np.linalg.solve([[1/1000+gm+1/rpi]],[gm+1/rpi])[0]
ck(abs(vC+192.30769)<1e-5);ck(abs(Zi-2592.75)<.02);ck(abs(vCB-192.30769)<1e-5);ck(abs(vE-.974903)<1e-6);ck(np.isclose(vE,1000/(1000+re)))
plates=[]
for f in sorted(Path('source/original_sources/flat').glob('CS015*.png')):
 g=Path('CS015')/(f.stem+'_v3.png');o=np.array(Image.open(f).convert('RGB'));a=np.array(Image.open(g).convert('RGB'));m=(a!=o).any(axis=-1)
 ck(o.shape==a.shape==(1350,1080,3));ck(np.all(o[m]==o[m][0]));ck(np.all(a[m]==[7,26,40]));plates.append(dict(file=g.name,changed_bg_pixels=int(m.sum()),all_other_pixels_exact=True))
ck(len(plates)==10)
font=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf');chars=set().union(*(set(s.cmap) for s in font['cmap'].tables));s=Path('control_v3.py').read_text();nonascii={x for x in s if ord(x)>127};ck(all(ord(x) in chars for x in nonascii))
out=dict(status='PASS',assertions=n,ODE_max_errors=err,t_samples=len(t),tp=tp,Mp_percent=mp,ts_2pct=ts,L1abs=abs(L(1)),L1phase_deg=np.angle(L(1),deg=True),wc=wc,wp=wp,PM_deg=pm,GM_dB=gmdb,closed_loop_roots=roots,IB=IB,IC=IC,VCE=VCE,gm=gm,rpi=rpi,re=re,AvEC=vC,ZiEC=Zi,AvCB=vCB,AvCC=vE,CS015=plates,nonascii_glyphs_verified=len(nonascii))
Path('qa/qa_teorica.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False))
