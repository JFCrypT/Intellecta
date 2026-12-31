import math,sympy as sp,json
from pathlib import Path
assert sp.factorint(84)=={2:2,3:1,7:1} and sp.factorint(60)=={2:2,3:1,5:1}
assert math.gcd(84,60)==12 and math.lcm(84,60)==420 and 12*420==84*60
assert 6*6-1*1==35==5*7
a,b=84,60;rows=[]
while b:q,r=divmod(a,b);rows.append((a,b,q,r));assert math.gcd(a,b)==math.gcd(b,r);a,b=b,r
assert rows==[(84,60,1,24),(60,24,2,12),(24,12,2,0)]
assert sp.isprime(7) and not sp.isprime(6) and not sp.isprime(1)
r={'status':'PASS','course':'Clase 5 aritmética entera, pp.4–61','sources':['David Vogan, Beginning number theory https://math.mit.edu/~dav/euclidC.pdf','Michel Goemans, Modular Arithmetic and Elementary Algebra https://math.mit.edu/~goemans/18310S15/modarithm-algebra-notes.pdf','Lehman et al. Mathematics for CS §9.1–9.2, MIT OCW 6.1200J','https://doc.sagemath.org/html/en/reference/rings_standard/sage/arith/misc.html'],'checks':['Factorization sympy 84 and 60','gcd12/lcm420 product5040','Fermat 35','Euclid exact rows with invariant','primality 7,6,1'],'note':'Division Euclidean takes b positive, gcd generalized with absolute values. Fermat not efficient universally; RSA examples small insecure.'}
Path('output/MD07').mkdir(parents=True,exist_ok=True);Path('output/MD07/QA_TEORICA.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print('PASS',len(r['checks']))
