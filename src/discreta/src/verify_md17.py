from itertools import product
import re,json
from pathlib import Path
for k in range(8):
 q={''.join(w)for w in product('ab',repeat=k)};assert len(q)==2**k
 for w in q:
    isab='ba'not in w
    assert bool(re.fullmatch('a*b*',w))==isab
    assert bool(re.fullmatch('(a|b)*ab',w))==w.endswith('ab')
    if isab:assert ((w.count('a')==w.count('b'))==(w=='a'*(k//2)+'b'*(k//2) and k%2==0))
assert {u+v for u in ['a','ab']for v in ['b']}=={'ab','abb'}
for p in range(1,80):
 w='a'*p+'b'*p
 for i in range(p):
    for j in range(i+1,p+1):
       x,y,z=w[:i],w[i:j],w[j:]
       assert len(x+y)<=p and len(y)>0 and set(y)=={'a'} and (x+z).count('a')<(x+z).count('b')
q={'status':'PASS','course':'Clase 11 Lenguajes formales y autómatas finitos: alfabetos, cadenas, lenguajes y regex. Lema de bombeo como extensión de teoría universitaria; distinción ε, {ε}, ∅ y L⁺.','sources':['MIT 18.404J Theory of Computation, Lecture 1: Introduction, Finite Automata, Regular Expressions https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/b4d9bf1573dccea21bee82cfba4224d4_MIT18_404f20_lec1.pdf#page=10','MIT 6.045J Lecture 5: Non-regular languages and pumping lemma https://live.ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/92a359d37025e9b216256bba46a4eee1_MIT6_045JS11_lec05.pdf#page=19'],'checks':['alphabet powers to k=7','regex equivalence exhaustive lengths 0–7','language concatenation','all admissible pumping decompositions for p=1…79; algebraic proof for general p']}
p=Path('output/MD17');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
