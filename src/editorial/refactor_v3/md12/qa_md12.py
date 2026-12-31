from pathlib import Path
import itertools,json,hashlib,zipfile,subprocess,sys
from collections import Counter
from sympy import Poly,symbols
from PIL import Image
import models as md
P=Path(__file__).parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
zp=P.parent/'Intellecta_MD12_v1.1_checkpoint.zip';assert sha(zp)=='9f3ecf79cb972dda49c127926d5de011bf0bc72b137e51a70caa399dbaf231b5';assert zipfile.ZipFile(zp).testzip() is None
pdf=P.parent/'source'/'Clase 10 - Criptografía de clave privada(1).pdf';assert sha(pdf)=='51c71afa2873a7fea3493d4ff8194bd5722332abd7b16fba28bd566bf5266626'
assert md.M^md.K==md.C==0x40D8 and md.C^md.K==md.M
# Independent bitwise XOR via mod-2 addition, exhaustive OTP for small lengths.
count=0
for t in range(1,9):
 for m in range(1<<t):
  vals=[]
  for k in range(1<<t):
   c=sum((((m>>i)&1)+((k>>i)&1))%2<<i for i in range(t));assert c==m^k and c^k==m;vals.append(c);count+=1
  assert set(vals)==set(range(1<<t)) and len(vals)==len(set(vals))
assert ('10110010','11001100','01111110')==('10110010','11001100',f'{0b10110010^0b11001100:08b}')
assert (0b1011^0b1100)==0b0111 and (0b0110^0b1100)==0b1010 and 0b0111^0b1010==0b1101
# Independently enumerate the 4-bit state-machine with integer masks.
state=6;states=[];ss=[]
while state not in states:
 states.append(state);ss.append(state&1);new=((state>>3)+(state&1))%2;state=(state>>1)|(new<<3)
class_exact=['0110','0011','1001','0100','0010','0001','1000','1100','1110','1111','0111','1011','0101','1010','1101']
assert [f'{i:04b}'for i in states]==class_exact and f'{state:04b}'=='0110'
assert [''.join(map(str,z))for z in md.ST]==class_exact and md.step((0,0,0,0))==(0,0,0,0)
assert len(states)==15 and set(states)==set(range(1,16))
# All nonzero initial states cycle 15.
for initial in range(1,16):
 state=initial;seen=set()
 while state not in seen:
  seen.add(state);state=(state>>1)|((((state>>3)+(state&1))%2)<<3)
 assert len(seen)==15 and state==initial
x=symbols('x');assert Poly(x**4+x+1,x,modulus=2).is_irreducible
assert ss==md.SEQ and ''.join(map(str,ss))=='011001000111101' and ss.count(1)==8 and ss.count(0)==7
runs=Counter(len(list(g))for _,g in itertools.groupby(ss));assert dict(runs)=={1:4,2:2,3:1,4:1} and ss[0]!=ss[-1]
corr=[sum((1-2*ss[i])*(1-2*ss[(i+t)%15])for i in range(15))for t in range(15)]
assert corr==md.AC==[15]+[-1]*14
media={}
for p in sorted((P/'videos').glob('*.mp4')):
 q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration','-of','json',str(p)]))
 st=q['streams'];assert len(st)==1 and st[0]['codec_type']=='video' and st[0]['width']==540 and st[0]['height']==960 and st[0]['avg_frame_rate']=='24/1'
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True);media[p.name]={'sha':sha(p),'probe':q,'decode':'PASS'}
for p in sorted((P/'CS048').glob('*.png')):
 with Image.open(p)as im:assert im.size==(1080,1350);im.verify()
 media[p.name]={'sha':sha(p),'size':[1080,1350]}
if '--partial' not in sys.argv:assert len(media)==7
out={'status':'PASS theory; partial media'if '--partial'in sys.argv else 'PASS theory and media','source_sha256':sha(zp),'course_sha256':sha(pdf),'course_pages':'4–7 block/flow, 9–13 Vernam XOR BECA/FE12, 15–27 LFSR exact states, 28–32 Golomb','corrections':'Clase p6 characterization stream cipher as 1-bit block not general. p29 quantities inverted: actual 8 ones and 7 zeros. p31 no cryptographic security guarantee from autocorrelation. Period maximum needs primitive polynomial and nonzero seed; irreducible alone insufficient.','references':['NIST FIPS 197 https://csrc.nist.gov/pubs/fips/197/final','NIST SP800-38A https://csrc.nist.gov/pubs/sp/800/38/a/final','NIST SP800-38D https://csrc.nist.gov/pubs/sp/800/38/d/final','IETF RFC8439 https://www.rfc-editor.org/rfc/rfc8439.html','Shannon (1949) https://doi.org/10.1002/j.1538-7305.1949.tb00928.x','Menezes et al., HAC ch6 https://cacr.uwaterloo.ca/hac/about/chap6.pdf'],'EP133':'AES fixed block128, keys128/192/256; ECB symbolic deterministic block mapping; XOR illustrative, not real ChaCha20 output; CTR unique counter and AEAD','EP134':{'hex':[f'{md.M:04X}',f'{md.K:04X}',f'{md.C:04X}'],'exhaustive_OTP_pairs':count,'scope':'uniform independent secret key of message length used once, secrecy conditional on fixed length; no authentication, reuse identity leaks relation not automatic recovery'},'EP135':{'course_exact_states':class_exact,'period':15,'all_nonzero_seeds_verified':15,'primitive':'irreducible polynomial plus exhaustive maximal cycle','sequence':''.join(map(str,ss)),'ones':ss.count(1),'zeros':ss.count(0),'runs':dict(runs),'autocorrelation':corr},'media':media}
(P/'qa'/'QA_MD12.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(out['status'],count,corr)
