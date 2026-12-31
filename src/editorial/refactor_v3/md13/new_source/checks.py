from model import *
from pathlib import Path
import json,math
from fractions import Fraction as F
checks={}
def check(k,b):
 assert b,k
 checks[k]='PASS'
check('aritmética de ejemplo 4',ARITH==[7,9,11,13,15,17])
check('Fibonacci ejemplo 5',FIB==[1,1,2,3,5,8,13,21])
check('Fibonacci otros datos',fib(1,0)==[1,0,1,1,2,3,5,8] and fib(1,-1)==[1,-1,0,-1,-1,-2,-3,-5])
check('ejemplo 2',DEC==recur([1],lambda a,n:a[-1]/2,7))
check('ejemplo 15',ALT==recur([3],lambda a,n:-F(2,5)*a[-1],7) and ALT[4]==F(48,625))
check('ejemplo 13',CAPITAL==recur([1000],lambda a,n:F(51,50)*a[-1],6) and round(float(CAPITAL[-1]),2)==1104.08)
check('ejemplo 19',DIST==recur([1,0],lambda a,n:3*a[-1]-2*a[-2],6))
check('ejemplo 28',DOUBLE==recur([11,7],lambda a,n:2*a[-1]-a[-2],6))
check('ejemplo 25',COMPLEX[:8]==[-1,1,F(1,4),-F(1,4),-F(1,16),F(1,16),F(1,64),-F(1,64)])
for k in range(60):
 mode=(F(1,2)**k)*([-1,2,1,-2][k%4])
 check('solución compleja n='+str(k),mode == recur([-1,1],lambda a,n:-a[-2]/4,60)[k])
check('texto de ejemplo 10 inconsistente; lista corresponde a resta',recur([0,1],lambda a,n:a[-1]-a[-2],8)==[0,1,1,0,-1,-1,0,1])
n=0
for c0 in range(-4,5):
 for c in range(-4,5):
  for i,v in enumerate(recur([c0],lambda a,n:c*a[-1],14)):
   assert v==(c0*c**i if i else c0);n+=1
check('primer orden '+str(n)+' verificaciones',True)
n=0
for r in range(-4,5):
 if r==0:continue
 for s in range(-4,5):
  if s==0:continue
  for A in range(-2,3):
   for B in range(-2,3):
    vals=[(A+B*i)*r**i if r==s else A*r**i+B*s**i for i in range(12)]
    assert vals==recur(vals[:2],lambda a,n:(r+s)*a[-1]-r*s*a[-2],12);n+=12
check('segundo orden '+str(n)+' verificaciones',True)
Path(__file__).parent.parent.joinpath('QA_checks.json').write_text(json.dumps(checks,indent=2,ensure_ascii=False))
print(len(checks),'PASS')
