from pathlib import Path
import json, subprocess, hashlib, os, sys
import numpy as np
import torch
from transformers import ClapModel, ClapProcessor
BASE=Path(__file__).parent
expected="1cd3c601bc4afe0fa87be3de4c13dd2cfadd249fac1e29acf74a9b296c3219bb"
with open(BASE/'model/pytorch_model.bin','rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==expected
torch.set_num_threads(2)
model=ClapModel.from_pretrained(str(BASE/'model'),local_files_only=True,low_cpu_mem_usage=True).eval()
proc=ClapProcessor.from_pretrained(str(BASE/'model'),local_files_only=True)
prompts=["instrumental synthwave retro electronic music with pulsing synthesizers and driving drum machine","instrumental retrowave outrun synthwave, energetic 1980s electronic beat","instrumental electronic dance music EDM with modern festival beat","instrumental cinematic orchestral soundtrack","instrumental rock music with electric guitars","instrumental lo-fi hip hop chill beat","ambient electronic music without drums","song with sung vocals"]
ranges={"05 HoliznaCC0 - Day Dreams.mp3":[15,185],"good-ending-diamond-dust.wav":[3,73],"05 HoliznaCC0 - Fires Uptown.mp3":[10,180],"09 HoliznaCC0 - Machines With Feelings.mp3":[10,180]}
output={}
for label,(lo,hi) in ranges.items():
 p=BASE.parent/'music/tracks'/("futility-belt.mp3" if label=="Futility-tail" else label)
 raw=subprocess.check_output(["ffmpeg","-v","error","-ss",str(lo),"-i",str(p),"-t",str(hi-lo),"-ac","1","-ar","48000","-f","f32le","-"])
 data=np.frombuffer(raw,np.float32).copy()
 rows=[]
 for off in range(0,hi-lo-9,10):
  seg=data[off*48000:(off+10)*48000]
  feat=proc(text=prompts,audio=seg,sampling_rate=48000,return_tensors="pt",padding=True)
  with torch.inference_mode(): scores=model(**feat).logits_per_audio[0].cpu().tolist()
  margin=max(scores[:2])-max(scores[2:]); rr={"time":lo+off,"duration":10,"margin":margin,"top":prompts[np.argmax(scores)],"rms":float(np.sqrt(np.mean(seg**2)))}
  rows.append(rr);print(label,rr,flush=True)
 output[label]={"range":[lo,hi],"results":rows,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
 (BASE/'music_results_extra.json').write_text(json.dumps(output,indent=2))
