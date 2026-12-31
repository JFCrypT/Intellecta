from pathlib import Path
import json,subprocess,hashlib
base=Path(__file__).resolve().parent;out=base/'output';vis=base/'visual';T=json.loads((out/'timeline.json').read_text());n=T['frame_count'];plan=json.loads((out/'render_frames_plan_39_45.json').read_text());assert sum(plan)+217==n,(sum(plan),n)
parts=sorted((base/'partials').glob('uncached_*.mp4'),key=lambda x:int(x.stem.split('_')[-1]))
assert len(parts)==len(plan),(len(parts),len(plan))
def frames(p):return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',str(p)]).strip())
fixed=[];rows=[];d=out/'normalized_parts';d.mkdir(exist_ok=True)
for i,(part,count)in enumerate(zip(parts,plan)):
 actual=frames(part);assert abs(actual-count)<=2,(i,actual,count)
 q=d/f'{i:03}.mp4'
 if actual==count:subprocess.run(['ffmpeg','-v','error','-y','-i',str(part),'-map','0:v:0','-c','copy','-video_track_timescale','12288',str(q)],check=True)
 else:subprocess.run(['ffmpeg','-v','error','-y','-i',str(part),'-vf',f'settb=expr=1/24,setpts=N,tpad=stop_mode=clone:stop_duration={2/24},trim=end_frame={count},setpts=N','-r','24','-fps_mode','cfr','-frames:v',str(count),'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-an',str(q)],check=True)
 assert frames(q)==count,(i,actual,count,frames(q))
 fixed.append(q);rows.append({'animation':i,'expected':count,'actual':actual,'correction':count-actual})
pilot=vis/'ES002_v5_pilot_FINAL.mp4';assert frames(pilot)==217
lst=d/'concat.txt';lst.write_text('\n'.join(f"file '{p.resolve()}'"for p in [pilot,*fixed])+'\n')
dest=vis/'ES002_v7_silent.mp4';subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy','-movflags','+faststart',str(dest)],check=True)
assert frames(dest)==n,(frames(dest),n)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration,r_frame_rate','-of','json',str(dest)]))['streams'][0];assert abs(float(probe['duration'])-n/24)<=1/24 and probe['r_frame_rate']=='24/1',probe
def md5(p,limit=None):
 cmd=['ffmpeg','-v','error','-i',str(p),'-map','0:v']
 if limit:cmd+=['-frames:v',str(limit)]
 cmd+=['-f','framemd5','-']
 return [l.split(',')[-1].strip()for l in subprocess.check_output(cmd).decode().splitlines()if l and not l.startswith('#')]
assert md5(pilot)==md5(dest,217)
(out/'QA_render.json').write_text(json.dumps({'expected_frames':n,'actual_frames':frames(dest),'approved_first_217_frames_identical':True,'partial_frames':rows,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()},indent=2));print('PASS',n,'first 217 unchanged')
