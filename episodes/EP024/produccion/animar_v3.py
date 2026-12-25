"""Lean: flujo de prueba, énfasis en código y controles negativos."""
from pathlib import Path
import sys,json,hashlib
from PIL import ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import render_v3
from src.produccion.revision_didactica import compose

def frame(i,u=1):
 im=render_v3.frame(i,u)
 if i in (3,5) and 0<u<1:
  d=ImageDraw.Draw(im)
  # Follow actual code structure: declaration, proposition, tactic;
  # in the negative example highlight the failed decision then rejection.
  if i==3:
   boxes=[(352,665,666,711),(390,713,635,756),(461,758,562,800)]
   box=boxes[min(2,int(u*3))]
   d.rounded_rectangle(box,9,outline='#ffc66a',width=4)
  else:
   boxes=[(310,660,710,706),(451,709,573,752),(357,958,655,1057)]
   box=boxes[min(2,int(u*3))]
   d.rounded_rectangle(box,9,outline='#f5f2e9',width=4)
 return im
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);q=json.loads((HERE/'QA_RENDER_v3.json').read_text());rows=[]
 for i,f in enumerate(q['frames'],1):
  p=out/f['file'];frame(i,1).save(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],i
  imgs=[frame(i,x) for x in (.18,.45,.70)]
  for j,im in enumerate(imgs):im.save(out/f'anim_{i:02}_{j}.png')
  a,b,c=[x.crop((65,489,958,1325)) for x in imgs];changed=ImageChops.difference(a,b).getbbox() is not None or ImageChops.difference(b,c).getbbox() is not None
  assert changed,i;rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':changed})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n');print('6/6 exact approved hashes + content motion.')
