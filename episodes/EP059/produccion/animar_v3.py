from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from scripts.preproduccion_linealizacion import frame as _frame
def frame(i,u=1): return _frame("EP059",i,u)
