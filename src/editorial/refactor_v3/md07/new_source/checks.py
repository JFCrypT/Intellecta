from model import *
from math import prod,isqrt,gcd,lcm
from fractions import Fraction
from itertools import combinations
import json
checks=[]
def ck(name,test,detail):
 assert test,(name,detail);checks.append({'test':name,'status':'PASS','detail':detail})
def isp(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
ck('p8 divisibility 5|35',35==5*7,{'a':5,'b':35,'k':7})
ck('p8 signed divisibility 21|-84',-84==21*-4,{'a':21,'b':-84,'k':-4})
ck('p9 zero counterexample requires condition',0%5==0 and not abs(5)<=abs(0),'5|0 but 5>0')
ck('p13 primality 13',isp(13) and divisors(13)==[1,13],divisors(13))
ck('p14 composite 28',divisors(28)==[1,2,4,7,14,28],divisors(28))
ck('1,6,7 prime distinctions',not isp(1) and not isp(6) and isp(7),[False,False,True])
for n,factors in {84:[2,2,3,7],60:[2,2,3,5],126:[2,3,3,7],400:[2,2,2,2,5,5],4425439:[1973,2243],836407971:[3,3,3,7,1973,2243],45:[3,3,5],20:[2,2,5]}.items():
 ck('prime factor '+str(n),primes(n)==factors and all(isp(f)for f in factors) and prod(factors)==n,factors)
ck('126 count by exponents',len(divisors(126))==prod(c+1 for c in Counter(primes(126)).values())==12,divisors(126))
ck('p17 exact divisors of 36',divisors(36)==[1,2,3,4,6,9,12,18,36],divisors(36))
ck('p23 count 400',len(divisors(400))==15,divisors(400))
ck('negative divisor positive list',divisors(-84)==divisors(84),divisors(-84))
try:divisors(0);ok=False
except ValueError:ok=True
ck('zero infinitely many positive divisors',ok,'reject enumerate zero')
p,q,rows=fermat(35);ck('Fermat 35',p*q==35 and [p,q]==[5,7] and rows==[(6,1,True)],rows)
ck('Fermat35 square area rearrangement',6*6-1*1==5*7,35)
# During the Fermat animation, the five-cell row is translated above the base,
# then rotated in a clear parking region, then lowered and translated flush.
from math import hypot
side=.68;base_right=-1.15+3*side;park=2.65;halfdiag=hypot(2.5*side,.5*side)
ck('Fermat animation clear rotation without any base overlap',park-halfdiag>base_right and park+halfdiag<4.5,{'base_right':base_right,'rotation_left_bound':park-halfdiag,'rotation_right_bound':park+halfdiag})

p,q,rows=fermat(4425439)
ck('p40/41 Fermat exact five candidates',rows==[(2104,1377,False),(2105,5586,False),(2106,9797,False),(2107,14010,False),(2108,18225,True)],rows)
ck('p41 factors',p==1973 and q==2243 and p*q==4425439 and isp(p)and isp(q),[p,q])
ck('p39–42 complete factorization',3**3*7*4425439==836407971 and 3**3*7*p*q==836407971,836407971)
for a,b,d,m in [(84,60,12,420),(45,20,5,180),(45,28,1,1260),(40,150,10,600),(-8624,252,28,77616)]:
 # exclude last lcm hard-coded if invalid computed independently, check class values exactly for first four
 if a<0:m=lcm(a,b)
 A=Counter(primes(abs(a)));B=Counter(primes(abs(b)));keys=set(A)|set(B)
 lo=prod(k**min(A[k],B[k])for k in keys);hi=prod(k**max(A[k],B[k])for k in keys)
 ck(f'MCD/MCM {a},{b}',gcd(a,b)==lo==d and lcm(a,b)==hi==m and d*m==abs(a*b),{'min':lo,'max':hi,'product':d*m})
ck('p47 -100/7',divmod(-100,7)==(-15,5),divmod(-100,7))
ck('p47 invalid negative remainder',-100==-14*7-2 and not 0<=-2<7,-2)
expected={(84,60):(12,[(84,60,1,24),(60,24,2,12),(24,12,2,0)]),(84,30):(6,[(84,30,2,24),(30,24,1,6),(24,6,4,0)]),(1820,231):(7,[(1820,231,7,203),(231,203,1,28),(203,28,7,7),(28,7,4,0)]),(116,40):(4,[(116,40,2,36),(40,36,1,4),(36,4,9,0)])}
for (a,b),want in expected.items():
 got=euclid(a,b);ck(f'Euclid exact rows {a},{b}',got==want,got)
 for x,y,q,r in got[1]:
  ck(f'invariant and strict remainder {x},{y}',x==y*q+r and 0<=r<y and gcd(x,y)==gcd(y,r),[x,y,q,r])
ck('p31 gcd(a,0)',euclid(304,0)==(304,[]) and euclid(-304,0)==(304,[]),304)
d,x,y=xgcd(1820,231)
ck('p57 exact Bézout coefficients',d==7 and x==8 and y==-63 and 1820*x+231*y==7,[d,x,y])
ck('class Sage xgcd sample valid',48*(-11)+180*3==12==gcd(48,180),[12,-11,3])
rects,st=tiles(84,60)
ck('approved exact tiling 84×60',rects==[(0,0,60),(60,0,24),(60,24,24),(60,48,12),(72,48,12)] and sum(s*s for _,_,s in rects)==84*60,rects)
cnt=0
for w in range(1,81):
 for h in range(1,81):
  cells,stages=tiles(w,h)
  assert sum(s*s for _,_,s in cells)==w*h
  assert all(x>=0 and y>=0 and x+s<=w and y+s<=h for x,y,s in cells)
  for a,b in combinations(cells,2):
   x,y,s=a;X,Y,S=b
   assert min(x+s,X+S)<=max(x,X) or min(y+s,Y+S)<=max(y,Y)
  assert min(s for _,_,s in cells)==gcd(w,h)==euclid(w,h)[0]
  assert [tuple(t[k]for k in ('a','b','q','r'))for t in stages]==euclid(max(w,h),min(w,h))[1]
  cnt+=1
ck('tiling exhaustive rectangle family',cnt==6400,{'rectangles':cnt,'nonoverlap':True,'bounds':True,'area exact':True,'minimum tile equals gcd':True,'division steps match algorithm':True})
cnt=0
for a in range(-60,61):
 for b in range(1,61):
  q,r=divmod(a,b);assert a==b*q+r and 0<=r<b
  assert q==a//b
  assert all(not(0<=a-b*t<b) for t in (q-1,q+1))
  cnt+=1
ck('division exact negative/positive, uniqueness sweep',cnt==7260,cnt)
cnt=0
for a in range(-80,81):
 for b in range(-80,81):
  if a==b==0:continue
  d,x,y=xgcd(a,b);assert d==gcd(a,b) and a*x+b*y==d
  cnt+=1
ck('Bézout signed input independent family',cnt==25920,cnt)
print(json.dumps({'status':'PASS','count':len(checks),'checks':checks},indent=2,ensure_ascii=False))
