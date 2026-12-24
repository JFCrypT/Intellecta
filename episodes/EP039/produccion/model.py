import numpy as np
FS=256; N=256
t=np.arange(N)/FS
x=np.sin(2*np.pi*8*t)+.5*np.sin(2*np.pi*24*t)
def dft(a):
    n=np.arange(len(a));return np.exp(-2j*np.pi*np.outer(n,n)/len(a))@a
def fft(a):
    if len(a)==1:return np.array(a,dtype=complex)
    if len(a)&(len(a)-1):raise ValueError("radix 2 requires power of 2")
    e,o=fft(a[::2]),fft(a[1::2]);w=np.exp(-2j*np.pi*np.arange(len(e))/len(a))*o
    return np.concatenate([e+w,e-w])
X=fft(x);frequencies=np.fft.rfftfreq(N,1/FS);amplitude=abs(X[:N//2+1])/N;amplitude[1:-1]*=2
def verify():
    assert np.allclose(dft(x),X,atol=1e-10)
    assert np.allclose(X,np.fft.fft(x),atol=1e-10)
    assert np.allclose(np.fft.ifft(X).real,x,atol=1e-12)
    assert abs(amplitude[8]-1)<1e-12 and abs(amplitude[24]-.5)<1e-12
    assert max(amplitude[np.ones(len(amplitude),bool)&~np.isin(np.arange(len(amplitude)),[8,24])])<1e-12
    rng=np.random.default_rng(42)
    for k in range(1,8):
        a=rng.normal(size=2**k);assert np.allclose(fft(a),dft(a),atol=1e-10)
    return np.max(abs(np.fft.fft(x)-X))
if __name__=='__main__':print('DFT/FFT PASS',verify())
