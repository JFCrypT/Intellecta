"""Animación de aproximación numérica: curvas y etapas del RK4, preserva fotogramas v3."""
from pathlib import Path
import sys, math, json,hashlib
from PIL import ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
import render_v3
from src.produccion.revision_didactica import compose

def frame(i,u=1):
 if u>=1 or u<=0:return render_v3.frame(i,u)
 raw=render_v3.original.frame(i,u);d=ImageDraw.Draw(raw)
 if i==4 and u<.92:
  j=min(4,int(5*u/.92));y=500+j*155 if j<4 else 1170;bottom=y+(125 if j<4 else 155)
  d.rounded_rectangle((85,y,935,bottom),26,outline='#f5f2e9',width=7)
  # Sequential calculation of k1, k2, k3, k4 then weighted advance.
  if j<3:d.line((510,bottom+3,510,bottom+24),fill='#f5f2e9',width=6)
 elif i==6 and u<.92:
  j=min(3,int(4*u/.92));y=520+205*j
  d.rounded_rectangle((85,y+50,495,y+165),24,outline='#f5f2e9',width=6)
  d.rounded_rectangle((525,y+50,935,y+165),24,outline='#f5f2e9',width=6)
 elif i==7 and u<.92:
  j=min(2,int(3*u/.92));a,b=[(530,690),(735,895),(995,1195)][j]
  d.rounded_rectangle((85,a,935,b),28,outline='#f5f2e9',width=7)
  # Count evaluations visually, without replacing approved text.
  if j<2:
   count=1 if j==0 else 4;progress=(u/.92*3)-j
   for k in range(count):
    if (k+1)/count<=progress+.12:
     x=510+(k-(count-1)/2)*44;d.ellipse((x-8,b-25,x+8,b-9),fill='#f5f2e9')
 return compose(raw,render_v3.DATA['episode_title'],render_v3.SCENES[i-1],i,len(render_v3.SCENES),render_v3.EPID,u)

if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);q=json.loads((HERE/'QA_RENDER_v3.json').read_text());rows=[]
 for i,f in enumerate(q['frames'],1):
  p=out/f['file'];frame(i,1).save(p);assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],i
  imgs=[frame(i,x) for x in (.18,.45,.70)]
  for j,im in enumerate(imgs):im.save(out/f'anim_{i:02}_{j}.png')
  a,b,c=[x.crop((65,489,958,1325)) for x in imgs]
  changed=ImageChops.difference(a,b).getbbox() is not None or ImageChops.difference(b,c).getbbox() is not None
  assert changed,i
  rows.append({'scene':i,'approved_sha256':f['sha256'],'content_motion':changed})
 (out/'QA_ANIMACION.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('7/7 exact approved hashes + content motion.')
