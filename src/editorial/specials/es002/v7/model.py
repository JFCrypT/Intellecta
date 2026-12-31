from fractions import Fraction as F
from math import prod,comb,factorial
D=365
def p_any(n,d=D):
 if n<=1:return F(0)
 if n>d:return F(1)
 return 1-prod(F(d-i,d)for i in range(n))
def p_fixed(n,d=D):
 return 0 if n<=1 else 1-F(d-1,d)**(n-1)
def pct(x,ndig=2):return f'{float(x)*100:.{ndig}f}'.replace('.',',')+'%'
# Explicit hypothetical group; only one duplicated calendar day: person 4 and 17.
EX=[5,18,41,134,64,78,91,108,122,151,165,179,194,209,223,246,134,271,285,302,318,342,365]
