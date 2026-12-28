from pathlib import Path
import os,json,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
os.environ.setdefault('INTELLECTA_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter')
sys.path.insert(0,str(HERE));sys.path.insert(0,str(ROOT))
from visual import art,compose,BG
s=json.loads((HERE/'storyboard.json').read_text())
def frame(i,u=1):
 r=s['scenes'][i-1];img=art(r['diagram'])
 # Progressive disclosure of the approved geometry; different spatial axes for comparisons.
 # Complete panel by 72% of each scene; hold readable final geometry for remaining narration.
 u=max(0.,min(1.,float(u)));q=min(1.,.20+u/0.72*.80)
 if q<1:
  layer=Image.new('RGB',img.size,BG)
  x1,y1,x2,y2=55,465,970,1495
  if r['diagram'] in {'variant','coupon','doping','compare','node','fit','measure','dims','orient','wafer'}:
   x1b=round(x1+(x2-x1)*q)
   rect=(x1,y1,x1b,y2)
  else:
   y1b=round(y1+(y2-y1)*q)
   rect=(x1,y1,x2,y1b)
  layer.paste(img.crop(rect),(rect[0],rect[1]))
  img=layer
 return compose(img,s['title'],r,i,len(s['scenes']),s['episode'],u)
