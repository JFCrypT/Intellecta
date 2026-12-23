"""EP037: conteos reproducibles; no tiempos medidos."""
import math,itertools,json
import numpy as np

def insertion(a):
 a=list(a);c=0
 for i in range(1,len(a)):
  x=a[i];j=i-1
  while j>=0:
   c+=1
   if a[j]<=x:break
   a[j+1]=a[j];j-=1
  a[j+1]=x
 return a,c

def merge_sort(a):
 if len(a)<=1:return list(a),0
 l,c1=merge_sort(a[:len(a)//2]);r,c2=merge_sort(a[len(a)//2:])
 i=j=c=0;out=[]
 while i<len(l) and j<len(r):
  c+=1
  if l[i]<=r[j]:out.append(l[i]);i+=1
  else:out.append(r[j]);j+=1
 return out+l[i:]+r[j:],c+c1+c2

def linear(a,k):
 for i,x in enumerate(a):
  if x==k:return i,i+1
 return -1,len(a)

def binary(a,k):
 lo,hi=0,len(a)-1;c=0;trail=[]
 while lo<=hi:
  m=(lo+hi)//2;c+=1;trail.append((lo,hi,m))
  if a[m]==k:return m,c,trail
  elif a[m]<k:lo=m+1
  else:hi=m-1
 return -1,c,trail

def loop2(n):return sum(1 for i in range(n) for j in range(n))
def loop3(n):return sum(1 for i in range(n) for j in range(n) for k in range(n))
LABELS=['1','log₂ n','n','n log₂ n','n²','n³','2ⁿ','n!']
def growth(n):
 return [1,math.log2(n),n,n*math.log2(n),n*n,n**3,2**n,math.factorial(n)]
def audit():
 a=list(range(1024,0,-1));s1,c1=insertion(a);s2,c2=merge_sort(a)
 assert s1==s2==sorted(a) and c1==1024*1023//2 and c2==512*10
 for n in range(1,33):
  a=list(range(n));assert [linear(a,k)[1] for k in a]==list(range(1,n+1))
  assert sum(linear(a,k)[1] for k in a)/n==(n+1)/2
  assert linear(a,-1)==(-1,n)
  assert max(binary(a,k)[1] for k in range(-1,n+1))==math.floor(math.log2(n))+1
  for k in a:assert binary(a,k)[0]==k
 for n in range(1,13):assert loop2(n)==n*n and loop3(n)==n**3
 for n in range(0,9):
  assert sum(1 for _ in itertools.product((0,1),repeat=n))==2**n
  assert sum(1 for _ in itertools.permutations(range(n)))==math.factorial(n)
 for n in range(1,10001):assert 3*n*n<=3*n*n+2*n+1<=6*n*n
 return {'sort_n':1024,'insertion_comparisons':c1,'merge_comparisons':c2,'ratio_comparisons':c1/c2,'search_sizes':32,'loop_sizes':12,'enumerated_n_0_to_8':True,'bound_points':10000,'growth_n10':growth(10),'binary_example':binary(list(range(1,17)),14)}
if __name__=='__main__': print(json.dumps(audit(),ensure_ascii=False,indent=2))
