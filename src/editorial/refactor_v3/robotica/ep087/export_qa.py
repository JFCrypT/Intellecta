from PIL import Image,ImageDraw
import os,subprocess,json,hashlib,shutil
vid='EP087_v3_preliminar_sin_audio.mp4'
shutil.copyfile('media/videos/jacobiano/960p24/JacobianoV3.mp4',vid)
times=[0,3.7,12.5,20.1,21.6,25.3,27.75,30.9,33.5,36.7,42.8,43.9]
out=Image.new('RGB',(270*4,505*3),(7,26,40));d=ImageDraw.Draw(out)
os.makedirs('frames',exist_ok=True)
for i,t in enumerate(times):
    p=f'frames/{i:02}_{t:.2f}s.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',vid,'-frames:v','1',p],check=True)
    a=Image.open(p);a.thumbnail((270,480));x=(i%4)*270;y=(i//4)*505;out.paste(a,(x,y));d.text((x+5,y+483),f'{t:05.2f} s',fill='white')
out.save('EP087_v3_contact_sheet.jpg',quality=93)
Image.open('frames/00_0.00s.png').save('EP087_v3_portada.png')
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',vid]))
assert len(probe['streams'])==1
v=probe['streams'][0]
assert (v['width'],v['height'],v['r_frame_rate'])==(540,960,'24/1')
subprocess.run(['ffmpeg','-v','error','-i',vid,'-f','null','-'],check=True)
marks=[line for line in open('render.log') if line.startswith('MARK')]
assert len(marks)==7
sb=open('storyboard.md').read().split('\n## Límites renderizados')[0]
with open('storyboard.md','w') as f:f.write(sb+'\n## Límites renderizados (s)\n\n```\n'+''.join(marks)+'```\n')
qa=dict(status='PASS',video=vid,sha256=hashlib.sha256(open(vid,'rb').read()).hexdigest(),resolution=[v['width'],v['height']],fps=v['r_frame_rate'],frames=v['nb_frames'],duration=probe['format']['duration'],audio_streams=0,decode='PASS',review_times=times,scene_markers=marks)
with open('QA_MEDIA.json','w') as f:json.dump(qa,f,indent=2)
print(qa)
