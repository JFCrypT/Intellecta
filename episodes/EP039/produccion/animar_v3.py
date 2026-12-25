"""Animación con gráficos del modelo; preserva exactamente la vista v3."""
from pathlib import Path
import sys,math
from PIL import ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import render_v3
from src.produccion.revision_didactica import compose
def point(a,b,t):return a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
def pulse(d,a,b,t):
 x,y=point(a,b,t);d.ellipse((x-9,y-9,x+9,y+9),fill='#f5f2e9',outline='#0ed6c2',width=3)
def frame(i,u=1):
 if u>=1 or u<=0:return render_v3.frame(i,u)
 raw=render_v3.original.frame(i,u);d=ImageDraw.Draw(raw)
 # In FFT, actually follow the split and recombination rather than footer dot.
 if i==5 and u<.85:
  phase=u/.85
  if phase<.4:
   for b in [(285,680),(735,680)]:pulse(d,(510,600),b,phase/.4)
  elif phase<.75:
   for x in [285,735]:
    for b in [(x-110,905),(x+110,905)]:pulse(d,(x,810),b,(phase-.4)/.35)
  else:d.rounded_rectangle((80,1165,940,1335),28,outline='#f5f2e9',width=5)
 if i==1 and .6<u<.85:
  # Link waveform to frequency result; highlight only the actual modeled peaks.
  for k,a in [(8,1),(24,.5)]:
   x=150+k/40*(880-150);y=1060+310-a*235
   d.ellipse((x-14,y-14,x+14,y+14),outline='#f5f2e9',width=5)
 return compose(raw,render_v3.DATA['episode_title'],render_v3.SCENES[i-1],i,len(render_v3.SCENES),render_v3.EPID,u)
if __name__=='__main__':
 import json,hashlib
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);q=json.loads((HERE/'QA_RENDER_v3.json').read_text());rows=[]
 for i,f in enumerate(q['frames'],1):
  p=out/f['file'];frame(i,1).save(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
  imgs=[frame(i,x) for x in (.18,.45,.70)]
  for j,im in enumerate(imgs):im.save(out/f'anim_{i:02}_{j}.png')
  a,b,c=[x.crop((65,489,958,1325)) for x in imgs]
  changed=ImageChops.difference(a,b).getbbox() is not None or ImageChops.difference(b,c).getbbox() is not None
  assert changed,i
  rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':changed})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('7/7 exact approved hashes + content motion.')
