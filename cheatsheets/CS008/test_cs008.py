"""Pruebas exhaustivas de las tablas de compuertas y universalidad."""
from pathlib import Path
from itertools import product
from PIL import Image
import generar as g

def NAND(a,b):return 1-int(bool(a and b))
def NOR(a,b):return 1-int(bool(a or b))
def test():
    expected=[(0,0,0,1,1,1),(0,1,1,1,0,0),(0,1,1,1,0,0),(1,1,0,0,0,1)]
    for (a,b),e in zip(product((0,1),repeat=2),expected):
        assert g.truth(a,b)==e
        AND,OR,XOR,NA,NO,XN=e
        assert (NA,NO,XN)==(1-AND,1-OR,1-XOR)
        assert XOR==int(a!=b) and XN==int(a==b)
        assert (AND,OR,XOR)==(int(a+b==2),int(a+b>=1),int(a+b==1))
        assert NAND(a,a)==NOR(a,a)==1-a
        assert NAND(NAND(a,b),NAND(a,b))==AND
        assert NAND(NAND(a,a),NAND(b,b))==OR
        assert NOR(NOR(a,b),NOR(a,b))==OR
        assert NOR(NOR(a,a),NOR(b,b))==AND
    for n in range(1,4):
        p=Path(__file__).parent/f"CS008_{n:02}.png"
        with Image.open(p) as im:assert im.size==(1080,1350) and im.mode=="RGB";im.verify()
    print("PASS: 24/24 resultados de compuertas, NOT y complementariedad, construcción NOT/AND/OR con cada NAND y NOR, 3 PNG.")
if __name__=="__main__":test()
