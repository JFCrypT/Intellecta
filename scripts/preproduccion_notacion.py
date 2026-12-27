"""Revisión visual: solo glifos no soportados. Resto de contenido y guiones intactos."""
from pathlib import Path
import sys,json,hashlib
from PIL import Image,ImageDraw,ImageFont,ImageChops
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from scripts import preproduccion_cuantica as old,preproduccion_bloch as bloch
from src.produccion.revision_didactica import WHITE
ORIG_TXT=old.txt
def safe(s):
 return s.replace('⟩','>').replace('⟨','<').replace('ᵀ','^T')
def graphic_txt(d,xy,s,n=35,c=WHITE,b=False,a=None):
 if any(x in s for x in '⟩⟨ᵀ'):
  # Fuente de respaldo con símbolos de Dirac reales, solo estas etiquetas.
  f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
  d.text(xy,s,font=f,fill=c,anchor=a)
 else:ORIG_TXT(d,xy,s,n,c,b,a)
def setup():
 old.txt=graphic_txt
 for ep,(topic,rows) in old.D.items():
  old.D[ep]=(topic,[tuple(safe(v) if j in (0,1,3) else v for j,v in enumerate(row)) for row in rows])
 for i,(title,sub,panels,end) in enumerate(old.CS):
  old.CS[i]=(safe(title),safe(sub),[(safe(t),f,safe(b)) for t,f,b in panels],safe(end))
setup()
def frame(ep,i,u=1):return bloch.frame(i,u) if ep=='EP060' else old.frame(ep,i,u)
def card(i):return bloch.card(i)
def main(out=None):
 out=Path(out or Path(__file__).resolve().parent);out.mkdir(parents=True,exist_ok=True)
 records=[];imgs=[]
 for ep,n,ver in [('EP060',6,'v1.3'),('EP061',5,'v1.2'),('EP062',5,'v1.2'),('CS024',5,'v1.3')]:
  for i in range(1,n+1):
   iscs=ep=='CS024'; prev=ROOT/'build'/('bloch' if ep in ('EP060','CS024') else 'prev_bloch')/(f'{ep}_{i:02}.png' if iscs else f'{ep}_{"v1.2" if ep=="EP060" else "v1.1"}_{i:02}.png')
   im=card(i) if iscs else frame(ep,i)
   p=out/(f'{ep}_{i:02}.png' if iscs else f'{ep}_{ver}_{i:02}.png');im.save(p,optimize=True)
   oldhash=hashlib.sha256(prev.read_bytes()).hexdigest();newhash=hashlib.sha256(p.read_bytes()).hexdigest()
   diff=ImageChops.difference(Image.open(prev).convert('RGB'),im.convert('RGB')).getbbox()
   changed=oldhash!=newhash
   assert bool(diff)==changed
   records.append(dict(id=ep,scene=i,version=ver,file=p.name,sha256=newhash,previous_sha256=oldhash,bytes=p.stat().st_size,changed=changed,bbox=diff))
   if changed:imgs.append(im)
 (out/'manifest.json').write_text(json.dumps(dict(state='pendiente_aprobacion',frames=records),ensure_ascii=False,indent=2)+'\n')
 imgs[0].save(out/'Cuantica_notacion_cambios.pdf',save_all=True,append_images=imgs[1:],resolution=144)
 print([(r['id'],r['scene'],r['bbox']) for r in records if r['changed']])
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else None)
