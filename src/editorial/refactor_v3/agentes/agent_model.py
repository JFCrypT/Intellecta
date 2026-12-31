"""Exact approved code blocks extracted from repository storyboards plus simple demo loop.
The source is synthetic; no actual LLM or sensor, network or tool service.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent/'source/repo_approved'
def story(ep):return json.loads((ROOT/'episodes'/ep/'produccion/storyboard.json').read_text())
def lines(ep,i):return story(ep)['scenes'][i-1]['visual'][1]
def run(ep,i,ns):
 exec(compile('\n'.join(lines(ep,i)),f'{ep}:scene{i}','exec'),ns)
TEMPS=[22,24,26];LIMIT=25
def state_trace(xs=TEMPS):
 return [{"step":0,"samples":None,"mean":None,"maximum":None,"alert":None},
         {"step":1,"samples":list(xs),"mean":None,"maximum":None,"alert":None},
         {"step":2,"samples":list(xs),"mean":sum(xs)/len(xs),"maximum":None,"alert":None},
         {"step":3,"samples":list(xs),"mean":sum(xs)/len(xs),"maximum":max(xs),"alert":max(xs)>LIMIT}]
