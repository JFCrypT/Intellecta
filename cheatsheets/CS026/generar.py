from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from scripts.preproduccion_gpu import card
from cheatsheets.style import export
def generar(out):
    for i in range(1,6):export(card(i),'CS026',i,out)
if __name__=='__main__':generar(Path(sys.argv[1]))
