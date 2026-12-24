from pathlib import Path
import hashlib,json,subprocess,numpy as np,torch
from transformers import ClapModel,ClapProcessor
root=Path(__file__).parent;model=root/'qa-models/clap';source=root/'music/Voltaic_Kevin_MacLeod.mp3'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='98d6a79a8577c17648ffa533ab213f709005c3a3a51c32e2ad8bd38eb361b5df'
assert hashlib.sha256((model/'pytorch_model.bin').read_bytes()).hexdigest()=='1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb'
torch.set_num_threads(2)
p=ClapProcessor.from_pretrained(str(model),local_files_only=True);m=ClapModel.from_pretrained(str(model),local_files_only=True).eval()
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss','86','-i',str(source),'-t','90','-ac','1','-ar','48000','-f','f32le','-']),dtype='<f4').copy()
labs=['instrumental retro electronic synthwave music with energetic drums and synthesizers','instrumental acoustic classical orchestral music','sad slow acoustic piano music','instrumental rock music with electric guitar','a man speaking alone without music']
starts=[0,15,30,45,60,75];ys=[x[i*48000:(i+10)*48000] for i in starts]
with torch.inference_mode():
    logits=m(**p(text=labs,audios=ys,return_tensors='pt',padding=True,sampling_rate=48000)).logits_per_audio
rows=[{'start_s':86+st,'ranking':[{'label':labs[i],'score':float(r[i])} for i in np.argsort(r)[::-1]]} for st,r in zip(starts,torch.softmax(logits,dim=-1).numpy())]
(root/'QA_MUSICA_FUENTE.json').write_text(json.dumps(rows,indent=2));print([r['ranking'][0] for r in rows])
