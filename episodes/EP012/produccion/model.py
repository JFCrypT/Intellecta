"""EP012: ejemplos computables con aritmética racional y finita exacta."""
from fractions import Fraction as F
import json
from pathlib import Path
# E0: y²=x³−x; E1: y²+y=x³−x, ambos no singulares.
P=(F(0),F(0))

def on_curve(p,a3):
    if p is None:return True
    x,y=p
    return y*y+a3*y==x*x*x-x

def neg(p,a3):
    return None if p is None else (p[0],-p[1]-a3)

def add(p,q,a3):
    if p is None:return q
    if q is None:return p
    x,y=p;z,w=q
    if x==z and y+w+a3==0:return None
    m=(3*x*x-1)/(2*y+a3) if p==q else (w-y)/(z-x)
    newx=m*m-x-z
    return (newx,-(m*(newx-x)+y)-a3)

def multiples(n,a3=1):
    r=None;out=[]
    for _ in range(n):
        r=add(r,P,a3);assert on_curve(r,a3);out.append(r)
    return out

def affine_mod(p,a3):
    return [(x,y) for x in range(p) for y in range(p) if (y*y+a3*y-x*x*x+x)%p==0]

def np_mod(p,a3):
    return len(affine_mod(p,a3))+1

def a_p(p,a3):
    return p+1-np_mod(p,a3)

if __name__=="__main__":
    out=multiples(8);assert len(set(out))==8 and None not in out
    tors=[None,(F(-1),F(0)),(F(0),F(0)),(F(1),F(0))]
    assert all(on_curve(q,0) for q in tors)
    assert all(add(q,q,0) is None for q in tors)
    assert all(add(q,r,0) in tors for q in tors for r in tors)
    assert all(add(q,neg(q,1),1) is None for q in out)
    ps=[5,7,11,13,17]
    counts={str(p):{"E0":np_mod(p,0),"E1":np_mod(p,1),"a0":a_p(p,0),"a1":a_p(p,1)} for p in ps}
    assert all(abs(a_p(p,i))<=2*p**0.5 for p in ps for i in [0,1])
    # Conteo independiente por carácter cuadrático de discriminante y un punto al infinito.
    for p in ps:
        for a3 in [0,1]:
            total=1
            for x in range(p):
                delta=(a3*a3+4*(x*x*x-x))%p
                total+=1 if delta==0 else 2 if pow(delta,(p-1)//2,p)==1 else 0
            assert total==np_mod(p,a3)
    data={"examples":{"E0":{"equation":"y^2=x^3-x","lmfdb":"32.a3","rank":0,"analytic_rank":0,"torsion":4},"E1":{"equation":"y^2+y=x^3-x","lmfdb":"37.a1","rank":1,"analytic_rank":1,"generator":["0","0"]}},"multiples_E1":[[str(x),str(y)] for x,y in out],"counts":counts,
          "limits":"Las operaciones y los conteos se verificaron localmente. Los rangos y el carácter de orden infinito del generador proceden de LMFDB, no se deducen de una muestra. Las gráficas analíticas son esquemas de primer término de Taylor."}
    Path(__file__).with_name("QA_MODELO.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(data,ensure_ascii=False))
