import json,hashlib,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
orig=json.loads((root/'cues_original.json').read_text());ret=json.loads((root/'retake_selected.json').read_text())
om=json.loads((root/'qa_voice_medium.json').read_text());rm=json.loads((root/'qa_retake_medium.json').read_text());rs=json.loads((root/'qa_retake_small.json').read_text())
selected={1,3,7,8,9,10,11,12,15,16,17,21,24}
out=root/'selected-voice';out.mkdir(exist_ok=True)
cues=[];qa={}
for i,cue in enumerate(orig,1):
 d=root/('retakes' if i in selected else 'voice-cues');m=d/f'voz_{i:02}.json';p=d/f'voz_{i:02}.wav';meta=json.loads(m.read_text())
 sha=hashlib.sha256(p.read_bytes()).hexdigest();assert sha==meta['sha256'];c=ret[i-1] if i in selected else cue;assert meta['texto']==c['text']
 # choose verified ASR that matches this selected audio
 options=[r.get(str(i)) for r in ([rm,rs] if i in selected else [om])]
 v=next((x for x in (options[::-1] if i==21 else options) if x and x['sha256']==sha),None);assert v,(i,sha)
 shutil.copy2(m,out/m.name);shutil.copy2(p,out/p.name);cues.append(c);qa[str(i)]=v
(root/'selected_cues_final.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2))
(root/'qa_selected.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
print('selected',len(cues),'durations',sum(json.loads(p.read_text())['duracion_s'] for p in out.glob('*.json')))
