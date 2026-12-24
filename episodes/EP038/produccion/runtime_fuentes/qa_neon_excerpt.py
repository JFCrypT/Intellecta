from pathlib import Path
import subprocess,hashlib,json,numpy as np,torch
from transformers import ClapModel,ClapProcessor
r=Path('.');p=r/'Neon_Scott_Buckley.mp3';assert hashlib.sha256(p.read_bytes()).hexdigest()=='3d0cb0662c74a33df9683a5650a862b4d84599affc71ccd060028f816586ff59'
m=r/'qa-models/clap';assert hashlib.sha256((m/'pytorch_model.bin').read_bytes()).hexdigest()=='1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb'
torch.set_num_threads(2)
proc=ClapProcessor.from_pretrained(str(m),local_files_only=True);model=ClapModel.from_pretrained(str(m),local_files_only=True).eval()
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','135','-i',str(p),'-t','120','-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
labels=['instrumental energetic retro electronic synthwave music with drums and synthesizers','instrumental classical orchestral music','slow sad acoustic piano','spoken word narrator','music with sung vocals','environmental noise']
starts=np.linspace(0,110,6).astype(int)
with torch.inference_mode():
 inp=proc(text=labels,audios=[x[i*48000:(i+10)*48000] for i in starts],return_tensors='pt',padding=True,sampling_rate=48000);scores=torch.softmax(model(**inp).logits_per_audio,dim=-1).cpu().numpy()
o=[{'start_s':int(i+135),'top':labels[int(v.argmax())],'scores':dict(zip(labels,map(float,v)))} for i,v in zip(starts,scores)]
Path('qa_neon_excerpt.json').write_text(json.dumps(o,indent=2));print([y['top'] for y in o])
