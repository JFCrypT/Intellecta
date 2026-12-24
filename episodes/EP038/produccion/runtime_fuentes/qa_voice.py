import json,pathlib,sys,os,re,unicodedata,subprocess,numpy as np
from faster_whisper import WhisperModel
root=pathlib.Path(__file__).resolve().parent
model=WhisperModel(str(root/'modelos'/('whisper-medium' if '--medium' in sys.argv else 'whisper-small')),device='cpu',compute_type='int8',cpu_threads=2)
cues=json.loads((root/('retake_selected.json' if '--retakes' in sys.argv else 'cues_selected.json')).read_text())
out=root/(('qa_retake_' if '--retakes' in sys.argv else 'qa_voice_')+('medium.json' if '--medium' in sys.argv else 'small.json'))
data=json.loads(out.read_text()) if out.exists() else {}
for i,ref in enumerate(cues,1):
 p=root/('retakes' if '--retakes' in sys.argv else 'voice-cues')/f'voz_{i:02}.wav'
 m=p.with_suffix('.json')
 if not m.exists():continue
 sha=json.loads(m.read_text())['sha256']
 if str(i) in data and data[str(i)]['sha256']==sha:continue
 audio=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",str(p),"-ar","16000","-ac","1","-f","f32le","-"]),dtype="<f4").copy()
 seg,_=model.transcribe(audio,language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False)
 seg=list(seg); words=[{'word':w.word,'start':w.start,'end':w.end} for s in seg for w in (s.words or [])]
 text=' '.join(s.text.strip() for s in seg)
 data[str(i)]={'expected':ref['text'],'transcription':text,'sha256':sha,'words':words}
 print(i,ref['text'],'=>',text,flush=True)
 out.write_text(json.dumps(data,ensure_ascii=False,indent=2))
