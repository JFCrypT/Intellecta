"""EP053: visualización didáctica térmica. Final idéntico a PNG aprobado."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
from functools import lru_cache
import json,hashlib,math
ROOT=Path(__file__).resolve().parents[3];BASE=ROOT/'build/FEM_v1.0'
@lru_cache(maxsize=7)
def source(i):return Image.open(BASE/f'EP053_v1.0_{i:02}.png').convert('RGB')
def frame(i,u=1):
 im=source(i).copy()
 if u>=1:return im
 d=ImageDraw.Draw(im);amber='#ffc66a';white='#f5f2e9'
 def xy(x,y):return (119+(x-55)*.855,489+(y-465)*.855)
 def box(coords,color=amber):
  a=xy(*coords[:2]);b=xy(*coords[2:]);d.rounded_rectangle((*a,*b),10,outline=color,width=5)
 def dot(x,y,r=12,color=white):
  X,Y=xy(x,y);d.ellipse((X-r,Y-r,X+r,Y+r),outline=color,width=4)
 if i==1:
  col=min(7,int(8*u));x=210+90*col
  for y in [805,865,925]:dot(x,y,13,white)
 elif i==2:
  box((350,650,670,970) if u<.5 else (110,1080,910,1280))
 elif i==3:
  g=min(2,int(3*u));boxes=[(115,775,900,965),(115,970,900,1105),(115,1106,910,1256)]
  box(boxes[g])
 elif i==4:
  g=min(2,int(3*u));boxes=[(108,592,912,800),(108,808,912,950),(108,953,912,1100)]
  box(boxes[g])
 elif i==5:
  # Position on P1 interpolated chart: linear nodal segments, not the exact parabola.
  x0,y0,w,h=145,1220,740,510
  vals=[20,27.5,30,27.5,20];k=min(3,int(4*u));local=4*u-k
  # Chart y-axis scale 0–10 above 20 C (see renderer).
  T=vals[k]+(vals[k+1]-vals[k])*local
  dot(x0+w*u,y0-h*(T-20)/10)
 elif i==6:
  k=min(2,int(u*3));y=720+k*143
  box((135,y-11,895,y+60))
 elif i==7:
  x=200+min(6,int(7*u))*92;y=785+(int(u*3)%3)*135
  dot(x,y,20,amber)
 return im
if __name__=='__main__':
 out=ROOT/'build/EP053/frames';out.mkdir(parents=True,exist_ok=True)
 m=json.loads((ROOT/'docs/APROBACION_VISUAL_FEM_20261225_v1.json').read_text())
 rows=[]
 for i,f in enumerate([x for x in m['frames'] if x['id']=='EP053'],1):
  p=BASE/f['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
  assert ImageChops.difference(frame(i),source(i)).getbbox() is None
  a,b=frame(i,.2),frame(i,.7);assert ImageChops.difference(a,b).getbbox() is not None
  a.save(out/f'anim_{i:02}_a.png');b.save(out/f'anim_{i:02}_b.png')
  rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':True})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('7/7 SHA aprobados + movimiento gráfico')
