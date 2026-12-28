from pathlib import Path
import os,json,sys
ROOT=Path(__file__).resolve().parents[3]
os.environ.setdefault('INTELLECTA_REPO',str(ROOT))
os.environ.setdefault('INTELLECTA_FONT_DIR',str(ROOT/'build/fuentes'))
sys.path.insert(0,str(Path(__file__).parent));sys.path.insert(0,str(ROOT))
from visual import art,compose
s=json.loads((Path(__file__).parent/'storyboard.json').read_text())
def frame(i,u=1):
 r=s['scenes'][i-1]
 return compose(art(r['visual'],u),s['title'],r,i,len(s['scenes']),s['episode'],u)
