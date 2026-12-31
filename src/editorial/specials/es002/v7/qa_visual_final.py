from pathlib import Path
import subprocess,json,hashlib,io
import numpy as np
from PIL import Image
base=Path(__file__).resolve().parent;out=base/'output';master=out/'ES002_MASTER.mp4';src=base/'visual/ES002_v7_silent.mp4'
T=json.loads((out/'timeline.json').read_text());D=T['duration_s'];N=T['frame_count'];mix=json.loads((out/'QA_mix.json').read_text());audio=json.loads((out/'QA_AAC_FINAL.json').read_text());assert audio['status']=='PASS'
probe=json.loads((out/'probe.json').read_text());v=[s for s in probe['streams']if s['codec_type']=='video'];a=[s for s in probe['streams']if s['codec_type']=='audio']
assert len(v)==len(a)==1 and int(v[0]['nb_read_frames'])==N and v[0]['width']==1080 and v[0]['height']==1920 and v[0]['r_frame_rate']=='24/1' and a[0]['sample_rate']=='48000' and a[0]['channels']==2 and abs(float(probe['format']['duration'])-D)<.05
packet=subprocess.check_output(['ffmpeg','-v','error','-i',str(master),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip();assert packet==audio['aac_packet_hash'],(packet,audio['aac_packet_hash'])
def pcm(p):return subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','2','-ar','48000','-f','f32le','-'])
raw=pcm(master);ref=pcm(out/'ES002_FINAL_AUDIO.m4a');assert raw==ref or raw[:round(D*48000)*8]==ref[:round(D*48000)*8],(len(raw),len(ref))
def frame(p,t):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=540:960','-pix_fmt','rgb24','-f','rawvideo','-']),dtype=np.uint8).reshape(960,540,3).astype(float)
samples=[]
for t in [0,2,4,6.9]+[q for p in T['segments']for q in [p['start']+.25*(p['end']-p['start']),p['start']+.75*(p['end']-p['start'])]]:
 delta=np.abs(frame(src,t)-frame(master,t))
 if t>0:delta=np.concatenate([delta[:150],delta[290:]],axis=0)
 samples.append({'time_s':t,'mean_abs_error_outside_subtitle':float(delta.mean())})
cover=subprocess.check_output(['ffmpeg','-v','error','-i',str(master),'-frames:v','1','-f','image2pipe','-vcodec','png','-']);cover_equal=bool(np.array_equal(np.asarray(Image.open(io.BytesIO(cover)).convert('RGB')),np.asarray(Image.open(out/'ES002_portada.png').convert('RGB'))));assert cover_equal
maxmae=max(x['mean_abs_error_outside_subtitle']for x in samples);assert maxmae<4
qa={'status':'PASS','sha256':hashlib.sha256(master.read_bytes()).hexdigest(),'probe':probe,'raw_visual_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'visual_samples':samples,'visual_max_MAE_outside_subtitle':maxmae,'cover_exact_first_frame':cover_equal,'cover_sha256':hashlib.sha256((out/'ES002_portada.png').read_bytes()).hexdigest(),'AAC_qa':audio['AAC_qa'],'AAC_packet_hash_matches_verified_file':True,'decoded_AAC_samples_match_verified_file':True,'decoded_aac_corr':audio['decoded_aac_corr'],'decoded_aac_peak':audio['decoded_aac_peak'],'subtitles':mix['subtitles'],'max_subtitle_cps':mix['subtitles_max_cps'],'music':json.loads((out/'QA_music.json').read_text()),'mix_voice_music_db':mix['voice_music_db'],'resolution_note':'1080×1920 Lanczos upscale from Manim 540×960 24fps native motion; exact approved opener, brief reading holds after retaining full phonations, certainty scene natively rerendered; AAC stream copy from independently audited audio-only file.'}
(out/'QA_FINAL.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2));print('QA FINAL PASS',qa['sha256'],N, D, maxmae, audio['decoded_aac_corr'],flush=True)
