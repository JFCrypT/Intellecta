from pathlib import Path
from orpheus import Orpheus
import json,hashlib,sys
P=Path(__file__).resolve().parent.parent
M=P/'source_assets/models'
engine=Orpheus(M/'model.gguf',M/'snac',hilos=8)
for ep,index,seed in (x.split(':') for x in sys.argv[1:]):
 index,seed=int(index),int(seed)
 text=json.loads((P/'scripts'/f'{ep}_guion.json').read_text())[index-1]
 d=P/'voz'/ep;d.mkdir(parents=True,exist_ok=True)
 p=d/f'voz_{index:02}_{seed}.wav';j=p.with_suffix('.json')
 info=engine.sintetizar(text,p,max_tokens=1350,semilla=seed,voz='male')
 info['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
 j.write_text(json.dumps(info,ensure_ascii=False,indent=2))
 print('RETAKE',ep,index,seed,info['duracion_s'],flush=True)
