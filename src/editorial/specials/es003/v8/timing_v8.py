"""Narrative timing layer: the approved mathematical scenes breathe with the exact spoken timeline."""
import os,json
from pathlib import Path
from manim import *
BASE={'ES003v8Apertura':8.75,'S01Embed':5.458333,'S02Query':4.583333,'S03Mask':6.333333,'S04Values':5.75,'S05Block':5.5,'S06Logits':5.458333,'S07Choose':5.208333,'S08Repeat':4.0}
# Extra purposeful motion added to four of the base scenes (logical seconds before scaling).
EXTRA={'ES003v8Apertura':3.2,'S01Embed':.25,'S02Query':1.44,'S04Values':.65,'S05Block':.8,'S06Logits':1.2,'S08Repeat':1.65}
def targets():
 p=Path(os.environ.get('ES003_V8_TIMING',str(Path(__file__).with_name('timeline.json'))))
 if p.exists():return json.loads(p.read_text())
 return {}
class NarrativeTiming:
 def setup(self):
  super().setup()
  n=type(self).__name__;self.timing_scale=targets().get(n,BASE.get(n,5.0)+EXTRA.get(n,0))/(BASE.get(n,5.0)+EXTRA.get(n,0))
  self.wait_direction=1
 def play(self,*args,**kwargs):
  if 'run_time' in kwargs:kwargs['run_time']=max(.125,float(kwargs['run_time'])*self.timing_scale)
  return super().play(*args,**kwargs)
 def wait(self,duration=1,stop_condition=None,frozen_frame=None):
  # Never leave a long static plate. Gentle camera drift continues while the narration reads the current result.
  if stop_condition is not None or duration<.30:return super().wait(duration=duration*self.timing_scale,stop_condition=stop_condition,frozen_frame=frozen_frame)
  cam=self.renderer.camera
  ph=float(cam.get_phi());th=float(cam.get_theta())
  delta=(2.3*DEGREES)*self.wait_direction
  self.wait_direction*=-1
  return self.move_camera(phi=max(8*DEGREES,min(35*DEGREES,ph+delta)),theta=th+delta*.6,run_time=duration,rate_func=smooth)
