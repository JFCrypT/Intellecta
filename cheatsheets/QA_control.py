"""Comprobaciones científicas reproducibles de CS003, CS004 y CS005."""
from pathlib import Path
import json, hashlib, math
import numpy as np
import scipy.signal as signal
import scipy.integrate as si
import sympy as sp
from PIL import Image
from validar_reserva import validar_reserva
root=Path(__file__).resolve().parent
# CS003: cuadratura compleja en la ROC. Todos los términos decaen con margen >=2.
cols=[]
a=0.7;w=1.25
S=3.6+1.1j
pairs=[
 ("u(t) / 1",lambda t:1,1/S),
 *[(f"t^{n}",lambda t,n=n:t**n,math.factorial(n)/S**(n+1)) for n in range(5)],
 ("exp(at)",lambda t:math.exp(a*t),1/(S-a)),
 ("t exp(at)",lambda t:t*math.exp(a*t),1/(S-a)**2),
 ("sin",lambda t:math.sin(w*t),w/(S*S+w*w)),
 ("cos",lambda t:math.cos(w*t),S/(S*S+w*w)),
 ("sinh",lambda t:math.sinh(w*t),w/(S*S-w*w)),
 ("cosh",lambda t:math.cosh(w*t),S/(S*S-w*w)),
 ("exp*sin",lambda t:math.exp(a*t)*math.sin(w*t),w/((S-a)**2+w*w)),
 ("exp*cos",lambda t:math.exp(a*t)*math.cos(w*t),(S-a)/((S-a)**2+w*w)),
]
def integ(fn,s=S):
    f=lambda t:fn(t)*np.exp(-s*t)
    return si.quad(lambda t: f(t).real,0,50,epsabs=1e-12)[0]+1j*si.quad(lambda t:f(t).imag,0,50,epsabs=1e-12)[0]
for name,f,expect in pairs:
    err=abs(integ(f)-expect)
    assert err<1e-10,(name,err)
    cols.append({"test":name,"error_abs":float(err)})
# Derivación de ejemplo de continuidad en 0: exp(-b*t), f(0-)=1, f'(0-)=-b.
b=.8; F=1/(S+b)
checks={
 "linearidad":(integ(lambda t:2*math.exp(-b*t)-3*math.sin(w*t)),2*F-3*w/(S*S+w*w)),
 "derivada":(integ(lambda t:-b*math.exp(-b*t)),S*F-1),
 "segunda_derivada":(integ(lambda t:b*b*math.exp(-b*t)),S*S*F-S+b),
 "integracion":(integ(lambda t:(1-math.exp(-b*t))/b),F/S),
 "desplazamiento_s":(integ(lambda t:math.exp((a-b)*t)),1/(S+b-a)),
}
T=.61
# Integración desde T evita retirar el salto causal de la cuadratura.
ret=si.quad(lambda t:(math.exp(-b*(t-T))*np.exp(-S*t)).real,T,50,epsabs=1e-12)[0]+1j*si.quad(lambda t:(math.exp(-b*(t-T))*np.exp(-S*t)).imag,T,50,epsabs=1e-12)[0]
checks["retardo"]=(ret,np.exp(-S*T)*F)
for k,(v,e) in checks.items():
 err=abs(v-e);assert err<1e-10,(k,err);cols.append({"test":k,"error_abs":float(err)})
cs3={"test_num":len(cols),"errores":cols,"max_error":max(x["error_abs"] for x in cols),"delta":"propiedad de muestreo: evalúa exp(-st) en t=0; la integral unilateral desde 0− incluye toda el área unitaria"}
# CS004: identidades simbólicas exactas, ambos signos.
G,G1,G2,H,R,U,V,Y=sp.symbols("G G1 G2 H R U V Y",nonzero=True)
s=sp.symbols("s")
rows=[]
def prove(name,x):
    assert sp.simplify(x)==0,(name,x)
    rows.append(name)
prove("serie",(G2*(G1*R))/R-G2*G1)
for sig in (1,-1):
    prove(f"paralelo signo {sig}",(G1*R+sig*G2*R)/R-(G1+sig*G2))
    sol=sp.solve(Y-G*(R+sig*H*Y),Y)[0]/R
    prove(f"feedback {sig}",sol-G/(1-sig*G*H))
    prove(f"sumador antes a despues signo {sig}",G*(U+sig*V)-(G*U+sig*G*V))
    prove(f"sumador despues a antes signo {sig}",(G*U+sig*V)-G*(U+sig*V/G))
