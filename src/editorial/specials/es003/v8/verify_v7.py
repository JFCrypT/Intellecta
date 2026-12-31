from pathlib import Path
import subprocess as sp,json,hashlib,math
from PIL import Image,ImageDraw
base=Path('media/videos/ES003_v7/960p24'); paths=[Path('media/videos/ES003_v7_apertura/960p24/ES003v7Apertura.mp4')]+[base/x for x in ['S01Embed.mp4','S02Query.mp4','S03Mask.mp4','S04Values.mp4','S05Block.mp4','S06Logits.mp4','S07Choose.mp4','S08Repeat.mp4']]
assert all(x.is_file() for x in paths)
q=[];total=0
for p in paths:
 j=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(p)]));v=j['streams'][0];assert len(j['streams'])==1 and (v['width'],v['height'],v['r_frame_rate'],v['codec_name'],v['pix_fmt'])==(540,960,'24/1','h264','yuv420p');n=int(v['nb_read_frames']);q.append(dict(name=p.stem,start_frame=total,frames=n,duration_s=n/24,sha256=hashlib.sha256(p.read_bytes()).hexdigest()));total+=n
assert 45<=total/24<=60
baseq=json.loads(Path('qa/v6_media_baseline.json').read_text());assert total==baseq['frames'] and [x['frames'] for x in q]==[x['frames'] for x in baseq['segments']]
for i in (4,5,7):assert q[i]['sha256']==baseq['segments'][i]['sha256']
with open('concat.txt','w') as f:
 for p in paths:f.write(f"file '{p.resolve()}'\n")
out=Path('ES003_v7_PRELIMINAR.mp4');sp.run(['ffmpeg','-v','error','-f','concat','-safe','0','-i','concat.txt','-c','copy','-movflags','+faststart','-y',str(out)],check=True)
sp.run(['ffmpeg','-v','error','-i',str(out),'-f','null','-'],check=True)
j=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out)]));n=int(j['streams'][0]['nb_read_frames']);assert n==total and len(j['streams'])==1
# Exact revised aperture pixels of initial 210 decoded images, ignoring timestamps. Not v5 pixels: prompt intentionally relabeled.
def framemd5(p,n):
 s=sp.check_output(['ffmpeg','-v','error','-i',str(p),'-frames:v',str(n),'-f','framemd5','-']).decode();return [x.rsplit(',',1)[1].strip() for x in s.splitlines() if x.strip() and not x.startswith('#')]
ap=framemd5(paths[0],210);op=framemd5(out,210);assert len(ap)==210 and ap==op
for p,row in zip(paths,q):
 cols=5;rows=math.ceil(row['duration_s']*2/cols);dest=Path('qa')/(p.stem+'_contact_final.jpg');sp.run(['ffmpeg','-v','error','-i',str(p),'-vf',f'fps=2,scale=270:480,tile={cols}x{rows}','-frames:v','1','-y',str(dest)],check=True)
sp.run(['ffmpeg','-v','error','-i',str(out),'-frames:v','1','-y','qa/first_frame.png'],check=True)
meta=dict(status='PASS',video_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),duration_s=n/24,frames=n,width=540,height=960,fps=24,audio=False,full_decode=True,source_revised_aperture_sha256=q[0]['sha256'],opening_frames_exact=210,all_segment_frames_same_as_v6=True,unchanged_segments_sha_exact=[q[i]['name'] for i in (4,5,7)],segments=q,bytes=out.stat().st_size,visual_QA='pending contact inspection')
Path('qa/media_QA.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2))
