import json
from pathlib import Path
from fractions import Fraction as F
from sympy import symbols,Function,rsolve,simplify
n=symbols('n',integer=True,nonnegative=True);a=Function('a')
assert all(7+2*k==(7+2*(k-1))+2 for k in range(1,100))
fib=[1,1]
for k in range(2,20):fib.append(fib[-1]+fib[-2])
assert fib[:6]==[1,1,2,3,5,8]
assert F(3)*F(-2,5)**4==F(48,625)
assert round(float(1000*F(102,100)**5),2)==1104.08
assert simplify(rsolve(a(n)-3*a(n-1)+2*a(n-2),a(n),{a(0):1,a(1):0})-(2-2**n))==0
assert simplify(rsolve(a(n+2)-2*a(n+1)+a(n),a(n),{a(0):11,a(1):7})-(11-4*n))==0
seq=[F(-1),F(1)]
for k in range(2,100):seq.append(-seq[-2]/4)
z=[complex(-1,-2)*(1j/2)**k for k in range(100)]
assert all(abs(z[k].real-float(seq[k]))<1e-15 for k in range(100))
assert seq[:6]==[F(-1),F(1),F(1,4),F(-1,4),F(-1,16),F(1,16)]
q={'status':'PASS','course':'Clase 4 Fundamentos de sucesiones y ecuaciones de recurrencia: aritmética, Fibonacci 1,1, clasificación, ejemplos 2,15,19,28,25, interés compuesto.','sources':['Lehman, Leighton, Meyer, Mathematics for Computer Science, MIT OCW, cap. 21 https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf#page=887','SymPy 1.14 Solvers (rsolve) https://docs.sympy.org/latest/modules/solvers/solvers.html'],'checks':['arithmetic 99 terms','Fibonacci initial conditions','exact first-order fractions','compound interest','distinct roots and initial conditions via CAS','repeated roots via CAS','100 real parts of complex solution verified against rational recurrence','first 6 terms exact']}
p=Path('output/MD13');p.mkdir(parents=True,exist_ok=True);(p/'QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
