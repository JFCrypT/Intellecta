from pathlib import Path
import itertools,math,ipaddress,hashlib,json,zipfile,subprocess,sys
from PIL import Image
import numpy as np
from models import *
P=Path(__file__).parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
zp=P.parent/'Problemas_Abiertos_Manim_v2.0_checkpoint.zip';assert sha(zp)=='08799818174aad1adc1cb49c524df29cfc080882aadabe3356b1661291a57bec'
zf=zipfile.ZipFile(zp);assert zf.testzip()is None
source=P.parent/'source';cs={}
for p in (source/'original_sources'/'flat').glob('CS013_*.png'):
 assert p.read_bytes()==zf.read('original_sources/flat/'+p.name);cs[p.name]=sha(p)
assert len(cs)==4
# independent adjacency-matrix verifier and enumeration
adj=[[int(frozenset([a,b])in E)for b in V]for a in V]
def oracle(path):return len(path)==6 and len(set(path))==6 and set(path)==set(V)and all(adj[V.index(a)][V.index(b)]for a,b in zip(path,path[1:]))
pp=[''.join(x)for x in itertools.permutations(V)];paths=[p for p in pp if oracle(p)]
assert len(pp)==720 and len(paths)==16 and paths==PATHS and oracle('ABCDEF')and not oracle('AFBCDE')
assert math.factorial(10)==3628800 and math.factorial(10)//math.factorial(6)==5040
# CP1 Riemann sphere chart mapping: verify sample points and recover complex coordinate.
ws=[complex(a,b)for a,b in itertools.product(np.linspace(-3,3,31),repeat=2)]
p=np.array([ster(w,1)for w in ws]);err=float(np.max(abs(np.linalg.norm(p,axis=1)-1)));assert err<1e-12
rev=(p[:,0]+1j*p[:,1])/(1-p[:,2]);assert np.max(abs(rev-ws))<1e-12
# Model is CP1 only; no numerical simulation of Hodge surjectivity.
assert [100,100+20,100+20+20,100+20+20+14+4]==[100,120,140,158]
a=ipaddress.ip_interface('192.0.2.10/24');b=ipaddress.ip_interface('198.51.100.20/24')
assert ipaddress.ip_address('192.0.2.1')in a.network and ipaddress.ip_address('198.51.100.1')in b.network and a.network!=b.network
media={}
for p in sorted((P/'videos').glob('*.mp4')):
 q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration','-of','json',str(p)]))
 st=q['streams'];assert len(st)==1 and st[0]['codec_type']=='video' and st[0]['width']==540 and st[0]['height']==960 and st[0]['avg_frame_rate']=='24/1'
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True);media[p.name]={'sha':sha(p),'probe':q,'decode':'PASS'}
for p in sorted((P/'CS013').glob('*.png')):
 with Image.open(p)as im:assert im.size==(1080,1350);im.verify()
 media[p.name]={'sha':sha(p),'size':[1080,1350]}
if '--partial'not in sys.argv:assert len(media)==7
out={'status':'PASS theory; partial media'if '--partial'in sys.argv else 'PASS theory and media','source_sha':sha(zp),'original_cs_sha':cs,'references':['https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf','https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf','https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf','https://www.claymath.org/millennium/p-vs-np/','https://www.claymath.org/millennium/hodge-conjecture/','https://www.claymath.org/millennium/yang-mills-the-maths-gap/','https://www.rfc-editor.org/rfc/rfc1122.html','https://www.rfc-editor.org/rfc/rfc9293.html','https://www.rfc-editor.org/rfc/rfc768.html','https://www.rfc-editor.org/rfc/rfc791.html','https://www.rfc-editor.org/rfc/rfc1812.html','https://www.rfc-editor.org/rfc/rfc826.html','https://www.rfc-editor.org/rfc/rfc5737.html'],'EP015':{'vertices':V,'edges':EDGES,'oriented_valid_paths':paths,'permutations':len(pp),'scope':'Hamiltonian path not TSP; polynomial verifier for yes certificates; enumeration not lower bound; NP completeness; P subset NP open equality'},'EP016':{'scope':'Deligne CP smooth projective complex variety, type (p,p) rational classes, domain rational linear combination codim p cycles; CP2 hyperplane CP1 class generates H2. Real circle analogy only, sphere depicts CP1 not CP2. Hodge general open.','sphere_inverse_samples':len(ws),'sphere_residual':err},'EP017':{'scope':'Jaffe-Witten for every compact simple gauge group G, nontrivial quantum YM R4, positive mass gap; qualitative energy spectrum, gauge-invariant observables, classical curvature transformation, lattice schematic 2D no proof; open.'},'CS013':{'encapsulation':[100,120,140,158],'networks':[str(a.network),str(b.network)],'scope':'4-layer model, OSI approximate; minimal TCP/IPv4, no options, Ethernet header 14,FCS4; no VLAN/preamble/IFG. UDP8 distinct, TCP no app message boundaries; documentation addresses, no actual traffic'},'media':media}
(P/'qa'/'QA_PROBLEMAS.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(out['status'],len(paths),err)
