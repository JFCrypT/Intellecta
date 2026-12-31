import io,json,subprocess
from pathlib import Path
from PIL import Image
from model import T,TE,M,ME,BFS,BFSE
root=Path(__file__).resolve().parent.parent
report={}
for name,pos,edges,s,cy in [('EP112',T,TE,1,.9),('EP113',M,ME,1,.9),('EP114',BFS,BFSE,1,1.3)]:
 raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(root/'previews'/f'{name}.mp4'),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
 image=Image.open(io.BytesIO(raw)).convert('RGB')
 def pixel(pt):x,y=pt;return ((x*s+4.5)*60,(8-y*s-cy)*60)
 def sample(x,y):return max(sum(image.getpixel((i,j)))/3 for i in range(round(x)-2,round(x)+3) for j in range(round(y)-2,round(y)+3))
 visible=[]
 for a,b in edges:
  p,q=pixel(pos[a]),pixel(pos[b]);vals=[round(sample(p[0]*(1-t)+q[0]*t,p[1]*(1-t)+q[1]*t),1)for t in (.25,.5,.75)]
  visible.append({'edge':[a,b],'sample_luma':vals,'visible':sum(v>54 for v in vals)>=2})
 assert all(v['visible'] for v in visible),(name,[v for v in visible if not v['visible']])
 report[name]={'edges_expected':len(edges),'edges_visible':sum(v['visible'] for v in visible),'result':'PASS','detail':visible}
 image.save(root/'previews'/f'{name}_frame0.png')
(root/'QA_first_frame.json').write_text(json.dumps(report,indent=2));print({k:(v['edges_visible'],v['edges_expected']) for k,v in report.items()})
