"""IT/OT: flujo de datos, lazo de nivel y énfasis secuencial de los diagramas aprobados."""
from pathlib import Path
import sys,json,hashlib
from PIL import ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import render_v3
from src.produccion.revision_didactica import compose

def frame(i,u=1):
 return render_v3.frame(i,u)
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);q=json.loads((HERE/'QA_RENDER_v3.json').read_text());rows=[]
 for i,f in enumerate(q['frames'],1):
  p=out/f['file'];frame(i,1).save(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],i
  imgs=[frame(i,x) for x in (.18,.45,.70)]
  for j,im in enumerate(imgs):im.save(out/f'anim_{i:02}_{j}.png')
  a,b,c=[x.crop((65,489,958,1325)) for x in imgs];changed=ImageChops.difference(a,b).getbbox() is not None or ImageChops.difference(b,c).getbbox() is not None
  assert changed,i;rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':changed})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n');print('6/6 exact approved hashes + content motion.')
