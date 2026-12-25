"""EP042: animación de flujo sin cambiar los fotogramas v3 aprobados.

Los marcadores avanzan por conexiones reales del esquema: cada modo tiene una
secuencia propia. No se modifican textos, fórmulas ni posiciones aprobadas.
Al llegar a u=1, la imagen es exactamente render_v3.frame(i,1).
"""
from pathlib import Path
import sys,math
from PIL import Image,ImageDraw
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import render_v3
from src.produccion.revision_didactica import compose

# Polilíneas en coordenadas del renderer fuente: exclusivamente rutas visibles.
# El resaltado de una ruta indica el orden del flujo, no un reloj del algoritmo.
PULSE='#f5f2e9'
def tracks(i):
    if i==1:
        return [[(510,700),(510,790)],[(510,960),(510,1050)]]
    if i==2:
        return [[(285,630),(285,780)],[(735,630),(735,780)],[(285,875),(285,1080)],[(735,875),(735,1080)]]
    if i==3:
        return [[(201,722),(229,722),(229,740),(235,740)],[(285,630),(285,700)],[(285,785),(285,840)],[(285,935),(285,1080)],[(410,1123),(510,1123),(510,740),(685,740)],[(735,630),(735,700)],[(735,785),(735,840)],[(735,935),(735,1080)]]
    if i==4 or i==5 or i==6:
        x=285;y=735
        first=[[(x,605),(x,690)],[(x,785),(x,850)],[(x-80,843),(x-68,843),(x-68,890),(x-52,890)],[(x,935),(x,1080)]]
        second=[[(y,605),(y,690)],[(y,785),(y,850)],[(y-80,843),(y-68,843),(y-68,890),(y-52,890)],[(y,935),(y,1080)]]
        if i==4:return first+[[(410,1123),(510,1123),(510,557),(615,557)]]+second
        if i==5:return first[:2]+[[(285,818),(510,818),(510,557),(615,557)]]+first[2:]+second
        # CTR: illuminate independent pairs together, unlike feedback modes.
        return [first[0],second[0],first[1],second[1],first[2],second[2],first[3],second[3]]
    if i==7:return [[(510,595),(510,655)],[(510,775),(510,835)],[(510,980),(510,1040)]]
    return []
def position(path, u):
    lengths=[math.dist(a,b) for a,b in zip(path,path[1:])]
    remaining=u*sum(lengths)
    for a,b,length in zip(path,path[1:],lengths):
        if remaining<=length:
            f=remaining/length if length else 0
            return a[0]+f*(b[0]-a[0]),a[1]+f*(b[1]-a[1])
        remaining-=length
    return path[-1]

def frame(i,u=1):
    if u>=1 or u<=0:return render_v3.frame(i,u)
    raw=render_v3.original.frame(i,u);d=ImageDraw.Draw(raw)
    # The last 15% is static for reading and exact approval-frame matching.
    if u<.85:
        phase=u/.85
        if i in (2,6):
            pairs=tracks(i);steps=len(pairs)//2
            n=min(steps-1,int(phase*steps));f=phase*steps-n
            chosen=pairs[2*n:2*n+2]
        elif i==8:
            n=min(4,int(phase*5));y=500+n*168
            # Scan the comparison rows, without obscuring any label.
            d.rounded_rectangle((80,y-5,940,y+135),30,outline=PULSE,width=6)
            chosen=[]
        elif i==7 and phase>.82:
            # Both verification branches remain explicit; highlight them together.
            for x in (85,525):d.rounded_rectangle((x-3,1247,x+413,1398),28,outline=PULSE,width=5)
            chosen=[]
        else:
            paths=tracks(i);n=min(len(paths)-1,int(phase*len(paths)));f=phase*len(paths)-n
            chosen=[paths[n]]
        for path in chosen:
            x,y=position(path,f);d.ellipse((x-9,y-9,x+9,y+9),fill=PULSE,outline='#0ed6c2',width=3)
    return compose(raw,render_v3.DATA['episode_title'],render_v3.SCENES[i-1],i,len(render_v3.SCENES),render_v3.EPID,u)

if __name__=='__main__':
    import hashlib, json
    from PIL import ImageChops
    out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
    expected=json.loads((HERE/'QA_RENDER_v3.json').read_text())
    report=[]
    for i,q in enumerate(expected['frames'],1):
        p=out/q['file'];frame(i,1).save(p)
        assert hashlib.sha256(p.read_bytes()).hexdigest()==q['sha256'],(i,p)
        # Compare source graphic only: known legacy dot is excluded.
        a=frame(i,.15);b=frame(i,.42);c=frame(i,.70)
        for j,im in enumerate((a,b,c),1): im.save(out/f'anim_{i:02}_{j}.png')
        ar=a.crop((65,489,958,1325));br=b.crop((65,489,958,1325));cr=c.crop((65,489,958,1325))
        moving=ImageChops.difference(ar,br).getbbox() is not None or ImageChops.difference(br,cr).getbbox() is not None
        assert moving,i
        report.append({'scene':i,'approved_sha256':q['sha256'],'motion_content':moving,'flow_paths':len(tracks(i))})
    (out/'QA_ANIMACION.json').write_text(json.dumps(report,indent=2)+'\n')
    print('8/8 fotogramas aprobados exactos; 8/8 cambios explicativos del contenido.')
