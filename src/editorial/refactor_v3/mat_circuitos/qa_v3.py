import numpy as np,math,json,hashlib,zipfile,subprocess,sys
from pathlib import Path
from scipy import signal,special,optimize
from scipy.integrate import solve_ivp
import sympy as sp
from PIL import Image
from models import *
P=Path(__file__).parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
zip_path=P.parent/'Matematica_Circuitos_Manim_v2.0_checkpoint.zip'
assert sha(zip_path)=='7ec79712589d8e75c916cf944c01bbab0ecd8c70ee9008e9732132571778ba9c'
zipf=zipfile.ZipFile(zip_path);assert zipf.testzip() is None
sourcehash={}
for p in (P.parent/'source'/'original_sources'/'flat').glob('CS014_*.png'):
 assert p.read_bytes()==zipf.read('original_sources/flat/'+p.name);sourcehash[p.name]=sha(p)
assert len(sourcehash)==4
# Independent geometry residuals and lifted winding.
a=np.array([sphere(u,v) for u in np.linspace(0,2*np.pi,121) for v in np.linspace(.022,np.pi/2,31)])
b=np.array([torus(u,v) for u in np.linspace(0,2*np.pi,121) for v in np.linspace(0,np.pi,31)])
err_s=float(np.max(abs(np.linalg.norm(a,axis=1)-2.6)))
err_t=float(np.max(abs((np.sqrt(b[:,0]**2+b[:,1]**2)-2.)**2+b[:,2]**2-.7**2)))
assert err_s<1e-12 and err_t<1e-12
wind=[]
for v in np.linspace(0,np.pi,31):
 b1=np.array([torus(u,v) for u in np.linspace(0,2*np.pi,121)])
 assert np.linalg.norm(b1[0]-b1[-1])<1e-12
 phi=np.unwrap(np.arctan2(b1[:,1],b1[:,0]));wind.append(float((phi[-1]-phi[0])/(2*np.pi)))
assert np.max(np.abs(np.array(wind)-1))<1e-12
# Note: topological noncontractibility follows winding projection; numeric samples illustrate, not prove Poincare.
s,R1,R2,C1,C2=sp.symbols('s R1 R2 C1 C2',positive=True);n1,n2,v=sp.symbols('n1 n2 v')
pb=sp.solve([(n1-v)/R1+(n1-n2)/R2+s*C2*(n1-n2),(n2-n1)/R2+s*C1*n2],[n1,n2])[n2]/v
assert sp.simplify(pb-1/(1+s*C1*(R1+R2)+s*s*R1*R2*C1*C2))==0
CC=sp.symbols('C',positive=True)
hp=sp.solve([s*CC*(n1-v)+s*CC*(n1-n2)+(n1-n2)/R2,s*CC*(n2-n1)+n2/R1],[n1,n2])[n2]/v
assert sp.simplify(hp-s*s/(s*s+2*s/(R1*CC)+1/(R1*R2*CC*CC)))==0
def h(fc,hp=False):
 b,a=signal.butter(2,2*np.pi*fc,analog=True,btype='high' if hp else 'low');return signal.freqs(b,a,W)[1]
HH={'PB':h(50),'PA':h(200,True),'PBand':h(50,True)*h(200),'RB':h(50)+h(200,True)}
for key,y in HH.items():
 assert np.max(abs(FILTERS[key]-y))<1e-12
 # explicit amplitude-phase recombination independent of complex matrix multiplication
 out=sum(abs(hh)*np.sin(2*np.pi*f*TIM+np.angle(hh))for f,hh in zip(F,y))
 assert np.max(abs(out-waveform(FILTERS[key])))<1e-12
