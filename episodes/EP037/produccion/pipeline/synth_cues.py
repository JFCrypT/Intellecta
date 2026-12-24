"""Generate verified Orpheus Rioplatense 1795 male speech, incremental checkpoint."""
import argparse,hashlib,json,os,time,sys
from pathlib import Path
from src.voz.orpheus import Orpheus
ROOT=Path(__file__).resolve().parent
a=argparse.ArgumentParser();a.add_argument('--first',type=int,default=1);a.add_argument('--last',type=int,default=45);a.add_argument('--threads',type=int,default=2);a=a.parse_args()
cues=json.loads((ROOT/'cues.json').read_text());out=ROOT/'voice-cues';out.mkdir(exist_ok=True)
m=ROOT/'build/voz/modelos'
# wait for explicit verified model files
deadline=time.monotonic()+900
while not (m/'model.gguf').is_file() or not (m/'snac/pytorch_model.bin').is_file():
    if time.monotonic()>deadline:raise TimeoutError('Model download incomplete')
    time.sleep(4)
engine=Orpheus(m/'model.gguf',m/'snac',hilos=a.threads)
for c in cues[a.first-1:a.last]:
    i=c['cue'];wav=out/f'voz_{i:02}.wav';met=out/f'voz_{i:02}.json'
    if wav.exists() and met.exists():
        r=json.loads(met.read_text())
        if r['texto']==c['text'] and r['sha256']==hashlib.sha256(wav.read_bytes()).hexdigest():
            print('recovered',i,flush=True);continue
    print('generating',i,c['synth'],flush=True)
    for seed in [42,123,917]:
        try:
            r=engine.sintetizar(c['synth'],wav,max_tokens=1000,semilla=seed,voz='male')
            r.update(texto=c['text'],synthesis_text=c['synth'],cue=i,scene=c['scene'],sha256=hashlib.sha256(wav.read_bytes()).hexdigest())
            met.write_text(json.dumps(r,ensure_ascii=False,indent=2));break
        except RuntimeError as e:print('retry',i,seed,str(e),flush=True)
    else:raise RuntimeError(f'cue {i} incomplete')
