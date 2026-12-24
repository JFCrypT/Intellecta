import numpy as np
for n in (2,4,8,16,32):
 h=2/n; x=np.linspace(0,2,n+1)
 for p in range(5):
  y=x**p;ex=2**(p+1)/(p+1)
  R=h*sum(y[:-1]);T=h*(sum(y[1:-1])+(y[0]+y[-1])/2);S=h/3*(y[0]+y[-1]+4*sum(y[1:-1:2])+2*sum(y[2:-1:2]))
  if p<=1:assert abs(T-ex)<1e-12
  if p<=3:assert abs(S-ex)<1e-12
  M1=p*2**(p-1) if p else 0; M2=p*(p-1)*2**(p-2) if p>=2 else 0;M4=24 if p==4 else 0
  assert abs(R-ex)<=2*h*M1/2+1e-12
  assert abs(T-ex)<=2*h*h*M2/12+1e-12
  assert abs(S-ex)<=2*h**4*M4/180+1e-12
print('PASS: 25 casos, 75 cotas, exactitud lineal/cúbica')

# Ejemplos didácticos presentados en las cinco placas v2.0.
n=4
h=2/n
x=np.linspace(0,2,n+1)
f=x*x
exact=8/3
Rizq=h*sum(f[:-1]); Rder=h*sum(f[1:]); T=h/2*(f[0]+2*sum(f[1:-1])+f[-1])
S=h/3*(f[0]+4*f[1]+2*f[2]+4*f[3]+f[4])
np.testing.assert_allclose([Rizq,Rder,T,S],[1.75,3.75,2.75,exact],atol=1e-12)
np.testing.assert_allclose(np.abs(exact-np.array([Rizq,Rder,T,S])),[11/12,13/12,1/12,0],atol=1e-12)
h=0.25
e=1+np.linspace(0,1,5)
R=h*sum(e[:-1]); T=h/2*sum(e[:-1]+e[1:])
np.testing.assert_allclose([R,T],[1.375,1.5],atol=1e-12)
print('PASS: números y errores de las cinco placas v2.0')
