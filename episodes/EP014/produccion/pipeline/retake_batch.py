import hashlib,json,sys
from pathlib import Path
from src.voz.orpheus import Orpheus
cues=json.loads(Path('cues.json').read_text())
out=Path('retakes');out.mkdir(exist_ok=True);m=Path('build/voz/modelos');engine=Orpheus(m/'model.gguf',m/'snac',hilos=2)
variants={12:'¿Para impedir toda singularidad?',29:'En esta imagen, el fluido gira en espiral.',30:'Se dirige hacia el eje y se estira axialmente.'}
for i,text in variants.items():
 c=cues[i-1];seed=123;target=out/f'voz_{i:02}_{seed}.wav'
 if target.with_suffix('.json').exists():continue
 print('retake',i,flush=True)
 r=engine.sintetizar(text,target,max_tokens=850,semilla=seed,voz='male')
 r.update(texto=text,synthesis_text=text,cue=i,scene=c['scene'],sha256=hashlib.sha256(target.read_bytes()).hexdigest(),original=c['text'])
 target.with_suffix('.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
