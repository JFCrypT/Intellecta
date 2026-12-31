import json,pathlib,subprocess,hashlib
P=pathlib.Path(__file__).resolve().parent;S=json.loads((P/'schedule.json').read_text())
groups=[('render_open',1,1),('render_return',2,2),('render_middle',3,6),('render_dtn7',7,7),('render_dtn8',8,8),('render_end',9,9)]
Q=[];dest=P/'visual_parts';dest.mkdir(exist_ok=True)
for name,a,b in groups:
 # Durable mp4 checkpoint can also be restored as <name>.mp4 directly.
 p=P/(name+'.mp4')
 if not p.exists():p=next((P/name).rglob('MarteNarrativo.mp4'))
 v=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(p)]))['streams'][0]
 observed=int(v['nb_read_frames']);target=sum(S['blocks'][i-1]['frames']for i in range(a,b+1));factor=target/observed
 assert v['width']==540 and v['height']==960 and v['avg_frame_rate']=='24/1' and .97<factor<1.03,(name,observed,target,factor)
 o=dest/(name+'.mp4')
 subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-i',str(p),'-vf',f'setpts={factor:.12f}*PTS,fps=24,tpad=stop_mode=clone:stop_duration=0.1,trim=duration={target/24:.12f}','-frames:v',str(target),'-c:v','libx264','-crf','0','-preset','ultrafast','-threads','2','-pix_fmt','yuv420p',str(o)],check=True)
 n=int(json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(o)]))['streams'][0]['nb_read_frames']);assert n==target
 Q.append({'part':name,'blocks':[a,b],'observed_frames':observed,'target_frames':target,'alignment_factor':factor,'source_sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'aligned_sha256':hashlib.file_digest(o.open('rb'),'sha256').hexdigest()})
concat=dest/'concat.txt';concat.write_text(''.join(f"file '{dest/(x['part']+'.mp4')}'\n" for x in Q))
out=P/'ES001_V7_MANIM_VISUAL.mp4';subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-c','copy',str(out)],check=True)
v=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(out)]))['streams'][0];assert int(v['nb_read_frames'])==S['frames'];subprocess.run(['ffmpeg','-v','error','-i',str(out),'-f','null','-'],check=True)
(P/'QA_VISUAL_JOIN.json').write_text(json.dumps({'status':'PASS native Manim continuity with slight frame quantization normalization per full syntactic section; no static scenes inserted','parts':Q,'frames':S['frames'],'sha256':hashlib.file_digest(out.open('rb'),'sha256').hexdigest()},indent=2));print(Q)
