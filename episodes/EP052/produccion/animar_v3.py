"""Movimiento de los elementos y sus resultados; cierre exacto a fotograma aprobado."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
from functools import lru_cache
import json,hashlib,math
ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'build/FEM_v1.0'
@lru_cache(maxsize=6)
def source(i):return Image.open(BASE/f'EP052_v1.0_{i:02}.png').convert('RGB')
def frame(i,u=1):
 im=source(i).copy()
 if u>=1:return im
 d=ImageDraw.Draw(im)
 col='#ffc66a'
 # Map the original FEM panel (55,465)-(970,1495) to the approved compositor.
 def xy(x,y):return (119+(x-55)*.855,489+(y-465)*.855)
 def box(coords,color=col):
  a=xy(*coords[:2]);b=xy(*coords[2:]);d.rounded_rectangle((*a,*b),10,outline=color,width=5)
 def dot(x,y,color=col):
  X,Y=xy(x,y);d.ellipse((X-12,Y-12,X+12,Y+12),outline=color,width=5)
 if i==1:
  box((145,735,510,905) if u<.5 else (510,775,875,865))
 elif i==2:
  box((180,1080,840,1170) if u<.5 else (180,1175,840,1265))
 elif i==3:
  # Two element contributions, highlighting shared middle row/cell.
  box((285,650,585,950) if u<.5 else (435,800,735,1100))
 elif i==4:
  x=155+710*u; y=1270-92*min(1,u*2)-183*max(0,u*2-1);dot(x,y)
 elif i==5:
  box((155,985,510,1210) if u<.5 else (510,760,865,1210),'#f5f2e9')
  # A moving marker up each constant-stress plateau ties the plot to the two elements.
  if u<.5: dot(330,1210-225*(u*2),'#f5f2e9')
  else: dot(690,1210-450*((u-.5)*2),'#f5f2e9')
 elif i==6:
  box((75,760,145,840) if u<.5 else (875,760,945,840))
 return im
if __name__=='__main__':
 out=ROOT/'build/EP052/frames';out.mkdir(parents=True,exist_ok=True)
 m=json.loads((ROOT/'docs/APROBACION_VISUAL_FEM_20261225_v1.json').read_text())
 rows=[]
 for i,f in enumerate([x for x in m['frames'] if x['id']=='EP052'],1):
  p=BASE/f['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
  assert ImageChops.difference(frame(i),source(i)).getbbox() is None
  a,b=frame(i,.2),frame(i,.7);assert ImageChops.difference(a,b).getbbox() is not None
  a.save(out/f'anim_{i:02}_a.png');b.save(out/f'anim_{i:02}_b.png')
  rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':True})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('6/6 SHA aprobados + movimiento gráfico')
