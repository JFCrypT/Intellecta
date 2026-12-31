from pathlib import Path
import json,subprocess,io
from PIL import Image,ImageDraw,ImageFont
base=Path(__file__).resolve().parent;out=base/'output';timeline=json.loads((out/'timeline.json').read_text());p=out/'ES002_MASTER.mp4';ts=[0,1.4,3.6,6.8,8.9]
for q in timeline['segments']:
 for f in [.15,.5,.85]:ts.append(q['start']+(q['end']-q['start'])*f)
ts=sorted(set(round(t,3)for t in ts));font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
for page in range(0,len(ts),9):
 canvas=Image.new('RGB',(3*270,3*504),'#061018');d=ImageDraw.Draw(canvas)
 for j,t in enumerate(ts[page:page+9]):
  data=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-vf','scale=270:480','-f','image2pipe','-vcodec','png','-'])
  im=Image.open(io.BytesIO(data)).convert('RGB');x=(j%3)*270;y=(j//3)*504;canvas.paste(im,(x,y));d.text((x+8,y+480),f'{t:.3f} s',font=font,fill='white')
 canvas.save(out/f'contact_v7_{page//9+1:02}.jpg',quality=93)
print(len(ts),'QA frames')
