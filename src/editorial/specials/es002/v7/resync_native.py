"""Retain rendered motion and add only brief reading holds at natural sentence/payoff endings
after preserving complete phonations. No speed change; approved opener stays pixel identical."""
from pathlib import Path
import json,subprocess,hashlib
base=Path(__file__).resolve().parent;out=base/'output';vis=base/'visual'
old=json.loads((out/'timeline_pre_full_tails.json').read_text());new=json.loads((out/'timeline.json').read_text());a=old['boundaries_frames'];b=new['boundaries_frames']
plan=json.loads((out/'render_frames_plan_39_45.json').read_text());assert len(plan)==46 and sum(plan)+217==old['frame_count']
groups=[(0,1,0,2),(2,4,2,3),(5,6,3,4),(7,10,4,5),(11,13,5,6),(14,35,6,7),(36,38,7,8),(39,40,8,9),(41,43,9,10),(44,45,10,11)]
d=out/'resync_parts';d.mkdir(exist_ok=True);holds=[];parts=[]
def frames(p):return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',str(p)]).strip())
for first,last,i,j in groups:
 if (first,last)==(41,43):
  # Certeza final expresada explícitamente: re-render nativo completo para nueva duración.
  plan_new=json.loads((out/'render_frames_plan_41_43.json').read_text())
  assert sum(plan_new[41:44])==b[j]-b[i],(plan_new[41:44],b[j]-b[i])
  for k in range(first,last+1):
   p=base/'partials'/f'uncached_{k:05}.mp4';count=plan_new[k];actual=frames(p);assert abs(actual-count)<=2
   q=d/f'{k:03}.mp4'
   if actual==count:subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-c','copy','-video_track_timescale','12288',str(q)],check=True)
   else:subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-vf',f'tpad=stop_mode=clone:stop=2,trim=end_frame={count},settb=expr=1/24,setpts=N','-r','24','-fps_mode','cfr','-frames:v',str(count),'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(q)],check=True)
   assert frames(q)==count,(k,actual,count,frames(q));parts.append(q)
  holds.append({'animation':43,'voice_cue_end':10,'extra_frames':0,'hold_s':0,'native_rerender':True,'native_frames':sum(plan_new[41:44])})
  continue
 extra=(b[j]-b[i])-(a[j]-a[i]);assert 0<=extra<=15,(first,last,extra)
 holds.append({'animation':last,'voice_cue_end':j,'extra_frames':extra,'hold_s':extra/24})
 for k in range(first,last+1):
  p=out/'normalized_parts'/f'{k:03}.mp4';assert frames(p)==plan[k]
  if k==last and extra:
   q=d/f'{k:03}.mp4';count=plan[k]+extra
   subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-vf',f'tpad=stop_mode=clone:stop={extra},settb=expr=1/24,setpts=N','-r','24','-fps_mode','cfr','-frames:v',str(count),'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-an',str(q)],check=True)
   assert frames(q)==count,(k,extra,count,frames(q))
  else:q=p
  parts.append(q)
assert 217+sum(frames(p)for p in parts)==new['frame_count']
pilot=vis/'ES002_v5_pilot_FINAL.mp4';lst=d/'concat.txt';lst.write_text('\n'.join(f"file '{p.resolve()}'"for p in [pilot,*parts])+'\n')
dest=vis/'ES002_v7_silent.mp4';subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy','-movflags','+faststart',str(dest)],check=True)
assert frames(dest)==new['frame_count']
def md5(p,lim=None):
 cmd=['ffmpeg','-v','error','-i',str(p),'-map','0:v']
 if lim:cmd+=['-frames:v',str(lim)]
 cmd+=['-f','framemd5','-'];return [l.split(',')[-1].strip()for l in subprocess.check_output(cmd).decode().splitlines()if l and not l.startswith('#')]
assert md5(pilot)==md5(dest,217)
(out/'QA_render.json').write_text(json.dumps({'status':'PASS','expected_frames':new['frame_count'],'actual_frames':frames(dest),'approved_first_217_frames_identical':True,'original_native_motion_frames':old['frame_count'],'certainty_scene_native_rerender':True,'added_short_reading_holds':holds,'maximum_hold_s':max(h['hold_s']for h in holds),'no_motion_speed_change':True,'purpose':'Preserve complete finite raw phonations; adjust visual duration through brief sentence-end holds, not speech compression.','sha256':hashlib.sha256(dest.read_bytes()).hexdigest()},indent=2))
print('PASS',new['frame_count'],holds)
