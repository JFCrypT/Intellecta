from robotica_corregida import *
import os, json
config.pixel_width=1080;config.pixel_height=1920;config.frame_rate=30
base_durations={'EP085':[3.083333,2.583334,2.583333,1.916667,2.416666,3.0], 'EP086':[2.833333,2.25,2.833333,2.416667,2.333333,2.416667],'EP087':[3.083333,2.833334,2.25,2.75,3.0,2.416666]}
# Durations and frame boundaries are generated from verified narration at 30fps.
class Master(RobotBase):
    factor=1.
    def play(self,*args,**kwargs):
        if 'run_time' in kwargs:kwargs['run_time']*=self.factor
        return super().play(*args,**kwargs)
    def wait(self,duration=1,**kwargs):
        return super().wait(duration*self.factor,**kwargs)
    def construct(self):
        plan=json.loads((SRC/'build'/self.ep/'final'/'plan.json').read_text())
        for i in range(1,7):
            a,b=plan['scene_bounds'][str(i)]
            target=(b-a)/30
            actual=self.time
            self.factor=max(0.5,(target-.55)/base_durations[self.ep][i-1])
            self.clear();self.add(plate(self.ep,i))
            if i==1:self.wait(.5)
            if (self.ep,i) in [('EP085',5),('EP086',6),('EP087',2),('EP087',6)]:self.code_scene(i)
            else:self.draw_scene(i)
            self.wait(.5)
            rem=b/30-self.time
            self.factor=1.
            if rem>=1/30-1e-6:super().wait(rem)
            end=self.time
            print(f'MASTER_MARK {self.ep} {i} {actual:.6f} {end:.6f} TARGET {a/30:.6f} {b/30:.6f}',flush=True)
            assert abs(end-b/30)<.07,(self.ep,i,end,b/30)
class EP085(Master):ep='EP085'
class EP086(Master):ep='EP086'
class EP087(Master):ep='EP087'
