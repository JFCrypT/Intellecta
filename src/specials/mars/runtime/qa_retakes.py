from pathlib import Path
import os,json,subprocess,re,sys
import numpy as np
from faster_whisper import WhisperModel
root=Path(__file__).parent.parent;out=root/'final/retakes';variant=os.environ.get('ASR_MODEL','small')
m=WhisperModel(str(root/'runtime/models'/('whisper-'+variant)),device='cpu',compute_type='int8',cpu_threads=2,num_workers=1)
res={}
for p in sorted(out.glob('voz_*.wav')):
 if len(sys.argv)>1 and p.name not in sys.argv[1:]:continue
 x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
 seg,_=m.transcribe(x,language='es',beam_size=5,temperature=0,condition_on_previous_text=False)
 s=' '.join(z.text.strip()for z in seg)
 res[p.name]=s;print(p.name,s,flush=True)
q=out/f'ASR_{variant}.json';old=json.loads(q.read_text())if q.exists()else {};old.update(res);q.write_text(json.dumps(old,ensure_ascii=False,indent=2))
