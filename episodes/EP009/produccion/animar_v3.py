"""PWM: trazado temporal de pulsos y señal RC; flujo del temporizador y comparación de magnitudes."""
from pathlib import Path
import sys,json,hashlib
from PIL import ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import render_v3
from src.produccion.revision_didactica import compose

def frame(i,u=1):
 if u>=1 or u<=0:return render_v3.frame(i,u)
 raw=render_v3.original.frame(i,u);d=ImageDraw.Draw(raw)
 if i==4 and u<.92:
  p=u/.92
  if p<.45:
   y=670+(735-670)*p/.45;d.ellipse((500,y-10,520,y+10),fill='#f5f2e9')
   d.rounded_rectangle((85,530,935,665),26,outline='#f5f2e9',width=5)
  else:
   y=885+(950-885)*(p-.45)/.55;d.ellipse((500,y-10,520,y+10),fill='#f5f2e9')
   d.rounded_rectangle((85,745,935,880),26,outline='#f5f2e9',width=5)
 elif i==6 and u<.92:
  j=min(2,int(u/.92*3));a=[530,750,970][j];d.rounded_rectangle((85,a,935,a+155),26,outline='#f5f2e9',width=7)
 return compose(raw,render_v3.DATA['episode_title'],render_v3.SCENES[i-1],i,len(render_v3.SCENES),render_v3.EPID,u)
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);q=json.loads((HERE/'QA_RENDER_v3.json').read_text());rows=[]
 for i,f in enumerate(q['frames'],1):
  p=out/f['file'];frame(i,1).save(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],i
  imgs=[frame(i,x) for x in (.18,.45,.70)]
  for j,im in enumerate(imgs):im.save(out/f'anim_{i:02}_{j}.png')
  a,b,c=[x.crop((65,489,958,1325)) for x in imgs];changed=ImageChops.difference(a,b).getbbox() is not None or ImageChops.difference(b,c).getbbox() is not None
  assert changed,i;rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':changed})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n');print('6/6 exact approved hashes + content motion.')
