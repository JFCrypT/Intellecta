"""Cortina original procedural, sin muestras externas. Ducking por envolvente vocal."""
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d


def cortina(n, sr=24000, bpm=100):
    t=np.arange(n,dtype=np.float64)/sr
    beat=60/bpm; bar=4*beat
    audio=np.zeros(n)
    # Progresión Am(add9), Fmaj7, Cmaj7, Gsus2. Timbres suaves sin samples.
    chords=((45,57,60,64,71),(41,53,57,60,64),(48,55,59,64,67),(43,55,57,62,67))
    for j,start in enumerate(np.arange(0,n/sr,bar)):
        a=int(start*sr); b=min(n,int((start+bar+.35)*sr)); x=t[a:b]-start
        env=np.clip(x/.25,0,1)*np.clip((bar+.35-x)/.45,0,1)
        for k,note in enumerate(chords[j%4]):
            f=440*2**((note-69)/12)
            audio[a:b]+=env*(np.sin(2*np.pi*f*x+.13*k)+.18*np.sin(2*np.pi*f*2*x))*.14
    for j,start in enumerate(np.arange(0,n/sr,beat/2)):
        a=int(start*sr); b=min(n,a+int(.45*sr)); x=t[a:b]-start
        note=chords[int(start/bar)%4][1+j%4]+12
        f=440*2**((note-69)/12)
        audio[a:b]+=.24*np.sin(2*np.pi*f*x)*np.clip(x/.018,0,1)*np.exp(-x*10)
    # Pulso grave, sin percusión brillante.
    for start in np.arange(0,n/sr,beat):
        a=int(start*sr); b=min(n,a+int(.23*sr)); x=t[a:b]-start
        audio[a:b]+=.15*np.sin(2*np.pi*(53*x+1.7*(1-np.exp(-x*30))))*np.clip(x/.01,0,1)*np.exp(-x*20)
    fade=np.minimum(np.clip(t/.8,0,1),np.clip((n/sr-t)/1.2,0,1))
    audio*=fade
    return (audio/max(np.sqrt(np.mean(audio**2)),1e-9)).astype(np.float32)


def mezclar(voz,sr=24000):
    voz=np.asarray(voz,dtype=np.float32)
    if voz.ndim!=1 or not len(voz) or not np.isfinite(voz).all(): raise ValueError('Voz inválida')
    # Bloques de 10 ms, anticipación y liberación suavizadas; no comprimir la voz.
    k=sr//100; pad=(-len(voz))%k
    rms=np.sqrt(np.mean(np.pad(voz,(0,pad)).reshape(-1,k)**2,axis=1))
    actividad=maximum_filter1d((rms>.012).astype(float),size=31)
    duck=uniform_filter1d(actividad,size=15)
    ganancia=np.interp(np.arange(len(voz))/k,np.arange(len(duck)),.020-.012*duck)
    musica=cortina(len(voz),sr)*ganancia
    mezcla=voz+musica
    factor=min(1,.88/max(float(np.max(abs(mezcla))),1e-9))
    return (mezcla*factor).astype(np.float32),(musica*factor).astype(np.float32)
