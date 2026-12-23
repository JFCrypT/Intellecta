from pathlib import Path
import shutil,json,hashlib,re,unicodedata
def norm(s):return re.findall(r'\w+',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
root=Path('.');d=root/'voice-cues';original=root/'originals';original.mkdir(exist_ok=True);rdir=root/'retakes';cues=json.loads((root/'cues.json').read_text());report=[]
newtexts={12:'para impedir toda singularidad?',18:'Este ejemplo de escalas ilustra una posibilidad matemática,',29:'En esta imagen, el fluido gira en espiral.',30:'Se dirige hacia el eje y se estira axialmente.',13:'En este ejemplo exacto del flujo de corte,',36:'su núcleo comprueba que la prueba corresponda al enunciado.',43:'y mantiene el problema activo mientras estudia su alcance y aceptación.',45:'es fundamental. ¿Conocían la diferencia?'}
ret=[12,18,29,30]
for i in newtexts:
 old=cues[i-1]['text'];new=newtexts[i];wav=d/f'voz_{i:02}.wav';meta=wav.with_suffix('.json')
 shutil.copy2(wav,original/wav.name);shutil.copy2(meta,original/meta.name)
 if i in ret:
  take=rdir/f'voz_{i:02}_123.wav';z=json.loads(take.with_suffix('.json').read_text())
  qa=json.loads((rdir/f'asr_voz_{i:02}_123.json').read_text())
  assert norm(qa['obs'])==norm(new),(i,qa['obs'],new)
  assert z['sha256']==hashlib.sha256(take.read_bytes()).hexdigest()
  shutil.copy2(take,wav)
 else:
  z=json.loads(meta.read_text())
 z['texto_original']=old;z['texto']=new;meta.write_text(json.dumps(z,ensure_ascii=False,indent=2))
 cues[i-1]['text']=new;cues[i-1]['synth']=z.get('synthesis_text',new)
 report.append({'cue':i,'old':old,'new':new,'retake':i in ret,'sha256':z['sha256']})
(root/'cues_selected.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2));(root/'SELECCION_VOZ.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
# Keep approved storyboard/guion original and selected voice transcript separately, organized by scene.
lines=['# EP014 — Guion final de narración', '']
for k in range(1,10):lines.append(f'{k}. '+' '.join(c['text'] for c in cues if c['scene']==k))
(root/'GUION_FINAL.md').write_text('\n'.join(lines)+'\n')
print('selected',len(cues),'retakes',ret)
