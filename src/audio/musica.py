"""Cortina original v0.9: electro-funk instrumental, groove y batería a 128 BPM."""
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d

BPM = 128


def cortina(n, sr=24000, bpm=BPM):
    if n <= 0 or sr < 8000 or bpm <= 0:
        raise ValueError('Parámetros musicales inválidos')
    beat=60/bpm; bar=4*beat; audio=np.zeros(n,dtype=np.float64)
    rng=np.random.default_rng(9206)
    # A mayor: I, IV, vi, V. Acordes cortos, sin colchones melancólicos.
    chords=((45,57,61,64,71),(50,57,62,66,69),(42,54,57,61,64),(40,56,59,64,66))
    def add(start,dur,sound):
        a=round(start*sr); b=min(n,a+round(dur*sr))
        if b>a:
            x=np.arange(b-a)/sr; audio[a:b]+=sound(x)
    def tone(note,x,kind='bass'):
        p=2*np.pi*440*2**((note-69)/12)*x
        if kind=='bass': return np.sin(p)+.32*np.sin(2*p)+.13*np.sin(3*p)+.06*np.sin(5*p)
        return np.sin(p)+.33*np.sin(2*p)*np.exp(-x*15)+.16*np.sin(3*p)*np.exp(-x*22)
    def env(x,attack,decay): return np.minimum(x/attack,1)*np.exp(-x*decay)
    def noise(x):
        z=rng.standard_normal(len(x)); return np.r_[0,np.diff(z)]*.5
    for j,start in enumerate(np.arange(0,n/sr,bar)):
        c=chords[j%4]; variation=j%8
        # Kick sólido y clap/snare en 2 y 4; hi-hats con acentos alternados.
        for off in (0,1.5,2,3.25) if variation%2==0 else (0,1,2.5,3.5):
            add(start+off*beat,.23,lambda x:.55*np.sin(2*np.pi*(48*x+1.65*(1-np.exp(-x*45))))*env(x,.003,19))
        for off in (1,3):
            add(start+off*beat,.16,lambda x:(.16*noise(x)+.11*np.sin(2*np.pi*178*x))*env(x,.002,25))
            add(start+off*beat+.014,.09,lambda x:.08*noise(x)*env(x,.002,36))
        for k in range(8):
            add(start+k*.5*beat,.065 if k%2==0 else .105,lambda x,k=k:(.055 if k%2 else .029)*noise(x)*env(x,.0015,35 if k%2 else 60))
        if variation in (3,7):
            for off in (3.5,3.75): add(start+off*beat,.075,lambda x:.075*noise(x)*env(x,.002,42))
        # Bajo sincopado, alternancia de fundamental, quinta y octava.
        for off,note,dur in ((0,c[0],.44),(.75,c[0]+12,.18),(1.5,c[0],.4),(2.25,c[0]+7,.22),(2.75,c[0],.2),(3.5,c[0]+12,.35)):
            add(start+off*beat,dur*beat,lambda x,note=note:.34*tone(note,x)*env(x,.006,5)*np.clip((x[-1]-x)/.018,0,1))
        # Stabs cortos de sintetizador, más movimiento y menos melodía sostenida.
        for off in (.5,1.75,2.5,3.75):
            add(start+off*beat,.22*beat,lambda x,c=c:.075*sum(tone(k,x,'pluck') for k in c[1:])*env(x,.006,13)*np.clip((x[-1]-x)/.015,0,1))
        # Motivo de respuesta discreto cada dos compases, variación al cierre de frase.
        if variation%2==1:
            for k,off in enumerate((.25,1.25,2.75)):
                note=c[2+(k%3)]+12
                add(start+off*beat,.18,lambda x,note=note:.095*tone(note,x,'pluck')*env(x,.006,20))
    t=np.arange(n)/sr
    audio*=np.minimum(np.clip(t/.08,0,1),np.clip((n/sr-t)/.45,0,1))
    return (audio/max(np.sqrt(np.mean(audio**2)),1e-9)).astype(np.float32)


def mezclar(voz,sr=24000,fondo=None):
    voz=np.asarray(voz,dtype=np.float32)
    if voz.ndim!=1 or not len(voz) or not np.isfinite(voz).all(): raise ValueError('Voz inválida')
    k=sr//100; pad=(-len(voz))%k
    rms=np.sqrt(np.mean(np.pad(voz,(0,pad)).reshape(-1,k)**2,axis=1))
    actividad=maximum_filter1d((rms>.012).astype(float),size=31)
    duck=uniform_filter1d(actividad,size=15)
    ganancia=np.interp(np.arange(len(voz))/k,np.arange(len(duck)),.036-.026*duck)
    if fondo is None:
        musica=cortina(len(voz),sr)*ganancia
    else:
        fondo=np.asarray(fondo,dtype=np.float32)
        if fondo.shape!=voz.shape or not np.isfinite(fondo).all():
            raise ValueError('La pista musical debe cubrir el montaje completo')
        nivel=float(np.sqrt(np.mean(fondo**2)))
        if nivel<.0001: raise ValueError('Pista musical silenciosa')
        t=np.arange(len(voz))/sr
        envolvente=np.minimum(np.clip(t/.15,0,1),np.clip((len(voz)/sr-t)/1.1,0,1))
        musica=(fondo/nivel)*np.interp(np.arange(len(voz))/k,np.arange(len(duck)),.026-.0172*duck)*envolvente
    mezcla=voz+musica; factor=min(1,.88/max(float(np.max(abs(mezcla))),1e-9))
    return (mezcla*factor).astype(np.float32),(musica*factor).astype(np.float32)
