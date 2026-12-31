"""CLAP text/audio diagnostic of actual music and narration, not a human listening claim."""
import json,hashlib,subprocess,os
import numpy as np,torch
from pathlib import Path
from transformers import ClapModel,ClapProcessor
root=Path(__file__).parent.parent; out=root/'final';model=root/'runtime/clap'
assert hashlib.file_digest((model/'pytorch_model.bin').open('rb'),'sha256').hexdigest()=='1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb'
torch.set_num_threads(3);p=ClapProcessor.from_pretrained(str(model),local_files_only=True);m=ClapModel.from_pretrained(str(model),local_files_only=True).eval()
music_labels=['instrumental retro electronic synthwave retrowave music with energetic drum machines and synthesizers','instrumental modern techno or EDM music','instrumental slow ambient music with no rhythmic beat','instrumental acoustic orchestral or classical music','instrumental hip hop beat','instrumental guitar rock music','a song with a singing voice']
voices=['a man speaking alone without music','a woman speaking alone without music','a male narrator speaking over electronic instrumental background music','a female narrator speaking over electronic instrumental background music','instrumental music without speech','environmental noise']
def audio(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
d={}
for key,f,labels in [('music','musica.wav',music_labels),('voice','narracion.wav',voices),('mix','mix.wav' if os.environ.get('PREMIX') else 'Intellecta_ES001_TCP_IP_Marte.mp4',voices)]:
 x=audio(out/f);dur=len(x)/48000
 if key=="music": x=x*(.15/max(float(np.sqrt(np.mean(x*x))),1e-8))  # level-match diagnostic only, published mix unchanged
 starts=np.arange(0,max(0,dur-10)+.001,10).tolist();starts.append(max(0,dur-10));r=[]
 for st in sorted(set(round(s,4)for s in starts)):
  s=x[round(st*48000):round(st*48000)+480000]
  with torch.inference_mode():
   logits=m(**p(text=labels,audios=[s],return_tensors='pt',padding=True,sampling_rate=48000)).logits_per_audio[0].cpu().numpy()
  margin=float(logits[0]-max(logits[1:]))if key=='music'else float(max(logits[0],logits[2])-max(logits[1],logits[3],logits[4],logits[5]))
  r.append({'start_s':st,'margin':margin,'winner':labels[int(np.argmax(logits))]});print(key,st,round(margin,4),r[-1]['winner'],flush=True)
 d[key]={'labels':labels,'windows':r}
(out/('QA_CLAP_PREMIX.json' if os.environ.get('PREMIX') else 'QA_CLAP_FINAL.json')).write_text(json.dumps({'results':d,'limitation':'Automated text/audio similarity; cannot certify voice accent, genre or human listening. Rights and phonetic fidelity checked separately.'},ensure_ascii=False,indent=2))
