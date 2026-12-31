from itertools import product
from pathlib import Path
import hashlib,re,json
from PIL import Image
root=Path(__file__).resolve().parents[3]
assert hashlib.sha256((root/'Intellecta_MD17_v1.1_checkpoint.zip').read_bytes()).hexdigest()=='96f83a2cacfe806a766c14a886fa1814dae9d33b30971756f422d36168d09939'
assert hashlib.sha256((root/'Clase 11 - Lenguajes formales y autómatas finitos.pdf').read_bytes()).hexdigest()=='3e5e73bbdd4d020fdb6c7837f05fcf075baf2909391fa180e7eb8f7ea26fc949'
def words(alpha,n):return {''.join(x)for x in product(alpha,repeat=n)}
def cat(L,M):return {u+v for u in L for v in M}
def powset(L,n):
 r={''}
 for _ in range(n):r=cat(r,L)
 return r
assert [len(w)for w in ['1110011','discreta','alumno@univ.edu']]==[7,8,15]
assert 'ab'+'baa'=='abbaa' and 'baa'+'ab'=='baaab'
assert len('pisa'+'papeles')==11 and '234'*2=='234234'
for n in range(13):assert len(words('ab',n))==2**n
assert cat({'a','ab'},{'b'})=={'ab','abb'}
L={'a','bb','ab','aa'};M={'c','cc'}
assert cat(L,M)=={'ac','bbc','abc','aac','acc','bbcc','abcc','aacc'} and cat(M,L)=={'ca','cbb','cab','caa','cca','ccbb','ccab','ccaa'}
assert cat(L,M)!=cat(M,L)
# Direct DFA acceptance without regex.
def a_b_dfa(w):
 s=0
 for c in w:s = (1 if c=='b' else 0) if s==0 else (1 if c=='b' else 2) if s==1 else 2
 return s in (0,1)
def abstar_dfa(w):
 s=0
 for c in w:s=1 if s==0 and c=='a' else 0 if s==1 and c=='b' else 2
 return s==0
def end_ab(w):
 state=0
 for c in w:state=1 if c=='a' else 2 if state==1 else 0
 return state==2
def eq(w):return a_b_dfa(w) and w.count('a')==w.count('b')
checks=0
for n in range(13):
 for w in words('ab',n):
  assert a_b_dfa(w)==bool(re.fullmatch(r'a*b*',w))
  assert abstar_dfa(w)==bool(re.fullmatch(r'(ab)*',w))
  assert end_ab(w)==bool(re.fullmatch(r'(a|b)*ab',w))
  assert eq(w)==(n%2==0 and w=='a'*(n//2)+'b'*(n//2))
  checks+=4
# All valid decompositions for p≤80. General proof is independent of testing.
pump=0
for p in range(1,81):
 w='a'*p+'b'*p
 assert eq(w)
 for j in range(p):
  for k in range(1,p-j+1):
   x=w[:j];y=w[j:j+k];z=w[j+k:];assert len(x+y)<=p and y=='a'*k and not eq(x+z)
   assert not eq(x+y*2+z)
   pump+=1
# Kleene powers L={0a,b1}; include epsilon when L contains it. 
for n in range(8):
 assert len(powset({'0a','b1'},n))==2**n 
 assert powset({'a',''},n)=={'a'*k for k in range(n+1)}
assert len({'0'*n+'1'*n for n in range(1,101)})==100
for p in range(1,30):
 w='a'*p+'b'+'a'*p
 for j in range(p):
  for k in range(1,p-j+1):
   t=w[:j]+w[j+k:];assert t!=t[::-1]
# Backreference is not a regular expression formal: r'([ab]+)\1' is copy language.
assert re.fullmatch(r'([ab]+)\1','abab') and not re.fullmatch(r'([ab]+)\1','abba')
cs=list(Path('.').glob('CS053_v3.0*.png'));assert len(cs)==4 and all(Image.open(p).size==(1080,1350) for p in cs)
out={'status':'PASS','source_zip_sha256':'96f83a2cacfe806a766c14a886fa1814dae9d33b30971756f422d36168d09939','source_pdf_sha256':'3e5e73bbdd4d020fdb6c7837f05fcf075baf2909391fa180e7eb8f7ea26fc949','regex_dfa_checks':checks,'all_valid_pumping_decompositions_p_le_80':pump,'exact_course_examples':'PASS lengths, concatenation 8+8, binary Kleene, finite n≤100','notes':'Finite tests supplement symbolic proof; no exhaustive finite test can establish a nonregular language. Class n≥1 and prior n≥0 explicitly distinguished.','CS053':'4/4, 1080x1350','references':['Cornell discrete mathematics, finite automata https://www.cs.cornell.edu/~rafael/discmath.pdf','MIT 18.404J lecture 3 pumping https://live.ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/a77711ed3d212bf472f3485883a121e0_MIT18_404f20_lec3.pdf','Cornell pumping lemma https://www.cs.cornell.edu/courses/cs2800/2017fa/lectures/lec24-pumping.html','Python re documentation https://docs.python.org/3/library/re.html']}
Path('qa_theory.json').write_text(json.dumps(out,indent=2,ensure_ascii=False));print(out)
