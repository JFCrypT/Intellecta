from manim import *
from src.style import *
from src.graphs import graph_shapes
import os,importlib
MODULE=os.environ.get('MD_MODULE','md01')
DATA=importlib.import_module('cycles.'+MODULE)
def make(ep):
    class Episode(Scene):
        def construct(self):
            d=DATA.EPISODES[ep];n=len(d['scenes'])
            for i,sc in enumerate(d['scenes'],1):
                title,sub,formula,take,fn=sc
                self.clear()
                h=header(ep,i,n,d['title'],title,sub,formula,take);self.add(h)
                print('MARK',ep,i,'START',f'{self.time:.6f}',flush=True)
                if i==1:
                    if hasattr(DATA,'cover'):o=DATA.cover(ep)
                    else:
                        a,b,*_=graph_shapes(list('ABCD'),[('A','B'),('B','C'),('C','D'),('D','A'),('A','C')])
                        o=VGroup(a,b,label(d['question'],0,-3.4,30,AMBER))
                    self.add(o);self.wait(.50);self.play(FadeOut(o),run_time=.35)
                fn(self)
                self.wait(.40)
                print('MARK',ep,i,'END',f'{self.time:.6f}',flush=True)
    Episode.__name__=ep
    return Episode
for ep in DATA.EPISODES: globals()[ep]=make(ep)
