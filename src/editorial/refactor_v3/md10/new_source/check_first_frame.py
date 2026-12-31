from PIL import Image
from pathlib import Path
import subprocess,json,io,math
root=Path(__file__).resolve().parent.parent
def read(name):
 raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(root/'previews'/f'{name}.mp4'),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
 im=Image.open(io.BytesIO(raw)).convert('RGB');im.save(root/'previews'/f'{name}_frame0.png');return im
def value(im,x,y,delta=10):
 px=round(60*(x+4.5));py=round(60*(8-y));return max(sum(im.getpixel((X,Y)))/3 for X in range(px-delta,px+delta+1)for Y in range(py-delta,py+delta+1))
report={}
im=read('EP127');visible=[]
for i in range(27):
 a=math.pi/2-i*2*math.pi/27
 l=value(im,3*math.cos(a),.85+3*math.sin(a));idx=value(im,2.45*math.cos(a),.85+2.45*math.sin(a),delta=7)
 visible.append(l>75 and idx>65)
assert all(visible);report['EP127']={'alphabet_letters_and_indices_visible':sum(visible),'expected':27,'status':'PASS'}
im=read('EP128');visible=[]
for y in [3.77,1.76,-3.46]:
 for x in [-2.88,-1.44,0,1.44,2.88]:visible.append(value(im,x,y+.42,delta=3)>65)
assert all(visible);report['EP128']={'cards_visible':sum(visible),'expected':15,'status':'PASS'}
im=read('EP129');visible=[]
for r in range(1,6):
 for c in range(1,6):visible.append(value(im,(c-3)*.88,3.30-(r-1)*.88,delta=10)>75)
assert all(visible);report['EP129']={'cells_visible':sum(visible),'expected':25,'status':'PASS'}
(root/'QA_first_frame.json').write_text(json.dumps(report,indent=2));print(report)
