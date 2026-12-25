"""Audio real: CLAP zero-shot contraste de voz, música y mezcla."""
from pathlib import Path
import hashlib, json, subprocess
import numpy as np,torch
from transformers import ClapModel,ClapProcessor
root=Path(__file__).resolve().parents[4];out=root/'build/EP024/final';model=root/'build/voz/qa-models/clap'
assert hashlib.sha256((model/'pytorch_model.bin').read_bytes()).hexdigest()=='1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb'
torch.set_num_threads(2)
p=ClapProcessor.from_pretrained(str(model),local_files_only=True)
m=ClapModel.from_pretrained(str(model),local_files_only=True).eval()
def audio(path):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
labels=['instrumental retro electronic synthwave music with energetic drums and synthesizers','instrumental acoustic classical orchestral music','sad slow acoustic piano music','a man speaking alone without music','a woman speaking alone without music','a male narrator speaking over electronic instrumental background music','a female narrator speaking over electronic instrumental background music','no speech or music, environmental noise']
result={}
for k,f in [('mix','EP024_candidato.mp4'),('music','musica.wav'),('voice','narracion.wav')]:
 x=audio(out/f);
 if k=='music': x=x*min(.08/max(1e-9,float(np.sqrt(np.mean(x*x)))),.85/max(1e-9,float(np.max(abs(x)))))
 starts=np.linspace(2,max(2,len(x)/48000-12),6).astype(int).tolist();samples=[x[i*48000:(i+10)*48000] for i in starts]
 with torch.inference_mode():
  inp=p(text=labels,audios=samples,return_tensors='pt',padding=True,sampling_rate=48000)
  logits=m(**inp).logits_per_audio
 scores=torch.softmax(logits,dim=-1).cpu().numpy();result[k]=[{'window_start_s':st,'ranking':[{'label':labels[i],'score':float(row[i])} for i in np.argsort(row)[::-1]]} for st,row in zip(starts,scores)]
 print(k,[r['ranking'][0] for r in result[k]],flush=True)
(out/'QA_AJUSTE_CLAP_AAC.json').write_text(json.dumps({'labels':labels,'results':result,'limitations':'Clasificador de similitud texto-audio, resultados dependen de etiquetas. Solo el stem musical se escala para análisis; mezcla AAC sin alterar. No certifica acento, voz natural ni licencia; sin escucha humana.'},ensure_ascii=False,indent=2))
