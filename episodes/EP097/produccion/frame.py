from pathlib import Path
from functools import lru_cache
import os,json,sys
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[3]
os.environ.setdefault('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter')
sys.path.insert(0,str(ROOT))
from src.produccion.revision_didactica import BG
p=Path(__file__).parent
s=json.loads((p/'storyboard.json').read_text())
m=json.loads((p/'QA_RENDER_v1_1.json').read_text())
@lru_cache(maxsize=6)
def approved(i):
 return Image.open(ROOT/'build'/s['episode']/'frames'/m['frames'][i-1]['file']).convert('RGB')
def frame(i,u=1):
 im=approved(i).copy()
 if u>=1:return im
 # Progressive construction of approved visual (not a claim of actual measurements).
 d=ImageDraw.Draw(im);kind=s['scenes'][i-1]['kind']
 lo,hi=67,953;top,bottom=489,1370
 u=max(0,min(float(u),1));r=min(1,.15+u*1.1)
 if kind in ('complex','polar','euler','sum','iq','rotate','ellipse','beats','envelope','mapping','ask','fsk','psk','qpsk','qam','noise','distance','berplot'):
  x=int(lo+(hi-lo)*r)
  if x<hi:d.rectangle((x,top,hi,bottom),fill=BG)
 else:
  y=int(top+(bottom-top)*r)
  if y<bottom:d.rectangle((lo,y,hi,bottom),fill=BG)
 return im
