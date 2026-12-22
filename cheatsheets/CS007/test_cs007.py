"""Prueba exhaustiva de lógica, transiciones y PNG."""
from itertools import product
from pathlib import Path
from PIL import Image
import generar as g

def ld(b,a,m):
    # Propagación por contactos en serie/paralelo y bobinas de R1/R2.
    permiso=1-a
    ruta1=permiso*b
    ruta2=permiso*m
    nueva=int(bool(ruta1+ ruta2))
    return nueva,nueva

def st(b,a,m):
    llenando=(not bool(a)) and (bool(b) or bool(m))
    valvula=llenando
    return int(llenando),int(valvula)

def test():
    exp=[0,1,0,0,1,1,0,0]
    for (b,a,m),esperado in zip(product((0,1),repeat=3),exp):
        assert ld(b,a,m)==st(b,a,m)==(esperado,esperado)
        assert g.logic(b,a,m)==esperado
    # Secuencia con histéresis de memoria: arranca, mantiene, corta, mantiene cierre.
    m=0; outputs=[]
    for b,a in [(0,0),(1,0),(0,0),(0,1),(0,0),(1,0)]:
        m,q=ld(b,a,m);outputs.append(q)
    assert outputs==[0,1,1,0,0,1]
    for m in (0,1):assert ld(1,1,m)==(0,0)
    for n in range(1,4):
        p=Path(__file__).parent/f"CS007_{n:02}.png"
        with Image.open(p) as im:assert im.size==(1080,1350) and im.mode=="RGB";im.verify()
    print("PASS: 8/8 transiciones LD/ST/tabla, secuencia de 6 lecturas, prioridad del máximo en 2 incoherencias, 3 PNG.")
if __name__=="__main__":test()
