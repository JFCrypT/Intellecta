from itertools import product
import json
from pathlib import Path
for a,b,c in product((0,1),repeat=3):
 assert (a|(a&b))==a==(a&(a|b))
 assert (a&(b|c))==((a&b)|(a&c))
 assert (a|(b&c))==((a|b)&(a|c))
 assert 1-(a|b)==((1-a)&(1-b))
 assert 1-(a&b)==((1-a)|(1-b))
 assert (a^b)==((a&(1-b))|((1-a)&b))
 assert ((a&b)|c)==((a|c)&(b|c))
 assert ((a&b)|(a&(1-b)))==a
assert [4*a+2*b+c for a,b,c in product((0,1),repeat=3)if (a&b)|c]==[1,3,5,6,7]
q={'status':'PASS','course':'Clase 9 Álgebra de Boole: propiedades, dualidad, funciones, operadores y ejemplo f=xy+z.','sources':['MIT OCW 6.071J Lecture 15, Boolean operators, identities and truth tables https://ocw.mit.edu/courses/6-071j-introduction-to-electronics-signals-and-measurement-spring-2006/51c0f7cd6d79415611169e1d927d72f1_25_intro_digital.pdf#page=20','MIT 6.004 Computation Structures Logic Synthesis https://ocw.mit.edu/courses/6-004-computation-structures-spring-2009/e2cc46769d2113149671d12e86c123f1_MIT6_004s09_lec04.pdf#page=3'],'checks':['absorption','both distributive identities','both De Morgan laws','XOR definition','f equals factored form','simplification','all minterm indices, 8 vertex values'],'truth_table':[{'input':f'{a}{b}{c}','f':(a&b)|c}for a,b,c in product((0,1),repeat=3)]}
p=Path('output/MD15');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
