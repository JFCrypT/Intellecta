from fractions import Fraction as F
import json,math
from pathlib import Path
from decimal import Decimal
def sums(fun,n,b=F(2)):
    assert n%2==0
    h=b/n; v=[fun(h*i) for i in range(n+1)]
    l=h*sum(v[:-1]);r=h*sum(v[1:]);t=(l+r)/2
    s=h/3*sum((1 if i in (0,n) else 4 if i%2 else 2)*w for i,w in enumerate(v))
    return l,r,t,s
def interp3(xs,ys):
    # exact three-point Lagrange polynomial and analytic integral; independent from weights
    p=[F(0)]*3
    for i,x in enumerate(xs):
        others=[z for j,z in enumerate(xs) if i!=j]
        coeff=[others[0]*others[1],-sum(others),F(1)]
        denom=(x-others[0])*(x-others[1])
        for j,c in enumerate(coeff):p[j]+=ys[i]*c/denom
    a,b=xs[0],xs[2]
    return sum(c*(b**(j+1)-a**(j+1))/(j+1) for j,c in enumerate(p))
x2=sums(lambda x:x*x,4);x4=sums(lambda x:x**4,4)
assert x2==(F(7,4),F(15,4),F(11,4),F(8,3))
assert x4[2:]==(F(113,16),F(77,12))
assert x2[2]-F(8,3)==F(1,12) and sums(lambda x:x*x,8)[2]-F(8,3)==F(1,48)
assert x4[3]-F(32,5)==F(1,60) and sums(lambda x:x**4,8)[3]-F(32,5)==F(1,960)
assert interp3([F(0),F(1,2),F(1)],[F(0),F(1,16),F(1)])==F(5,24)
assert sum(interp3([F(i,2),F(i+1,2),F(i+2,2)],[F(i,2)**4,F(i+1,2)**4,F(i+2,2)**4]) for i in [0,2])==x4[3]
# Verify quadrature exactness and error bounds over polynomial sample cases (all positive and negative coefficients).
checks=0
for j in range(4):
    for coef in range(-3,4):
        assert sums(lambda x:coef*x**j,4)[3]==F(coef*2**(j+1),j+1);checks+=1
for n in [2,4,8,16,32,64]:
    h=F(2,n)
    for power in range(1,7):
        exact=F(2**(power+1),power+1)
        l,r,t,s=sums(lambda x:x**power,n)
        M1=F(power*2**(power-1));M2=F(power*(power-1)*2**max(0,power-2));M4=F(power*(power-1)*(power-2)*(power-3)*2**max(0,power-4)) if power>=4 else F(0)
        assert abs(l-exact)<=2*h*M1/2 and abs(r-exact)<=2*h*M1/2
        assert abs(t-exact)<=2*h*h*M2/12
        assert abs(s-exact)<=2*h**4*M4/180
        checks+=4
pid=sums(lambda t:1+t,4,F(1))
assert pid[0]==F(11,8) and pid[2]==F(3,2)
assert F(1,8)*(1+F(5,4))==F(9,32)
t=[F(0),F(23,100),F(49,100),F(76,100),F(1)]
acc=sum((b-a)/2*((1+a)+(1+b)) for a,b in zip(t,t[1:]));assert acc==F(3,2)
qa={'status':'PASS','sources':['https://dlmf.nist.gov/3.5','https://openstax.org/books/calculus-volume-2/pages/3-6-numerical-integration','https://docs.arduino.cc/language-reference/en/functions/time/micros/'],'EP048':{'function':'x²','left_right_trap_simpson':list(map(str,x2)),'trap_error_h0.5':'1/12','trap_error_h0.25':'1/48'},'EP049':{'function':'x⁴','exact':'32/5','trap':'113/16','simpson':'77/12','first_pair':'5/24','error_S_h0.5':'1/60','error_S_h0.25':'1/960','lagrange_independent_integral':'PASS'},'EP050':{'function':'1+t','left':'11/8','trap':'3/2','first_trap':'9/32','ideal_t1_uI':'3 V','irregular_exact_arithmetic_to_t1':'3/2','host_harness':Path('qa_arduino.txt').read_text(),'scope':'Synthetic signal, no actuators. Real measured dt may overshoot t=1; no claim actual hardware or exact scheduling. Anti-windup limitation.'},'polynomial_bound_and_exactness_checks':checks}
Path('qa_numeric.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
print('PASS',checks,'polynomial checks and exact approved examples')
