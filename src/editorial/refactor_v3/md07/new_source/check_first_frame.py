from PIL import Image
from pathlib import Path
import subprocess,io,json
root=Path(__file__).resolve().parent.parent
def read(name):
 b=subprocess.check_output(['ffmpeg','-v','error','-i',str(root/'previews'/f'{name}.mp4'),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
 im=Image.open(io.BytesIO(b)).convert('RGB');im.save(root/'previews'/f'{name}_frame0.png');return im
def value(im,x,y):
 px=round(60*(x+4.5));py=round(60*(8-y));return max(sum(im.getpixel((X,Y)))/3 for X in range(px-2,px+3)for Y in range(py-2,py+3))
report={}
im=read('EP118');found=sum(min(value(im,(x-3)*.79-.395,.8+(y-2)*.79),value(im,(x-3)*.79,.8+(y-2)*.79-.395))>50 for y in range(5)for x in range(7));assert found==35
report['EP118']={'visible_grid_cells':found,'expected':35,'status':'PASS'}
im=read('EP119');results=[]
for n,y in [(84,2.35),(60,-.85)]:
 w=n*.079;cuts=[-w/2+j*.079 for j in range(0,n+1,12)];found=sum(value(im,x,y)>47 for x in cuts)
 assert found==len(cuts),(n,found,len(cuts))
 results.append({'total':n,'groups':n//12,'vertical_boundaries':found,'expected':len(cuts)})
report['EP119']={'bars':results,'status':'PASS'}
im=read('EP120');s=.082;left=-84*s/2;bottom=-1.9;right=left+84*s;top=bottom+60*s
bounds=[value(im,(left+right)/2,top),value(im,(left+right)/2,bottom),value(im,left,(bottom+top)/2),value(im,right,(bottom+top)/2)]
split=[value(im,left+60*s,bottom+i*s) for i in range(2,59,2)]
assert all(v>50 for v in bounds) and sum(v>50 for v in split)>=10
report['EP120']={'outline_sides':4,'first_quotient_cut_visible':True,'dashed_line_samples':sum(v>50 for v in split),'total_samples':len(split),'status':'PASS'}
(root/'QA_first_frame.json').write_text(json.dumps(report,indent=2));print(report)
