from math import isqrt,gcd,lcm
from collections import Counter
def primes(n):
 assert n>1
 out=[];p=2
 while p*p<=n:
  while n%p==0:out.append(p);n//=p
  p+=1
 if n>1:out.append(n)
 return out
def divisors(n):
 if n==0:raise ValueError('0 has infinitely many positive divisors')
 n=abs(n);return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in [i,n//i]})
def euclid(a,b):
 a,b=abs(a),abs(b);rows=[]
 while b:
  q,r=divmod(a,b);rows.append((a,b,q,r));a,b=b,r
 return a,rows
def xgcd(a,b):
 A,B=abs(a),abs(b);x0,x1,y0,y1=1,0,0,1
 while B:q,r=divmod(A,B);A,B=B,r;x0,x1=x1,x0-q*x1;y0,y1=y1,y0-q*y1
 return A,x0 if a>=0 else -x0,y0 if b>=0 else -y0
def fermat(n):
 assert n>0 and n%2
 a=isqrt(n);a+=a*a<n;rows=[]
 while True:
  b2=a*a-n;b=isqrt(b2);rows.append((a,b2,b*b==b2))
  if b*b==b2:return a-b,a+b,rows
  a+=1
def tiles(w,h):
 # No rescaling or rotation: exact Euclidean quotient partitions in the original rectangle.
 x=y=0;out=[];stages=[]
 while w and h:
  a,b=max(w,h),min(w,h);q,r=divmod(a,b);cells=[]
  if w>=h:
   for i in range(q):cells.append((x+i*b,y,b))
   x+=q*b;w=r
  else:
   for i in range(q):cells.append((x,y+i*b,b))
   y+=q*b;h=r
  out.extend(cells);stages.append({'a':a,'b':b,'q':q,'r':r,'cells':cells,'remainder':(x,y,w,h)})
 return out,stages
