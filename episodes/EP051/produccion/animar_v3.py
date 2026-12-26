"""EP051: movimiento didáctico; estado final exacto a los seis PNG aprobados."""
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageChops
import math,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'build/FEM_v1.0'
@lru_cache(maxsize=6)
def source(i): return Image.open(BASE/f'EP051_v1.0_{i:02}.png').convert('RGB')
@lru_cache(maxsize=2)
def refine(n):return Image.open(ROOT/'build/EP051/frames'/f'refine_{n}.png').convert('RGB')
def prepare_refinement():
 sys.path.insert(0,str(ROOT/'scripts'))
 import preproduccion_fem as f
 topic,rows=f.DATA['EP051'];t,definition,formula,app,key=rows[-1]
 original=f.chart
 try:
  for n in (2,4):
   def chart(d,_n=8,kind='norm',*args,**kwargs):
    return original(d,n,kind,*args,**kwargs)
   f.chart=chart
   im,_=f.compose(f.art(key),topic,dict(title=t,definition=definition,formula=formula,application=app),6,6,'EP051',1,True)
   im.save(ROOT/'build/EP051/frames'/f'refine_{n}.png')
 finally:f.chart=original
def frame(i,u=1):
 im=source(i).copy()
 if u>=1:return im
 d=ImageDraw.Draw(im)
 amber='#ffc66a';cyan='#0ed6c2'
 # coordinates derived from approved raster, at full 1080x1920
 if i==1:
  c=min(5,int(u*6)); x=172+112*c;y=650+132*(c%3)
  d.ellipse((x-13,y-13,x+13,y+13),outline=amber,width=5)
 elif i==6 and u<.66:
  im=refine(2 if u<.33 else 4).copy()
 elif i in (2,6):
  x0,y0,w,h=196,1132,637,436
  x=u
  p=(x0+w*x,y0-h*4*x*(1-x))
  d.ellipse((p[0]-11,p[1]-11,p[0]+11,p[1]+11),outline=amber,width=5)
 elif i==3:
  boxes=[(168,578,862,764),(168,879,862,1050),(202,1063,820,1114)]
  d.rounded_rectangle(boxes[min(2,int(u*3))],12,outline=amber,width=4)
 elif i==4:
  x0,x1=220,794;y0,y1=1089,653
  x=x0+(x1-x0)*u
  d.line((x,y1,x,y0),fill='#b5c7d0',width=2)
  for yy,color in [(y1+(y0-y1)*u,cyan),(y0+(y1-y0)*u,amber)]:
   d.ellipse((x-10,yy-10,x+10,yy+10),fill=color,outline='#f5f2e9',width=2)
 elif i==5:
  boxes=[(210,682,520,724),(500,682,798,724),(377,849,642,1125)]
  d.rounded_rectangle(boxes[min(2,int(u*3))],12,outline=amber,width=5)
 return im
if __name__=='__main__':
 out=ROOT/'build/EP051/frames';out.mkdir(parents=True,exist_ok=True)
 prepare_refinement()
 m=json.loads((ROOT/'docs/APROBACION_VISUAL_FEM_20261225_v1.json').read_text())
 rows=[]
 for i,f in enumerate([x for x in m['frames'] if x['id']=='EP051'],1):
  orig=BASE/f['file'];assert hashlib.sha256(orig.read_bytes()).hexdigest()==f['sha256']
  assert ImageChops.difference(frame(i),source(i)).getbbox() is None
  a,b=frame(i,.2),frame(i,.7)
  assert ImageChops.difference(a,b).getbbox() is not None
  a.save(out/f'anim_{i:02}_a.png');b.save(out/f'anim_{i:02}_b.png')
  rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':True})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('6/6 SHA aprobados + movimiento gráfico')
