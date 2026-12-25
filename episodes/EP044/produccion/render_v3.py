"""Preproducción visual v3.0; v1/v2 se conservan en el historial."""
from pathlib import Path
import json,sys,hashlib
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(HERE))
import render as original
from src.produccion.pequena_senal import source_frame
def revised_frame(i,u=1): return source_frame(i,u,fet=False)
from src.produccion.revision_didactica import compose, scene_content_pixel_change

DATA=json.loads((HERE/'revision_didactica.json').read_text())
SCENES=DATA['scenes']
EPID=HERE.parent.name
if len(SCENES)!=len(original.SCENES):
    raise ValueError(f'{EPID}: cantidad de escenas incompatible')

def frame(i,u=1,return_report=False):
    return compose(revised_frame(i,u),DATA['episode_title'],SCENES[i-1],i,len(SCENES),EPID,u,return_report=return_report)

def main():
    out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
    records=[]
    for i in range(1,len(SCENES)+1):
        im,qa=frame(i,1,True)
        p=out/f'{EPID}_v3.0_{i:02}.png'; im.save(p)
        # Cambio de píxeles del contenido, sin decoración de progreso.
        motion=scene_content_pixel_change(revised_frame,i,EPID)
        records.append({'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'scene':i,'title':SCENES[i-1]['title'],'layout':qa,'content_pixel_change':motion})
    report={'episode':EPID,'version':'v3.0','status':'candidato_no_aprobado','frames':records,'no_audio':True,'no_publicacion':True}
    (out/'QA_RENDER_v3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
