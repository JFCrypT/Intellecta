import json,subprocess,sys,os,shutil
from pathlib import Path
p=Path(__file__).resolve().parent;master=p.parent/'master'
plan=json.loads((master/'qa/timing_narrativa.json').read_text())['scene_plan'];renders=p.parent/'rendered';renders.mkdir(exist_ok=True)
env=dict(os.environ,PYTHONPATH='/tmp/intellecta_manim_restore/python'+':'+str(p),ES003_V8_TIMING=str(p/'timeline.json'))
def frames(f):return int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=nb_read_frames','-of','default=nw=1:nk=1',str(f)]))
records=[]
for q in plan:
 scene=q['scene'];f=renders/(scene+'.mp4');adj=renders/(scene+'_timed.mp4')
 if not f.exists():
  fn='ES003_v8_apertura.py' if scene=='ES003v8Apertura' else 'ES003_v8.py'
  cmd=[sys.executable,'-m','manim','-r','720,1280','--fps','24','--disable_caching','--media_dir',str(renders/'media'),str(p/fn),scene,'-o',scene+'.mp4','--progress_bar','none']
  subprocess.run(cmd,check=True,cwd=p,env=env)
  paths=[q for q in (renders/'media').rglob(scene+'.mp4') if 'partial_movie_files' not in str(q)]
  assert len(paths)==1,paths;shutil.copy2(paths[0],f)
 nf=frames(f);target=q['frames'];ratio=target/nf
 if abs(ratio-1)>.10:raise RuntimeError(f'{scene}: scene timing drift {ratio:.3f}, adjust and rerender before assembly')
 if not adj.exists():
  subprocess.run(['ffmpeg','-y','-v','error','-i',str(f),'-vf',f'setpts={ratio:.10f}*PTS,fps=24,tpad=stop_mode=clone:stop_duration=0.05','-an','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-frames:v',str(target),str(adj)],check=True)
 assert frames(adj)==target
 records.append(dict(scene=scene,actual_frames=nf,target_frames=target,time_scale_codec=ratio,path=str(adj)))
 (master/'qa/render_timing.json').write_text(json.dumps(records,indent=2))
 print('SCENE PASS',scene,nf,target,ratio,flush=True)
listfile=renders/'concat.txt';listfile.write_text(''.join("file '"+r['path']+"'\n" for r in records))
dest=renders/'ES003_v8_narrative_visual.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(listfile),'-an','-c','copy',str(dest)],check=True)
assert frames(dest)==sum(q['frames'] for q in plan)
print(dest)
