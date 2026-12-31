from pathlib import Path
import math,itertools,json,hashlib,subprocess,zipfile,sys
from PIL import Image
P=Path(__file__).parent;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
zip_path=P.parents[2]/'Intellecta_MD09_v1.1_checkpoint.zip'
assert sha(zip_path)=='705dcc678600a88f8b3d881aec4adb088bd58047b1f3518cb7017cb05cc98314'
assert zipfile.ZipFile(zip_path).testzip() is None
pdf=P.parent/'source'/'Clase 7 - Aritmética modular.pdf'
assert sha(pdf)=='784f05562e373dcbd956d576192124a13aa7bf7d2847f1646c67d3a9d423b1fe'
checks={}
ncount=0
for n in range(2,31):
 for a,b,c in itertools.product(range(n),repeat=3):
  assert ((a+b)+c)%n==(a+(b+c))%n and ((a*b)*c)%n==(a*(b*c))%n
  assert (a*(b+c))%n==(a*b+a*c)%n and ((a+b)*c)%n==(a*c+b*c)%n
  assert (a+b)%n==(b+a)%n and (a*b)%n==(b*a)%n;ncount+=1
 for a in range(n):
  assert (a+0)%n==a and (a*1)%n==a and (a+(-a)%n)%n==0
  assert any((a*b)%n==1 for b in range(n))==(math.gcd(a,n)==1)
 units=[a for a in range(n)if math.gcd(a,n)==1]
 assert all(a*b%n in units for a,b in itertools.product(units,repeat=2))
 prime=all(n%d for d in range(2,math.isqrt(n)+1));assert prime==all(a in units for a in range(1,n))
checks['ring_axioms_triples']=ncount
assert (2*3)%6==0 and (4+4)%6==2 and (2*3)%5==1 and (4*4)%5==1
seq=[pow(2,k,11)for k in range(11)];assert seq==[1,2,4,8,5,10,9,7,3,6,1] and len(set(seq[:-1]))==10
checks['generator_Z11']=seq
assert 79==19*4+3 and 17%7==3 and (5+4)%7==2 and (8*7)%11==1 and (3*5)%7==1 and (4+3)%7==0
count=0
for n in range(2,41):
 for a,b in itertools.product(range(n),repeat=2):
  d=math.gcd(a,n);xs=[x for x in range(n)if a*x%n==b];assert len(xs)==(d if b%d==0 else 0)
  if xs:assert len(set(x%(n//d)for x in xs))==1
  count+=1
checks['linear_equations_exhaustive']=count
assert [x for x in range(28)if 8*x%28==12]==[5,12,19,26] and (2*4)%7==1 and (4*3)%7==5
assert [x for x in range(6)if 4*x%6==2]==[2,5] and not any(4*x%6==1 for x in range(6)) and not any(5*x%10==2 for x in range(10))
checks['course_linear']={'reduced':'2x ≡ 3 mod 7','sol':[5,12,19,26],'no_solution':'5x ≡ 2 mod 10'}
ns=[5,2,7,3];as_=[2,0,-1,2];N=math.prod(ns);assert all(math.gcd(a,b)==1 for a,b in itertools.combinations(ns,2))
Ns=[N//n for n in ns];ys=[next(y for y in range(n)if Ni*y%n==1) for n,Ni in zip(ns,Ns)];terms=[a*Ni*y for a,Ni,y in zip(as_,Ns,ys)]
xs=list(range(N));counts=[len(xs)]
for n,a in zip(ns,as_):xs=[x for x in xs if x%n==a%n];counts.append(len(xs))
assert Ns==[42,105,30,70] and ys==[3,1,4,1] and terms==[252,0,-120,140] and sum(terms)==272 and xs==[62] and counts==[210,42,21,3,1]
checks['CRT_course']={'moduli':ns,'a':as_,'N':N,'Ni':Ns,'yi':ys,'terms':terms,'candidates_after_filter':counts,'solution':xs,'residues':[62%n for n in ns]}
count=0
for m,n in itertools.product(range(2,16),repeat=2):
 for a,b in itertools.product(range(m),range(n)):
  matches=[x for x in range(math.lcm(m,n)) if x%m==a and x%n==b];assert len(matches)==int((a-b)%math.gcd(m,n)==0);count+=1
checks['general_CRT_exhaustive']=count
assert (2*5*2+3*3*2)%15==8 and [x for x in range(15)if x%3==2 and x%5==3]==[8]
media={}
for p in sorted((P/'videos').glob('*.mp4')):
 q=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_frames:format=duration','-of','json',str(p)]))
 st=q['streams'];assert len(st)==1 and st[0]['codec_type']=='video' and st[0]['width']==540 and st[0]['height']==960 and st[0]['avg_frame_rate']=='24/1'
 subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True);media[p.name]={'sha':sha(p),'probe':q,'decode':'PASS'}
for p in sorted((P/'CS045').glob('*.png')):
 with Image.open(p)as im:assert im.size==(1080,1350);im.verify()
 media[p.name]={'sha':sha(p),'size':[1080,1350]}
if '--partial' not in sys.argv:assert len(media)==8
r={'status':'PASS theory; partial media' if '--partial' in sys.argv else 'PASS theory and media','source':{'zip':sha(zip_path),'course_sha':sha(pdf),'course_pages':'5–16 structures, 19–25 residues and inverses, 38–41 congruences, 45–61 linear equations, 63–69 CRT','scope':'exact class examples 79≡3 mod4; inverse 8 mod11; 8x≡12 mod28; 5x≡2 mod10; four-modulus CRT 62. Original checkpoint smaller examples also retained. No institutional/person data in visuals.','corrections':'General ring without zero divisors is not automatically division ring (class p17); no security guarantee from absence of zero divisors. CRT p68 typographical divisor 27 corrected to 3; exact residues unchanged.'},'references':['MIT Goemans https://math.mit.edu/~goemans/18310S15/modarithm-algebra-notes.pdf','MIT Mathematics for Computer Science 2015 chapter 8 https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf','MIT 6.1200J modular arithmetic https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec09.pdf'],'checks':checks,'media':media}
(P/'qa'/'QA_MD09.json').write_text(json.dumps(r,indent=2,ensure_ascii=False));print(json.dumps(checks,ensure_ascii=False))
