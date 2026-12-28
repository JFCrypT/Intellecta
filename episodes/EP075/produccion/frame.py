from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(Path(__file__).parent))
from visual import frame as render
from visual import D,CS
def frame(i,u=1):
 return render('EP075',i,u)
