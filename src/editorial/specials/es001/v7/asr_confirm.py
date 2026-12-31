import json,pathlib,subprocess,sys,numpy as np
from faster_whisper import WhisperModel
P=pathlib.Path(__file__).resolve().parent;M=P.parent.parent/'specials_master_runtime/modelos/whisper-small'
asr=WhisperModel(str(M),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1,local_files_only=True)
files=[P/'voice'/s for s in sys.argv[1:]]
if not files:files=list((P/'voice').glob('*.wav'))
for f in files:
 q=json.loads(f.with_suffix('.json').read_text());a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ar','16000','-ac','1','-f','f32le','-']),'<f4').copy();tr=[]
 for beam in [1,3]:
  seg,_=asr.transcribe(a,language='es',beam_size=beam,word_timestamps=True,condition_on_previous_text=False,vad_filter=False)
  s=list(seg);tr.append({'beam':beam,'text':' '.join(x.text.strip()for x in s),'words':[{'word':w.word,'start':w.start,'end':w.end,'probability':w.probability}for x in s for w in x.words]})
 q['alternative_ASR']=tr;f.with_suffix('.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print(f.name,q['expected'],[x['text']for x in tr],flush=True)