prove("toma antes a despues",(G*U)/G-U);prove("toma despues a antes",G*U-G*U)
g=2/(s+1);h=sp.Rational(1,2);tf=sp.simplify(g/(1+g*h))
prove("ejemplo",tf-2/(s+2));assert tf.subs(s,0)==1;assert sp.solve(sp.denom(tf),s)==[-2]
cs4={"test_num":len(rows),"identidades":rows,"ejemplo":str(tf),"polo":-2,"ganancia_dc":1}
# CS005: comparar scipy con soluciones analíticas para parámetros representados.
def stepclosed(z,t):
 if z==1:return 1-(1+t)*np.exp(-t)
 if z==0:return 1-np.cos(t)
 if z<1:
    d=np.sqrt(1-z*z)
    return 1-np.exp(-z*t)*(np.cos(d*t)+(z/d)*np.sin(d*t))
 p1,p2=-z+np.sqrt(z*z-1),-z-np.sqrt(z*z-1)
 return 1+(p2*np.exp(p1*t)-p1*np.exp(p2*t))/(p1-p2)
t=np.linspace(0,12,601)
f1=1-np.exp(-t)
_,f1sp=signal.step(signal.TransferFunction([1],[1,1]),T=t)
assert np.max(np.abs(f1-f1sp))<1e-10
assert abs((1-math.exp(-1))-.6321205588)<1e-10
assert abs((1-math.exp(-4))-.9816843611)<1e-10
data=[]
for z in (0,.25,1,2):
 _,yn=signal.step(signal.TransferFunction([1],[1,2*z,1]),T=t)
 exact=stepclosed(z,t)
 err=float(np.max(np.abs(yn-exact)));assert err<1e-10
 poles=np.roots([1,2*z,1])
 p_theory=-z+np.array([1,-1])*np.sqrt(complex(z*z-1))
 assert np.max(np.abs(np.sort_complex(poles)-np.sort_complex(p_theory)))<1e-7
 data.append({"zeta":z,"max_error":err,"polos":[[float(v.real),float(v.imag)] for v in poles]})
z=.25;wd=math.sqrt(1-z*z);tp=math.pi/wd;mp=100*math.exp(-z*math.pi/wd)
_,ytp=signal.step(signal.TransferFunction([1],[1,2*z,1]),T=np.linspace(0,tp,1001))
assert abs((ytp[-1]-1)*100-mp)<1e-8
cs5={"primer_orden_error_max":float(np.max(np.abs(f1-f1sp))),"y_tau":1-math.exp(-1),"y_4tau":1-math.exp(-4),"segundo_orden":data,"zeta_0_25":{"omega_d":wd,"t_p":tp,"M_p_pct":mp}}
# Numerical and symbolic tests of revised examples.
s,t_sym=sp.symbols("s t",positive=True)
F=3/(s*(s+2))
assert sp.simplify(F-(sp.Rational(3,2)/s-sp.Rational(3,2)/(s+2)))==0
assert sp.limit(s*F,s,sp.oo)==0 and sp.limit(s*F,s,0)==sp.Rational(3,2)
f=sp.Rational(3,2)*(1-sp.exp(-2*t_sym))
assert sp.simplify(sp.diff(f,t_sym)+2*f-3)==0
cs3["ejemplo_edo"]="4 controles simbólicos correctos"
xi=.5; omega_n=4; wd=omega_n*np.sqrt(1-xi**2)
tp=np.pi/wd; mo=np.exp(-np.pi*xi/np.sqrt(1-xi**2))
assert abs(wd-3.464101615)<1e-9 and abs(tp-.906899682)<1e-9
assert abs(mo-.163033535)<1e-9
assert abs(-np.log(mo)/np.sqrt(np.pi**2+np.log(mo)**2)-xi)<1e-12
assert abs(4/(xi*omega_n)-2)<1e-12 and abs(4.6/(xi*omega_n)-2.3)<1e-12
cs5["ejemplo_revisado"]={"omega_d":wd,"t_p":tp,"MO":mo,"aproximaciones_ts":[2,2.3]}
# Content verification is read-only and derives counts from current index.
for item in validar_reserva(root,["CS003","CS004","CS005"]):
   cs=item["id"]
   record={"CS003":cs3,"CS004":cs4,"CS005":cs5}[cs]
   print(cs,"PASS",len(item["archivos"]),"PNGs",json.dumps(record,ensure_ascii=False))
print("Todos los controles matemáticos e integridad pasaron; no se reescribieron QA ni manifiestos.")
