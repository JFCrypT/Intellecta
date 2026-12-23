import argparse,hashlib,json
from pathlib import Path
from src.voz.orpheus import Orpheus
p=argparse.ArgumentParser();p.add_argument('cue',type=int);p.add_argument('text');p.add_argument('--seed',type=int,default=123);p.add_argument('--threads',type=int,default=2);a=p.parse_args()
c=json.loads(Path('cues.json').read_text())[a.cue-1]
out=Path('retakes');out.mkdir(exist_ok=True);m=Path('build/voz/modelos');engine=Orpheus(m/'model.gguf',m/'snac',hilos=a.threads)
target=out/f'voz_{a.cue:02}_{a.seed}.wav';r=engine.sintetizar(a.text,target,max_tokens=1000,semilla=a.seed,voz='male')
r.update(texto=c['text'],synthesis_text=a.text,cue=a.cue,scene=c['scene'],sha256=hashlib.sha256(target.read_bytes()).hexdigest())
target.with_suffix('.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
