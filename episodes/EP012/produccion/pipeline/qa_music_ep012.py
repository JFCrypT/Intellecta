from pathlib import Path
import hashlib,json,subprocess,numpy as np,torch
from transformers import ClapModel,ClapProcessor
ROOT=Path(__file__).parent
model=ROOT/'qa-models/clap'
assert hashlib.sha256((model/'pytorch_model.bin').read_bytes()).hexdigest()=='1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb'
torch.set_num_threads(2)
p=ClapProcessor.from_pretrained(str(model),local_files_only=True)
m=ClapModel.from_pretrained(str(model),local_files_only=True).eval()
labels=['instrumental retro electronic synthwave music with energetic drums and synthesizers','instrumental acoustic classical orchestral music','sad slow acoustic piano music','upbeat rock guitar instrumental','ambient electronic drone music','a male narrator speaking over electronic instrumental background music']
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(ROOT/'music/selected_excerpt.wav'),'-vn','-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
st=(0,10,20,30,40,50,60,70)
samples=[x[i*48000:(i+10)*48000] for i in st]
with torch.inference_mode():
 inp=p(text=labels,audios=samples,return_tensors='pt',padding=True,sampling_rate=48000)
 scores=torch.softmax(m(**inp).logits_per_audio,dim=-1).cpu().numpy()
rows=[{'window_start_s':t,'ranking':[{'label':labels[i],'score':float(row[i])} for i in np.argsort(row)[::-1]]} for t,row in zip(st,scores)]
(ROOT/'QA_EIGHTIES_EXCERPT_CLAP.json').write_text(json.dumps(rows,indent=2)); print([row['ranking'][0] for row in rows])
