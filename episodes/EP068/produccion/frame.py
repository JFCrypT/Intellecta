from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from scripts.preproduccion_gpu import frame as _frame
def frame(i,u=1):return _frame('EP068',i,u)
