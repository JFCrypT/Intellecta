import json,hashlib,subprocess
import numpy as np, torch
from pathlib import Path
from transformers import ClapModel,ClapProcessor
root=Path(__file__).parent.parent; model=root/'runtime/clap'
assert hashlib.file_digest((model/'pytorch_model.bin').open('rb'),'sha256').hexdigest()=='1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb'
torch.set_num_threads(2)
p=ClapProcessor.from_pretrained(str(model),local_files_only=True)
m=ClapModel.from_pretrained(str(model),local_files_only=True).eval()
labels=['instrumental retro electronic synthwave retrowave music with energetic drum machines and synthesizers','instrumental modern techno or EDM music','instrumental slow ambient music with no rhythmic beat','instrumental acoustic orchestral or classical music','instrumental hip hop beat','instrumental guitar rock music','a song with a singing voice']
path=root/'final/music/futility-belt.mp3'
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
out=[]
for start in list(range(230,281,5))+list(range(355,421,5)):
 sample=x[start*48000:(start+10)*48000]
 with torch.inference_mode():
  inp=p(text=labels,audios=[sample],return_tensors='pt',padding=True,sampling_rate=48000)
  logits=m(**inp).logits_per_audio[0].cpu().numpy()
 margin=float(logits[0]-max(logits[1:])); out.append({'start_s':start,'margin':margin,'best':labels[int(np.argmax(logits))],'logits':list(map(float,logits))});print(start,round(margin,4),out[-1]['best'],flush=True)
(root/'final/music/QA_CLAP_FUTILITY.json').write_text(json.dumps({'labels':labels,'track':'Futility Belt','author':'iamoneabe','license':'CC0 1.0','source':'https://opengameart.org/content/futility-belt','source_sha256':hashlib.file_digest(path.open('rb'),'sha256').hexdigest(),'windows':out,'limitation':'Automated matching of audio/text; no human listening, no guarantee of genre, license verified separately.'},indent=2))
