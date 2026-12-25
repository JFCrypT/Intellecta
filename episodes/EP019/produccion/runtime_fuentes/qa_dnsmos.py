"""QA perceptivo automatizado DNSMOS local P.835, mezcla y control degradado."""
from pathlib import Path
import numpy as np, json, subprocess, hashlib
import onnxruntime as ort
ROOT=Path(__file__).resolve().parents[4];out=ROOT/'build/EP019/final'
def decode(p):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','1','-ar','16000','-f','f32le','-']),dtype='<f4').copy()
f=ROOT/'build/voz/qa-models/sig_bak_ovr.onnx';assert hashlib.sha256(f.read_bytes()).hexdigest()=='269fbebdb513aa23cddfbb593542ecc540284a91849ac50516870e1ac78f6edd'
opt=ort.SessionOptions();opt.intra_op_num_threads=2;opt.inter_op_num_threads=1
s=ort.InferenceSession(str(f),sess_options=opt,providers=['CPUExecutionProvider'])
coefs=[[-.08397278,1.22083953,.0052439],[-.13166888,1.60915514,-.39604546],[-.06766283,1.11546468,.04602535]]
mix=decode(out/'EP019_candidato.mp4');voice=decode(out/'narracion.wav');music=decode(out/'musica.wav');rng=np.random.default_rng(42);bad=np.clip(mix+.10*rng.standard_normal(len(mix)), -1,1).astype(np.float32)
def score(x):
 rows=[]
 for i in range(0,len(x)-144160+1,48000):
  raw=s.run(None,{'input_1':x[i:i+144160][None,:].astype(np.float32)})[0][0]
  rows.append([float(np.polyval(p,v)) for p,v in zip(coefs,raw)])
 return {'windows':len(rows),'mean_SIG_BAK_OVRL':np.mean(rows,axis=0).tolist(),'p10_SIG_BAK_OVRL':np.quantile(rows,.1,axis=0).tolist()}
r={k:score(v) for k,v in [('voice',voice),('mix',mix),('mix_degraded',bad)]}
r['limitations']='DNSMOS P.835 sobre audio real; no acredita por sí solo timbre masculino, acento ni género musical. Sin escucha humana.'
(out/'QA_AJUSTE_DNSMOS_AAC.json').write_text(json.dumps(r,indent=2,ensure_ascii=False));print(json.dumps(r,indent=2,ensure_ascii=False))
