from pathlib import Path
import av, numpy as np, json, hashlib
p=Path('media_final/ES003_v4_preliminar.mp4'); c=av.open(str(p));last=None;n=0;mae=[];longest=0;run=0
for f in c.decode(video=0):
 im=np.array(f.to_image().resize((135,240)).convert('RGB'),dtype=np.float32)
 if last is not None:
  v=float(np.mean(np.abs(im-last)));mae.append(v)
  if v<0.035:run+=1;longest=max(longest,run)
  else:run=0
 last=im;n+=1
c.close();q=dict(frames=n,adjacent_mean_abs_difference_threshold=0.035,changed_pairs=sum(v>=.035 for v in mae),longest_nearly_static_run_s=(longest+1)/24,first7s_changed_pairs=sum(v>=.035 for v in mae[:167]),video_sha256=hashlib.sha256(p.read_bytes()).hexdigest()); Path('qa/motion_QA.json').write_text(json.dumps(q,indent=2));print(json.dumps(q,indent=2))
