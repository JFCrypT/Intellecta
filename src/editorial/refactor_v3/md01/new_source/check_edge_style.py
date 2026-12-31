"""Check edge paths do not acquire fill under any highlight/fade state."""
from md01_manim import *
from pathlib import Path
import json
report={}
for name,pos,edges,d in [('simple',simple,SE,False),('multi',multi,ME,False),('walk',walk,WE,False),('direct',direct,DE,True),('euler',euler,EE,False),('ham',ham,HE,False)]:
 g,ps,ds,ls=graph(pos,edges,directed=d)
 for l in ls.values():
  path=l[0] if isinstance(l,VGroup) else l
  assert path.get_fill_opacity()==0
  l.set_stroke(opacity=.62); assert path.get_fill_opacity()==0
  l.set_stroke(opacity=1); assert path.get_fill_opacity()==0
  l.set_color(A).set_stroke(width=6);assert path.get_fill_opacity()==0
  l.set_stroke(opacity=.08);assert path.get_fill_opacity()==0
 report[name]={'edge_paths':len(edges),'states_checked_per_path':5,'zero_fill':'PASS'}
(Path(__file__).resolve().parent.parent/'QA_edge_style.json').write_text(json.dumps(report,indent=2))
print(report)
