import numpy as np
F=np.array([20.,100.,500.]);W=2*np.pi*F;TIM=np.linspace(0,.1,1001)
X=np.sin(np.outer(TIM,W)).sum(1)
def butter(fc,hp=False):
 s=1j*W;v=2*np.pi*fc;return (s*s if hp else v*v)/(s*s+np.sqrt(2)*v*s+v*v)
FILTERS={'PB':butter(50),'PA':butter(200,True),'PBand':butter(50,True)*butter(200),'RB':butter(50)+butter(200,True)}
def waveform(h):return np.imag(np.exp(1j*np.outer(TIM,W))@h)
def sphere(theta,phi,r=2.6):return np.array([r*np.sin(phi)*np.cos(theta),r*np.sin(phi)*np.sin(theta),r*np.cos(phi)])
def torus(u,v,R=2.,r=.70):return np.array([(R+r*np.cos(v))*np.cos(u),(R+r*np.cos(v))*np.sin(u),r*np.sin(v)])
CHEB=[(2.185263766663207,5.533892993822762),(.1964311882423792,1.2009170793719695)]
