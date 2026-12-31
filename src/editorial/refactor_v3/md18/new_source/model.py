from itertools import product
from collections import deque
P={'P':{'0':'P','1':'I'},'I':{'0':'I','1':'P'}}
ODD={'q0':{'B':'q0','A':'q1'},'q1':{'B':'q1','A':'q0'}}
CON={'q0':{'0':'q1','1':'q0'},'q1':{'0':'q1','1':'q2'},'q2':{'0':'q2','1':'q2'}}
EVEN2={'q0':{'A':'q3','B':'q1'},'q1':{'A':'q2','B':'q0'},'q2':{'A':'q1','B':'q3'},'q3':{'A':'q0','B':'q2'}}
NBA={'q0':{'A':{'q0'},'B':{'q0','q1'}},'q1':{'A':{'q2'},'B':set()},'q2':{'A':set(),'B':set()}}
N01={'q0':{'0':{'q0','q1'},'1':{'q0'}},'q1':{'0':set(),'1':{'q2'}},'q2':{'0':set(),'1':set()}}
INV={'q0':{'0':'q1','1':'q0'},'q1':{'0':'q1','1':'q0'}}
INVOUT={'q0':0,'q1':1};POUT={'P':0,'I':1}
def dtrace(T,start,w):
 Q=[start]
 for c in w:Q.append(T[Q[-1]][c])
 return Q
def ntrace(T,start,w):
 Q=[set(start)]
 for c in w:Q.append(set().union(*(T[q][c] for q in Q[-1])))
 return Q
def subset(T,alphabet,start):
 initial=frozenset(start);queue=deque([initial]);states=[initial];D={}
 while queue:
  s=queue.popleft();D[s]={}
  for a in alphabet:
   b=frozenset().union(*(T[q][a]for q in s));D[s][a]=b
   if b not in states:states.append(b);queue.append(b)
 return states,D
def words(alphabet,N):
 for n in range(N+1):
  for w in product(alphabet,repeat=n):yield ''.join(w)
def fmt(q):return q.replace('q0','q₀').replace('q1','q₁').replace('q2','q₂').replace('q3','q₃')
def fmtset(s):return '{'+','.join(fmt(q)for q in sorted(s))+'}' if s else'∅'
