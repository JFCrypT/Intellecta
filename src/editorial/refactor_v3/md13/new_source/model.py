from fractions import Fraction as F
def recur(init,rule,N):
 a=list(map(F,init))
 while len(a)<N:a.append(rule(a,len(a)))
 return a
def fib(a,b,N=8):return recur([a,b],lambda a,n:a[-1]+a[-2],N)
ARITH=[7+2*n for n in range(6)]
FIB=fib(1,1)
DEC=[F(1,2)**n for n in range(7)]
ALT=[3*F(-2,5)**n for n in range(7)]
DIST=[2-2**n for n in range(6)]
DOUBLE=[11-4*n for n in range(6)]
COMPLEX=recur([-1,1],lambda a,n:-a[-2]/4,10)
CAPITAL=[1000*F(51,50)**n for n in range(6)]
def fmt(x):return str(x).replace('-','−')
