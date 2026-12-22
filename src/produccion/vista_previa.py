"""Render de revisión SIN voz. Nunca constituye un episodio aprobado."""
import argparse, importlib, subprocess
from pathlib import Path
from PIL import ImageDraw
from src.audio.musica import cortina
from src.voz.montaje import escribir_wav, SR
from src.produccion.pipeline import tema_validado
from src.produccion.temas.rc import txt

def producir(clave, salida):
    tema=tema_validado(clave); r=importlib.import_module(tema.render); salida=Path(salida);salida.mkdir(parents=True,exist_ok=True)
    wav=salida/'cortina.wav';escribir_wav(wav,cortina(round(r.DURATION*SR))*.075)
    mp4=salida/f'Intellecta_{tema.episodio}_v0.9_previsualizacion.mp4'
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{r.W}x{r.H}','-r','15','-i','-','-i',str(wav),'-vf','fps=30','-c:v','libx264','-preset','ultrafast','-crf','22','-pix_fmt','yuv420p','-threads','3','-c:a','aac','-ar','48000','-b:a','128k','-movflags','+faststart','-shortest',str(mp4)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for j in range(round(r.DURATION*15)):
            im=r.frame(j/15); d=ImageDraw.Draw(im);txt(d,(540,1740),'VISTA PREVIA · SIN NARRACIÓN',26,'#9CB5C0',anchor='mm');p.stdin.write(im.tobytes())
        p.stdin.close(); assert p.wait()==0
    except BaseException:
        p.kill();p.wait();raise
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(mp4),'-f','null','-'],check=True)
    return mp4
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--tema',required=True);p.add_argument('--salida',required=True);a=p.parse_args();print(producir(a.tema,a.salida))
