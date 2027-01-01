"""Narrate v4, same exact model, no rate changes. Inspect ASR before assembly."""
from pathlib import Path
import json,hashlib,sys
from orpheus import Orpheus
P=Path(__file__).resolve().parent.parent;M=P/'source_assets/models'
engine=Orpheus(M/'model.gguf',M/'snac',hilos=8)
for ep in ('EP085','EP086','EP087'):
  rows=json.loads((P/'scripts'/f'{ep}_guion.json').read_text())
  d=P/'voz'/ep;d.mkdir(parents=True,exist_ok=True)
  for i,words in enumerate(rows,1):
    for seed in (42,43,47):
      p=d/f'voz_{i:02}_{seed}.wav'; j=p.with_suffix('.json')
      if p.exists() and j.exists():
        a=json.loads(j.read_text())
        if a['texto']==words and a['sha256']==hashlib.sha256(p.read_bytes()).hexdigest():break
      try:
        a=engine.sintetizar(words,p,max_tokens=1350,semilla=seed,voz='male')
        a['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();j.write_text(json.dumps(a,ensure_ascii=False,indent=2));print('SAVED',ep,i,seed,a['duracion_s'],flush=True);break
      except Exception as e: print('FAIL',ep,i,seed,repr(e),flush=True)
    else: print('HOLD',ep,i,flush=True)
