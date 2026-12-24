import hashlib,json,pathlib,sys,shutil
from src.voz.orpheus import Orpheus
root=pathlib.Path(__file__).parent
cues=json.loads((root/'retake_selected.json').read_text())
engine=Orpheus(root/'modelos/model.gguf',root/'modelos/snac',hilos=2)
out=root/'retakes';out.mkdir(exist_ok=True)
for i in map(int,sys.argv[1:]):
 txt=cues[i-1]['text']; p=out/f'voz_{i:02}.wav';m=p.with_suffix('.json')
 if m.exists() and p.exists() and json.loads(m.read_text()).get('sha256')==hashlib.sha256(p.read_bytes()).hexdigest() and json.loads(m.read_text()).get('texto')==txt:continue
 print('retake',i,txt,flush=True)
 r=engine.sintetizar(txt,p,max_tokens=800,semilla=123,voz='male')
 r['sha256']=hashlib.sha256(p.read_bytes()).hexdigest();r['cue']=i
 m.write_text(json.dumps(r,ensure_ascii=False,indent=2))
