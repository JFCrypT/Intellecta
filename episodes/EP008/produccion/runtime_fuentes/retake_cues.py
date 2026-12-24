import argparse,json,hashlib,shutil,pathlib
from src.voz.orpheus import Orpheus
root=pathlib.Path(__file__).parent;out=root/'voice-cues';p=argparse.ArgumentParser();p.add_argument('ids',nargs='+',type=int);p.add_argument('--seed',type=int,default=123);p.add_argument('--threads',type=int,default=2);a=p.parse_args()
cues=json.loads((root/'cues_selected.json').read_text())
rfile=root/'retake_text.json';replacement=json.loads(rfile.read_text()) if rfile.exists() else {}
engine=Orpheus(root/'modelos/model.gguf',root/'modelos/snac',hilos=a.threads)
for i in a.ids:
    t=replacement.get(str(i),cues[i-1]['text'])
    d=out/'retakes'/f'cue_{i:02}_seed{a.seed}';d.mkdir(parents=True,exist_ok=True)
    target=d/f'voz_{i:02}.wav';meta=d/f'voz_{i:02}.json'
    if meta.is_file() and target.is_file() and json.loads(meta.read_text()).get('sha256')==hashlib.sha256(target.read_bytes()).hexdigest():continue
    print('retake',i,t,flush=True)
    r=engine.sintetizar(t,target,max_tokens=800,semilla=a.seed,voz='male')
    r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest();r['cue']=i
    meta.write_text(json.dumps(r,ensure_ascii=False,indent=2))
