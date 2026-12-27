"""EP027 v3.1: corrección exclusiva de distinción normativa en escena 4."""
from pathlib import Path
import sys,json,hashlib
from PIL import ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent
ROOT=next(p for p in [HERE,*HERE.parents] if (p/'episodes/EP027/produccion/render_v3.py').is_file())
ORIG=ROOT/'episodes/EP027/produccion'
sys.path[:0]=[str(ORIG),str(ROOT)]
import render_v3 as v3
from src.produccion.revision_didactica import compose
EPID='EP027'
def frame(i,u=1,return_report=False):
 if i!=4:return v3.frame(i,u,return_report=return_report)
 orig=v3.original;im=orig.frame(i,u);d=ImageDraw.Draw(im)
 # Third node of original diagram: attributes and properties are distinct.
 d.rectangle((151,1121,869,1319),fill=orig.BG)
 orig.box(d,155,1125,710,190,'Atributos y propiedades',orig.GREEN,int(float(u)*3)%3==2)
 orig.tx(d,(568,1225),'Atributos: valor, tipo de dato',29,orig.WHITE,False,'mt')
 orig.tx(d,(568,1265),'Propiedad: unidad',29,orig.WHITE,False,'mt')
 return compose(im,v3.DATA['episode_title'],v3.SCENES[3],i,6,EPID,u,return_report=return_report)
def main(out):
 out.mkdir(exist_ok=True,parents=True);old=json.loads((ORIG/'QA_RENDER_v3.json').read_text());rows=[]
 for i in range(1,7):
  im,layout=frame(i,1,True);p=out/f'EP027_v3.1_{i:02}.png';im.save(p);sha=hashlib.sha256(p.read_bytes()).hexdigest()
  assert (sha==old['frames'][i-1]['sha256'])==(i!=4),(i,sha)
  if i==4:
   prior=v3.frame(i,1)
   diff=ImageChops.difference(prior,im);print('bbox',diff.getbbox())
   assert diff.crop((0,0,1080,489)).getbbox() is None and diff.crop((0,1370,1080,1920)).getbbox() is None
   assert ImageChops.difference(frame(i,.4),im).crop((60,489,960,1370)).getbbox()
  rows.append(dict(file=p.name,sha256=sha,bytes=p.stat().st_size,scene=i,title=v3.SCENES[i-1]['title'],layout=layout,content_pixel_change=True))
 (out/'QA_RENDER_v3_1.json').write_text(json.dumps(dict(episode=EPID,version='v3.1',status='pendiente_aprobacion',unchanged_sha_frames=5,only_changed_scene=4,frames=rows,no_audio=True,no_publicacion=True),ensure_ascii=False,indent=2)+'\n')
 frame(4,1).save(out/'EP027_OPC_UA_v3.1.pdf',resolution=144)
 print('5/5 otras escenas SHA exactas; solo nodo de escena 4; animación PASS')
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
