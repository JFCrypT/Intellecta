"""Final ES001, exact approved Manim construction retimed to voice."""
import json,os
from pathlib import Path
from manim import *
import preview
from preview import MarsPreview
config.frame_width=9
config.frame_height=16
config.pixel_width=int(os.environ.get("MARS_WIDTH","1080"))
config.pixel_height=int(os.environ.get("MARS_HEIGHT","1920"))
config.frame_rate=int(os.environ.get("MARS_FPS","30"))
def packet(p,c=preview.C,r=.13):
    return Sphere(center=p,radius=r,resolution=(5,8),checkerboard_colors=[c,c],fill_opacity=1,stroke_width=.06,stroke_color=c)
preview.packet=packet
class MarsFinal(MarsPreview):
    def setup(self):
        super().setup();self._index=0
        t=json.loads(Path(os.environ.get('INTELLECTA_TIMELINE',str(Path(__file__).parent/'final/TIMELINE.json'))).read_text())
        self._dur=[n/t['fps'] for n in t['animation_frames']]
    def play(self,*args,**kwargs):
        if self._index>=len(self._dur):raise RuntimeError('animation count differs from approved preview')
        kwargs['run_time']=self._dur[self._index];self._index+=1
        return super().play(*args,**kwargs)
    def begin_ambient_camera_rotation(self,rate=0.02,about='theta'):
        return super().begin_ambient_camera_rotation(rate=rate*.42,about=about)
    def construct(self):
        super().construct()
        assert self._index==len(self._dur),self._index
