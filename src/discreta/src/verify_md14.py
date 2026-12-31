from fractions import Fraction as F
from sympy import symbols,Function,rsolve,simplify,sqrt
from itertools import permutations
import json
from pathlib import Path
n=symbols('n',integer=True,nonnegative=True);a=Function('a');r=symbols('r')
assert simplify((r-1)*(r-2)*(r-3)-(r**3-6*r**2+11*r-6))==0
assert simplify(rsolve(a(n)-2*a(n-1)-1,a(n),{a(0):0})-(2**n-1))==0
assert simplify(rsolve(a(n)+2*a(n-1)-5*3**n,a(n),{a(0):-1})-(3**(n+1)-4*(-2)**n))==0
sol=sqrt(3)/2*((2+sqrt(3))**n-(2-sqrt(3))**n)-n-1
for k in range(2,14):assert simplify(sol.subs(n,k)-4*sol.subs(n,k-1)+sol.subs(n,k-2)-2*k)==0
assert sol.subs(n,0)==-1 and simplify(sol.subs(n,1))==1
assert [simplify(sol.subs(n,k))for k in range(5)]==[-1,1,9,41,163]
assert simplify((n+1)*2**n-2*n*2**(n-1)-2**n)==0
assert 96*F(28,25)**20<1000<96*F(28,25)**21
for R in [2.8,4]:
    x=.2
    for k in range(100):x=R*x*(1-x);assert 0<=x<=1
assert abs(2-2.8)<1
p=F(1000);I=F(1,50);P=F(150);k=0
while p>0:
    k+=1;p=(1+I)*p-P
    assert p==(1000-P/I)*(1+I)**k+P/I
assert p<=0 and k==8
def bubble(vals):
    vals=list(vals);count=0
    for i in range(len(vals)-1):
        for j in range(len(vals)-1,i,-1):
            count+=1
            if vals[j]<vals[j-1]:vals[j],vals[j-1]=vals[j-1],vals[j]
    assert vals==sorted(vals)
    return count
for k in range(1,8):
    for p in permutations(range(k)):assert bubble(p)==k*(k-1)//2
q={'status':'PASS','course':'Clase 5 Recurrencias de orden superior, no homogéneas y modelos dinámicos: ejemplos 29,30,31; red social 96 al 12%; modelo logístico; préstamo; burbuja derecho a izquierdo. Correcciones: característica rᵏ y datos a₀…aₖ₋₁; 1000 cuentas se superan en año entero 22 (no 21); resonancia de prueba; cátedra presenta errata algebraica intermedia en ejemplo 30 pero solución final correcta.','sources':['MIT OCW Mathematics for Computer Science, cap. 21 https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf#page=887','MIT OCW 8.09 Advanced Classical Mechanics, §7 logistic map https://ocw.mit.edu/courses/8-09-classical-mechanics-iii-fall-2014/d9bac33f6c60b304dc0398e99b327102_MIT8_09F14_full.pdf#page=186','NIST DADS bubble sort https://xlinux.nist.gov/dads/HTML/bubblesort.html'],'checks':['characteristic factorization','CAS example 29','CAS example 30','exact example 31 12 residuals and initial conditions','resonance','growth threshold exact fractions','logistic invariance and fixed point local stability','loan exact balance until final installment','all permutations of sizes 1–7 sorted with exact comparison count']}
p=Path('output/MD14');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
