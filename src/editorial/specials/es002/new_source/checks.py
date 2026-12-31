from model import *
from pathlib import Path
import itertools,json,math
checks={}
def check(k,b):assert b,k;checks[k]='PASS'
# exact formula using independent integer factorials and rational arithmetic
for n in range(366):
 exact=F(1)-F(factorial(365), factorial(365-n)*365**n)
 assert p_any(n)==exact
check('366 exact formula comparisons n=0..365',True)
check('pigeonhole n=366..1000',all(p_any(n)==1 for n in range(366,1001)))
check('strict less than 100% for 365',p_any(365)<1)
check('threshold 23',p_any(22)<F(1,2)<p_any(23) and all(p_any(n)<F(1,2)for n in range(23)))
check('display 22',pct(p_any(22))=='47,57%')
check('display 23',pct(p_any(23))=='50,73%')
check('display 57',pct(p_any(57))=='99,01%' and p_any(56)<F(99,100)<p_any(57))
check('display conditional complement',pct(1-p_any(23))=='49,27%')
check('fixed 23',p_fixed(23)==1-F(364,365)**22 and pct(p_fixed(23))=='5,86%')
check('pair count',comb(23,2)==253 and sum(range(1,23))==253)
check('n/365',F(23,365)!=p_any(23) and pct(F(23,365))=='6,30%')
check('hypothetical exactly one matching pair',len(EX)==23 and len(set(EX))==22 and EX[3]==EX[16]==134 and sum(a==b for a,b in itertools.combinations(EX,2))==1)
# direct brute-force for small alphabets demonstrates pair-dependence and exact collisions.
enumerated=0
for d in range(2,8):
 for n in range(0,6):
  allw=list(itertools.product(range(d),repeat=n))
  observed=F(sum(len(set(w))<n for w in allw),len(allw))
  assert observed==p_any(n,d)
  if n>1:
   fixed=F(sum(w[0] in w[1:]for w in allw),len(allw))
   assert fixed==p_fixed(n,d)
  enumerated+=len(allw)
check('brute force sample spaces '+str(enumerated),True)
d=5
w=list(itertools.product(range(d),repeat=3))
Pab=F(sum(a==b for a,b,c in w),len(w))
Pbc=F(sum(b==c for a,b,c in w),len(w))
Pab_bc=F(sum(a==b==c for a,b,c in w),len(w))
assert Pab_bc==Pab*Pbc==F(1,d*d) # pairwise independent
assert Pab_bc != Pab*Pbc*F(1,d) # triple dependence
check('pairwise but not mutual independence verified',True)
check('conditional factor sequence', [365-i for i in range(23)]==list(range(365,342,-1)))
check('calendar cells',len(set((i%20,i//20) for i in range(365)))==365)
check('date index nonleap 14 May',31+28+31+30+14==134)
p=Path(__file__).parent.parent
p.joinpath('QA_checks.json').write_text(json.dumps({'checks':checks,'p22':float(p_any(22)),'p23':float(p_any(23)),'p57':float(p_any(57)),'p_fixed23':float(p_fixed(23)),'pair_count':253},ensure_ascii=False,indent=2))
print(len(checks),'PASS',enumerated,'enumerated')
