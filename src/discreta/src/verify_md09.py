import math,json,itertools
from pathlib import Path
assert all(((a+b)+c)%6==(a+(b+c))%6 for a,b,c in itertools.product(range(6),repeat=3))
assert all((a+(-a%6))%6==0 for a in range(6))
assert 2*3%6==0 and all(any(a*b%5==1 for b in range(1,5))for a in range(1,5))
assert 17%7==3 and (5+4)%7==2 and 3*5%7==1
assert [x for x in range(6)if 4*x%6==2]==[2,5] and not [x for x in range(6)if 4*x%6==1]
assert [x for x in range(15)if x%3==2 and x%5==3]==[8] and (2*5*2+3*3*2)%15==8
assert not any(x%2==0 and x%4==1 for x in range(4))
assert len({pow(2,k,11)for k in range(10)})==10 and pow(2,10,11)==1 and pow(2,5,11)==10 and pow(2,2,11)==4
r={'status':'PASS','course':'Clase 7 aritmética modular pp. 4–69, estructuras y congruencias','sources':['MIT Goemans https://math.mit.edu/~goemans/18310S15/modarithm-algebra-notes.pdf','MIT 18.310 coding for secrecy https://math.mit.edu/~djk/18.310/Lecture-Notes/coding_for_secrecy_2007','MIT Mathematics for CS sections 9.6–9.9','SageMath arithmetic functions https://doc.sagemath.org/html/en/reference/rings_standard/sage/arith/misc.html'],'checks':['216 associative sums mod6','inverse additive all mod6','zero divisors mod6 and all units mod5','congruence and inverse mod7','linear solutions explicit','CRT direct exhaustive and formula','noncoprime inconsistent example','generator test Z11* order10'],'note':'Distinguish congruence on integers from equality in quotient. Ring need not be field; n≥2.'}
Path('output/MD09').mkdir(parents=True,exist_ok=True);Path('output/MD09/QA_TEORICA.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print('PASS',len(r['checks']))