z,p,k=signal.cheby1(4,3,1,analog=True,output='zpk');g0=abs(signal.freqs_zpk(z,p,k,[0])[1][0]);wc=optimize.brentq(lambda w:abs(signal.freqs_zpk(z,p,k,[w])[1][0])/g0-1/np.sqrt(2),1,2)
pairs=sorted([(-2*q.real/abs(q)**2*wc,1/abs(q)**2*wc**2)for q in p if q.imag>0],reverse=True)
assert np.max(abs(np.array(pairs)-np.array(CHEB)))<1e-10
# both signs and equivalent ODE response
GG=6/(s+1);assert sp.simplify(GG/(1+GG)-6/(s+7))==0 and sp.simplify(GG/(1-GG)-6/(s-5))==0
t=np.linspace(0,3,401);n=solve_ivp(lambda t,c:[6-7*c[0]],[0,3],[0],t_eval=t,rtol=1e-10,atol=1e-12).y[0];e=6/7*(1-np.exp(-7*t));err=max(abs(n-e));assert err<1e-8
tp=np.linspace(0,1,401);p=solve_ivp(lambda t,c:[6+5*c[0]],[0,1],[0],t_eval=tp,rtol=1e-10,atol=1e-12).y[0];perr=max(abs(p-6/5*(np.exp(5*tp)-1)));assert perr<1e-6
sig=special.expit;norm=lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi);xx=np.array([-4,-2,-.3,.3,2,4]);dd=1e-5
acts=[(sig,lambda x:sig(x)*(1-sig(x))),(np.tanh,lambda x:1-np.tanh(x)**2),(lambda x:np.maximum(0,x),lambda x:(x>0).astype(float)),(lambda x:np.maximum(x,.1*x),lambda x:np.where(x>0,1,.1)),(lambda x:x*sig(x),lambda x:sig(x)+x*sig(x)*(1-sig(x))),(lambda x:x*special.ndtr(x),lambda x:special.ndtr(x)+x*norm(x))]
errs=[float(max(abs((fn(xx+dd)-fn(xx-dd))/(2*dd)-df(xx))))for fn,df in acts];assert max(errs)<1e-8
logits=np.array([2.,1.,0.]);pp=special.softmax(logits);jac=np.diag(pp)-np.outer(pp,pp);fd=np.column_stack([(special.softmax(logits+dd*b)-special.softmax(logits-dd*b))/(2*dd)for b in np.eye(3)]);jerr=float(max(abs(jac-fd).flat));assert jerr<1e-8 and abs(sum(pp)-1)<1e-12
media={}
for p in sorted((P/'videos').glob('*.mp4')):
 q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration','-of','json',str(p)]))
 st=q['streams'];assert len(st)==1 and st[0]['codec_type']=='video' and st[0]['width']==540 and st[0]['height']==960 and st[0]['avg_frame_rate']=='24/1'
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True);media[p.name]={'sha':sha(p),'probe':q,'decode':'PASS'}
for p in sorted((P/'CS014').glob('*.png')):
 with Image.open(p)as im:assert im.size==(1080,1350);im.verify()
 media[p.name]={'sha':sha(p),'size':[1080,1350]}
if '--partial' not in sys.argv:assert len(media)==7
out={'status':'PASS theory; partial media'if '--partial'in sys.argv else 'PASS theory and media','source_sha256':sha(zip_path),'original_CS014_sha256':sourcehash,'references':['https://www.claymath.org/millennium/poincare-conjecture/','https://www.claymath.org/wp-content/uploads/2022/06/poincare.pdf','https://arxiv.org/abs/math/0211159','https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/','https://www.ti.com/lit/an/sloa024b/sloa024b.pdf','https://www.ti.com/lit/an/sloa049d/sloa049d.pdf','https://ocw.mit.edu/courses/16-06-principles-of-automatic-control-fall-2012/0c48cd5c5cfc2f01a74ae06ade449411_MIT16_06F12_Lecture_4.pdf','https://docs.pytorch.org/cppdocs/api/nn/activation.html','https://docs.pytorch.org/docs/main/generated/torch.nn.SiLU.html','https://docs.pytorch.org/docs/main/generated/torch.nn.modules.activation.GELU.html'],'EP018':{'sphere_residual':err_s,'torus_residual':err_t,'31_loops_winding':wind,'scope':'S2/T2 are actual 3D embedded two-dimensional surfaces; S3 in R4 is the conclusion about a closed connected simply connected 3-manifold, no animation proof. Ricci flow equation and historical dates sources Clay.'},'EP031':{'gains':{k:abs(h).tolist()for k,h in HH.items()},'KCL_unity_gain':'PASS symbolic exact PB and PA','Chebyshev_pairs':pairs,'relative_DC_half_power_over_edge':float(wc),'scope':'each branch normalized independently; complex sum not magnitudes; nominal ideal filters'},'EP034':{'poles':[-7,5],'negative_response_max_error':float(err),'positive_response_max_error':float(perr)},'CS014':{'derivative_errors':errs,'softmax':pp.tolist(),'Jacobian_error':jerr,'non_differentiability_at_zero':'ReLU and Leaky ReLU (alpha as stated), finite differences evaluated away from zero'},'media':media}
(P/'qa'/'QA_MC.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(out['status'],err_s,err_t,err,perr,max(errs),jerr)
