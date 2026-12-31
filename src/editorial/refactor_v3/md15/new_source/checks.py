from model import *
from pathlib import Path
import json
from sympy import symbols
from sympy.logic.boolalg import And,Or,Not,simplify_logic
checks={}
def check(k,b):assert b,k;checks[k]='PASS'
check('truth class exact 000,010,100,110,111',[bitstr(v)for v in BIN3 if fclass(*v)]==['000','010','100','110','111'])
check('truth dossier plus C',[bitstr(v)for v in BIN3 if fplus(*v)]==['001','011','101','110','111'])
for a in (0,1):
 check(f'neutro dominancia complemento idempotencia {a}',(a|0)==a and (a&1)==a and (a|1)==1 and (a&0)==0 and (a|a)==a and (a&a)==a and (a|(1-a))==1 and (a&(1-a))==0 and (1-(1-a))==a)
for a,b in BIN2:
 k=bitstr((a,b))
 check('gate table '+k, (a&b)==int(a and b) and (a|b)==int(a or b) and (a^b)==int(a!=b) and(1-(a^b))==int(a==b))
 check('De Morgan '+k,1-(a|b)==((1-a)&(1-b)) and 1-(a&b)==((1-a)|(1-b)))
 check('Duality class and absorption '+k,(a&(b|1))==a and(a|(b&0))==a and(a|(a&b))==a and(a&(a|b))==a)
 check('factorization '+k,((a&b)|(a&(1-b)))==(a&(b|(1-b)))==a)
 check('class h all intermediate '+k,hclass(a,b)==((a|((a|(1-b))&b))&((a&(1-b))|(1-a)))==((a|(a&b)|((1-b)&b))&((a&(1-b))|(1-a)))==(a&((a&(1-b))|(1-a)))==((a&a&(1-b))|(a&(1-a)))==(a&(1-b)))
for a,b,c in BIN3:
 k=bitstr((a,b,c))
 check('comm assoc '+k,(a|b)==(b|a) and (a&b)==(b&a) and ((a|b)|c)==(a|(b|c)) and ((a&b)&c)==(a&(b&c)))
 check('distributive dual '+k,(a&(b|c))==((a&b)|(a&c)) and(a|(b&c))==((a|b)&(a|c)) and fplus(a,b,c)==((a|c)&(b|c)))
 check('class page34 all intermediate '+k,simpl34(a,b,c)==((a&b&c)|((1-c)&b&c)|((1-a)&(1-b)))==((a&b&c)|(b&(c&(1-c)))|((1-a)&(1-b)))==((a&b&c)|(b&0)|((1-a)&(1-b)))==((a&b&c)|((1-a)&(1-b))))
 check('class page35 '+k,simpl35(a,b,c)==(a|(b&(1-c)&(1-a))))
x,y,z=symbols('x y z')
h=And(Or(x,And(Not(And(Not(x),y)),y)),Not(And(Or(Not(x),y),x)))
check('SymPy class h',simplify_logic(h)==And(x,Not(y)))
f=Or(And(Or(x,Not(z)),y,z),Not(Or(x,y)))
check('SymPy class p34',simplify_logic(f,form='dnf')==Or(And(x,y,z),And(Not(x),Not(y))))
edges=[(u,v)for i,u in enumerate(BIN3)for v in BIN3[i+1:]if sum(a!=b for a,b in zip(u,v))==1]
check('hypercube 8 vertices 12 edges degree3',len(edges)==12 and all(sum(v in e for e in edges)==3 for v in BIN3))
p=Path(__file__).parent.parent;p.joinpath('QA_checks.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False));print(len(checks),'PASS')
