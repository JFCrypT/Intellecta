"""Diagnóstico offline, no descarga modelos, no publica ni ejecuta trabajadores."""
from pathlib import Path
import argparse, importlib.metadata as md, json, os, platform, shutil, subprocess
ROOT=Path(__file__).resolve().parents[1]

def versions(packages):
    result={}
    for name in packages:
        try: result[name]=md.version(name)
        except md.PackageNotFoundError: result[name]=None
    return result

def executable(name):
    found=shutil.which(name)
    if not found:return None
    p=subprocess.run([found,'-version' if name in ('ffmpeg','ffprobe') else '--version'],
                     capture_output=True,text=True,timeout=10)
    return {'path':found,'returncode':p.returncode,'version':(p.stdout or p.stderr).splitlines()[0]}

def diagnose(models,fonts):
    versions_base=versions(('numpy','scipy','Pillow','matplotlib'))
    voice=versions(('torch','llama-cpp-python','snac','faster-whisper','transformers'))
    font_names=(('Inter-Regular.ttf','Inter-Regular.otf','Inter_400Regular.ttf'),
                ('Inter-Bold.ttf','Inter-Bold.otf','Inter_700Bold.ttf'))
    font_ok=[next((str(fonts/n) for n in opts if (fonts/n).is_file()),None) for opts in font_names]
    media={name:executable(name) for name in ('ffmpeg','ffprobe')}
    model_paths=['model.gguf','snac/config.json','snac/pytorch_model.bin','whisper-small/model.bin']
    model_files={n:(models/n).is_file() for n in model_paths}
    return {'platform':platform.platform(),'python':platform.python_version(),
            'dependencies':versions_base,'voice_dependencies':voice,'fonts':font_ok,'media':media,
            'local_models_detected':model_files,'octave':executable('octave'),
            'visual_preflight':all(versions_base.values()) and all(font_ok),
            'voice_preflight':all(voice.values()) and all(model_files.values()),
            'publication':'NO OPERATIVA LOCALMENTE: integración externa separada',
            'notice':'Presencia no prueba compatibilidad, hash ni QA; no se generó ningún medio.'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--models',type=Path,default=ROOT/'build/voz/modelos')
    p.add_argument('--fonts',type=Path,default=Path(os.environ.get('INTELLECTA_FONT_DIR',ROOT/'build/fuentes')))
    args=p.parse_args(); print(json.dumps(diagnose(args.models,args.fonts),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
