from pathlib import Path
import os,json,sys
ROOT=Path(__file__).resolve().parents[3]
os.environ.setdefault('INTELLECTA_REPO',str(ROOT))
os.environ.setdefault('INTELLECTA_FONT_DIR',str(ROOT/'build/fuentes'))
sys.path.insert(0,str(Path(__file__).parent))
sys.path.insert(0,str(ROOT))
from visual import art,compose
p=Path(__file__).parent
s=json.loads((p/'storyboard.json').read_text())
def frame(i,u=1):
 r=s['scenes'][i-1]
 # Highlight progression only where it doesn't misstate selected ID/percent.
 # Final art identical to approved source, all probabilities proportional at all times.
 phase=1 if i in (3,5) else u
 return compose(art(r['visual'],phase),s['title'],r,i,len(s['scenes']),s['episode'],u)
