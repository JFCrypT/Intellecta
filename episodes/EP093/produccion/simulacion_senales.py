"""Ejemplos numéricos de Lissajous y sonificación. No genera audio."""
import numpy as np

def lissajous():
    t = np.linspace(0,.02,2000)
    x = np.cos(2*np.pi*100*t)
    y = np.cos(2*np.pi*150*t)
    return t,x,y

def sonificacion():
    fs = 8000
    t = np.arange(fs)/fs
    T = 20+10*t
    f = 400+20*(T-20)
    # theta[-1]=0: acumulación desde primera muestra
    theta = 2*np.pi*np.cumsum(f)/fs
    y = .2*np.sin(theta)
    return t,T,f,theta,y

if __name__ == '__main__':
    t,x,y=lissajous()
    assert np.allclose([x[0],y[0]],[x[-1],y[-1]])
    t,T,f,theta,y=sonificacion()
    assert len(y)==8000 and np.isclose(f[-1],599.975)
    assert np.allclose(np.diff(np.r_[0,theta])*8000/(2*np.pi),f)
    print('PASS: periodo común 20 ms; 8000 muestras; f final 599.975 Hz')
