"""EP025 v3.1: pirámide de Purdue, solo reemplaza escena seis.
Puede instalarse junto al renderer original o ejecutarse desde build/purdue_v31.
"""
from pathlib import Path
import sys, json, hashlib
from PIL import Image,ImageDraw,ImageChops
HERE=Path(__file__).resolve().parent
ROOT=next(p for p in [HERE,*HERE.parents] if (p/'episodes/EP025/produccion/render_v3.py').is_file())
ORIG=ROOT/'episodes/EP025/produccion';sys.path[:0]=[str(ORIG),str(ROOT)]
import render_v3 as v3
from src.produccion.revision_didactica import compose,font,BG,PANEL,GRID,WHITE,MUTED,CYAN,AMBER
PINK='#ff829b';BLUE='#72bbff';GREEN='#85de91'
EPID='EP025'; TIER=[
 (5,555,683,'Empresa / red IT','Extensión',BLUE),
 (4,690,803,'Logística y planificación','ERP',BLUE),
 (3,898,1010,'Operaciones de planta','MES',AMBER),
 (2,1017,1129,'Supervisión local','HMI / SCADA',CYAN),
 (1,1136,1248,'Control local','PLC / RTU',CYAN),
 (0,1255,1370,'Proceso físico','Sensores / actuadores',GREEN)]
CX=340;YTOP=555;YBASE=1370;HALF=282
def half(y):return HALF*(y-YTOP)/(YBASE-YTOP)
def tx(d,xy,s,n=32,col=WHITE,b=False,anchor=None):d.text(xy,s,font=font(n,b),fill=col,anchor=anchor)
def pyr(u=1):
 u=max(0,min(1,float(u)));im=Image.new('RGB',(1080,1920),BG);d=ImageDraw.Draw(im)
 tx(d,(510,480),'Modelo jerárquico funcional (ejemplo extendido)',30,MUTED,False,'mt')
 focus=min(6,int(u*7)) if u<1 else -1
 for j,(level,ya,yb,label,detail,color) in enumerate(TIER):
  coords=[(CX-half(ya),ya),(CX+half(ya),ya),(CX+half(yb),yb),(CX-half(yb),yb)]
  d.polygon(coords,fill=PANEL)
  d.line(coords+[coords[0]],fill=color,width=6 if (j if j<2 else j+1)==focus else 3,joint='curve')
  yc=round((ya+yb)/2+ (25 if level==5 else 0))
  tx(d,(CX,yc),str(level),36 if level==5 else 45,color,True,'mm')
  # horizontal callouts, no overlap with the triangular tiers.
  d.line([(CX+half(yc)+10,yc),(625,yc)],fill=color,width=3)
  if level==4:
   tx(d,(638,yc-43),'Logística y',32,WHITE,True,'lt')
   tx(d,(638,yc-8),'planificación',32,WHITE,True,'lt')
   tx(d,(638,yc+28),detail,29,MUTED,False,'lt')
  else:
   n=32
   while font(n,True).getlength(label)>315:n-=1
   tx(d,(638,yc-29),label,n,WHITE,True,'lt')
   tx(d,(638,yc+13),detail,29,MUTED,False,'lt')
 # Independent separator (NOT a formal Purdue level):
 yd1,yd2=815,884
 for y in [yd1,yd2]:
  for x in range(85,936,29):d.line((x,y,min(x+15,936),y),fill=PINK,width=3)
 d.rounded_rectangle((90,825,625,873),10,fill='#301f32',outline=PINK,width=4 if focus==2 else 2)
 tx(d,(357,849),'3.5: DMZ industrial',30,PINK,True,'mm')
 tx(d,(638,820),'Frontera IT/OT',31,PINK,True,'lt')
 tx(d,(638,858),'Opcional; no nivel formal',26,MUTED,False,'lt')
 tx(d,(510,1414),'Nivel 5: extensión. DMZ según riesgo.',29,MUTED,True,'mt')
 return im
def frame(i,u=1,return_report=False):
 if i!=6:return v3.frame(i,u,return_report=return_report)
 return compose(pyr(u),v3.DATA['episode_title'],v3.SCENES[i-1],i,6,EPID,u,return_report=return_report)
def main(out):
 out.mkdir(exist_ok=True,parents=True)
 old=json.loads((ORIG/'QA_RENDER_v3.json').read_text())
 rows=[]
 for i in range(1,7):
  im,layout=frame(i,1,True)
  p=out/f'EP025_v3.1_{i:02}.png';im.save(p)
  sha=hashlib.sha256(p.read_bytes()).hexdigest()
  if i<6:assert sha==old['frames'][i-1]['sha256'],(i,sha)
  else:
   assert sha!=old['frames'][5]['sha256'] and ImageChops.difference(frame(i,.4),im).crop((60,489,960,1370)).getbbox()
   orig=v3.frame(i,1)
   assert ImageChops.difference(orig,im).crop((0,0,1080,489)).getbbox() is None
   assert ImageChops.difference(orig,im).crop((0,1370,1080,1920)).getbbox() is None
  rows.append(dict(file=p.name,sha256=sha,bytes=p.stat().st_size,scene=i,title=v3.SCENES[i-1]['title'],layout=layout,content_pixel_change=True))
 (out/'QA_RENDER_v3_1.json').write_text(json.dumps(dict(episode=EPID,version='v3.1',status='pendiente_aprobacion',unchanged_sha_frames=5,only_changed_scene=6,frames=rows,no_audio=True,no_publicacion=True),ensure_ascii=False,indent=2)+'\n')
 frame(6,1).save(out/'EP025_Purdue_v3.1.pdf',resolution=144)
 print('5/5 escenas previas exactas; escena 6 cambia solamente panel visual; animación PASS')
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
