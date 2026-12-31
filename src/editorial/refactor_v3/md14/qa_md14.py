from fractions import Fraction as F
from itertools import permutations
from math import log
import json
from sympy import symbols,simplify,sqrt
r=symbols('r');assert simplify((r-1)*(r-2)*(r-3)-(r**3-6*r*r+11*r-6))==0
a=[0]+[0]*10;b=[-1]+[0]*10;c=[-1,1]+[0]*9;w=[1]+[0]*10
for n in range(1,11):
 a[n]=2*a[n-1]+1;b[n]=5*3**n-2*b[n-1];w[n]=2*w[n-1]+2**n
 assert a[n]==2**n-1 and b[n]==3**(n+1)-4*(-2)**n and w[n]==(n+1)*2**n
 if n>=2:
  c[n]=4*c[n-1]-c[n-2]+2*n
  assert simplify(sqrt(3)/2*((2+sqrt(3))**n-(2-sqrt(3))**n)-n-1)==c[n]
vals=[96*F(28,25)**(n-1) for n in range(1,24)];assert vals[20]<1000<vals[21]
r=F(14,5);x=.2;xs=[x]
for n in range(13):
 x=float(r)*x*(1-x);xs.append(x);assert 0<=x<=1
assert abs(2-r)<1
B=F(1000);I=F(1,50);P=F(150);bal=[B];pmts=[]
while B:
 accrued=(1+I)*B;p=min(P,accrued);B=accrued-p;bal.append(B);pmts.append(p)
assert len(pmts)==8 and pmts[-1]<P
for n,bn in enumerate(bal[:-1]):assert bn==(1000-P/I)*(1+I)**n+P/I
def bubble(v):
 v=list(v);comparisons=swaps=0;steps=[]
 for i in range(len(v)-1):
  for j in range(len(v)-1,i,-1):
   comparisons+=1;u,w=v[j-1:j+1];changed=w<u
   if changed:v[j-1],v[j]=w,u;swaps+=1
   steps.append((i,j,u,w,changed,v.copy(),comparisons,swaps))
 assert v==sorted(v)
 return comparisons,swaps,steps
total=0
for k in range(1,8):
 for p in permutations(range(k)):
  assert bubble(p)[0]==k*(k-1)//2;total+=1
C,S,trace=bubble([5,2,4,1,3]);assert (C,S)==(10,7)
json.dump(dict(status='PASS',ep139=dict(ex29=a,ex30=b,ex31=c,resonance=w),ep140=dict(a21=float(vals[20]),a22=float(vals[21]),logistic=xs,fixed_point=float(1-1/r),derivative=float(2-r),loan_balances=[float(x)for x in bal],payments=[float(x)for x in pmts]),ep141=dict(exhaustive_permutations=total,trace=trace)),open('qa_md14.json','w'),indent=2)
