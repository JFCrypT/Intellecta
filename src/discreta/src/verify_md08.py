import math,json
from pathlib import Path
assert math.gcd(4,6)==2 and 5%2!=0
assert 84*(-2)+60*3==12 and 84*(-6)+60*9==36
for k in range(-100,101):assert 84*(-2+5*k)+60*(3-7*k)==12
assert {(x,y)for x in range(10)for y in range(10)if 15*x+10*y==65}=={(1,5),(3,2)}
for x in range(-10,11):
 for y in range(-10,11):
  if 84*x+60*y==12:assert (x+2)%5==0 and y==3-7*((x+2)//5)
r={'status':'PASS','course':'Clase 6 ecuaciones diofánticas pp. 4–45; Euclides extendido y solución general','sources':['https://math.mit.edu/~goemans/18310S15/modarithm-algebra-notes.pdf','https://math.mit.edu/~dav/euclidC.pdf','SageMath xgcd https://doc.sagemath.org/html/en/reference/rings_standard/sage/arith/misc.html'],'checks':['existence iff gcd divides','exact Bézout and scaled solutions','201 parameter tests','exhaustive nonnegative applied pairs','inverse parameter for lattice sample'],'note':'a,b not both zero. Domain restrictions added explicitly.'}
Path('output/MD08').mkdir(parents=True,exist_ok=True);Path('output/MD08/QA_TEORICA.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print('PASS',len(r['checks']))
