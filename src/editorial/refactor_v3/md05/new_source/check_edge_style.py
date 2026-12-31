from md05_manim import *
from pathlib import Path
import json
report={}
for label,pos,E,directed in [('p29',T,TE,False),('p30',N,NE,False),('p31',F,FE,False),('p35',R,RE,True),('p37',B,BE,False),('p39',M,ME,False),('p42a',U,UE,False),('p42b',V,VE,False),('p42c',PER,PERE,False),('p45',G,GE,False),('p50',DFS,DFSE,False),('p58',BFS,BFSE,False)]:
 _,_,_,ls=graph(pos,E,directed=directed)
 for line in ls.values():
  assert line.get_fill_opacity()==0
  for op in [.66,1,.1,0]:
   line.set_stroke(opacity=op); assert line.get_fill_opacity()==0
 report[label]={'paths':len(E),'states':5,'result':'PASS'}
(Path(__file__).resolve().parent.parent/'QA_edge_style.json').write_text(json.dumps(report,indent=2));print(report)
