"""EP036 - síntesis incremental; un WAV y metadatos hash por cue."""
import argparse, hashlib, json, os, pathlib, re, wave
from src.voz.orpheus import Orpheus
ROOT=pathlib.Path(__file__).parent
ap=argparse.ArgumentParser(); ap.add_argument('--first',type=int,default=1);ap.add_argument('--last',type=int,default=23);ap.add_argument('--threads',type=int,default=2);a=ap.parse_args()
out=ROOT/'voice-cues';out.mkdir(exist_ok=True)
cues=[' '.join(s.splitlines()[2:]).strip() for s in re.split(r'\n\s*\n',(ROOT.parent/'SRT_PROVISIONAL_v2.srt').read_text().strip())]
assert len(cues)==23 and all(cues)
model=ROOT/'build/voz/modelos'
print(f'{len(cues)} cues; range {a.first}..{a.last}, threads={a.threads}',flush=True)
engine=Orpheus(model/'model.gguf',model/'snac',hilos=a.threads)
for i in range(a.first,a.last+1):
    txt=cues[i-1];target=out/f'voz_{i:02}.wav';meta=out/f'voz_{i:02}.json'
    if target.exists() and meta.exists():
        r=json.loads(meta.read_text())
        if r.get('texto')==txt and r.get('sha256')==hashlib.sha256(target.read_bytes()).hexdigest():
            print('recovered cue',i,flush=True);continue
    print('generating cue',i,txt,flush=True)
    for seed in [42,123,917]:
        try:
            r=engine.sintetizar(txt,target,max_tokens=800,semilla=seed,voz='male')
            r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest();r['cue']=i
            meta.write_text(json.dumps(r,ensure_ascii=False,indent=2));break
        except RuntimeError as e:
            print('retry',i,seed,str(e),flush=True)
    else:raise RuntimeError(f'cue {i} incomplete')

