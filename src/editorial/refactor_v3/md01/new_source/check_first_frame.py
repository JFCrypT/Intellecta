"""Check all beginning graph edge mid-segments are visible in decoded first frames."""
import io,json,subprocess
from pathlib import Path
from PIL import Image
from graphs import simple,SE,euler,EE,ham,HE
root=Path(__file__).resolve().parent.parent
report={}
for name,pos,edges,s in [('EP100',simple,SE,1.12),('EP101',euler,EE,1.05),('EP102',ham,HE,1.05)]:
 raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(root/'previews'/f'{name}.mp4'),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
 image=Image.open(io.BytesIO(raw)).convert('RGB');W,H=image.size
 def pixel(point):
  x,y=point
  return ((x*s+4.5)*60,(8-y*s-.3)*60)
 def sample(x,y):
  return max(sum(image.getpixel((i,j)))/3 for i in range(round(x)-2,round(x)+3) for j in range(round(y)-2,round(y)+3))
 visible=[]
 for a,b in edges:
  p,q=pixel(pos[a]),pixel(pos[b])
  values=[round(sample(p[0]*(1-t)+q[0]*t,p[1]*(1-t)+q[1]*t),1) for t in (.25,.5,.75)]
  ok=sum(v>54 for v in values)>=2
  visible.append({'edge':[a,b],'sample_luma':values,'visible':ok})
 assert all(v['visible'] for v in visible),(name,[v for v in visible if not v['visible']])
 report[name]={'edges_expected':len(edges),'edges_visible':sum(v['visible'] for v in visible),'result':'PASS','detail':visible}
 image.save(root/'previews'/f'{name}_frame0.png')
(root/'QA_first_frame.json').write_text(json.dumps(report,indent=2))
print({k:(v['edges_visible'],v['edges_expected']) for k,v in report.items()})
