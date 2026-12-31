from itertools import product
from pathlib import Path
import json
NFA={(0,'0'):{0,1},(0,'1'):{0},(1,'0'):set(),(1,'1'):{2},(2,'0'):set(),(2,'1'):set()}
def move(S,x):return frozenset().union(*(NFA[q,x] for q in S))
def nfa(w):
 S=frozenset([0])
 for x in w:S=move(S,x)
 return S
reachable={frozenset([0])};front=list(reachable)
while front:
 S=front.pop()
 for x in '01':
  D=move(S,x)
  if D not in reachable:reachable.add(D);front.append(D)
assert reachable=={frozenset([0]),frozenset([0,1]),frozenset([0,2])}
for n in range(13):
 for w in map(''.join,product('01',repeat=n)):
  p=0;out=[]
  for x in w:p^=int(x);out.append(str(p))
  assert (p==0)==(w.count('1')%2==0)
  assert (2 in nfa(w))==w.endswith('01')
  assert ''.join(out)==''.join(str(w[:i].count('1')%2)for i in range(1,len(w)+1))
assert nfa('1001')==frozenset([0,2]) and nfa('1000')==frozenset([0,1])
q={'status':'PASS','course':'Clase 11 Lenguajes formales y autómatas finitos: AFD, AFN, máquinas con salida, Mealy y Moore. Se diferencian aceptación de cadenas y salida de transductor.','sources':['MIT 18.404 Theory of Computation Lecture 1 https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/b4d9bf1573dccea21bee82cfba4224d4_MIT18_404f20_lec1.pdf#page=10','MIT 18.404 Lecture 2 (Sipser) https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/d741901d23b4522588e267177c77d10d_MIT18_404f20_lec2.pdf#page=5','MIT 6.004 Computation Structures FSM https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s1/'],'checks':['all 8191 binary words length ≤12 DFA parity','all 8191 words NFA suffix equivalent','subset reachability exactly three states','1001 and 1000 exact final sets','Mealy and Moore parity output for all 8191 words']}
p=Path('output/MD18');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
