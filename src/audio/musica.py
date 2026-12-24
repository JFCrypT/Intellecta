"""Mezcla de pista existente autorizada y voz. No sintetiza música."""
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d

# Compatibilidad con los imports históricos; la cortina ya no forma parte
# del flujo operativo real. La pista se resuelve antes del montaje.
BPM = 128

def cortina(*args, **kwargs):
    raise RuntimeError("Cortina histórica desactivada: suministrar una pista autorizada.")

def mezclar(voz,sr=24000,fondo=None):
    voz=np.asarray(voz,dtype=np.float32)
    if voz.ndim!=1 or not len(voz) or not np.isfinite(voz).all(): raise ValueError('Voz inválida')
    k=sr//100; pad=(-len(voz))%k
    rms=np.sqrt(np.mean(np.pad(voz,(0,pad)).reshape(-1,k)**2,axis=1))
    actividad=maximum_filter1d((rms>.012).astype(float),size=31)
    duck=uniform_filter1d(actividad,size=15)
    if fondo is None:
        raise ValueError("Se requiere una pista existente y autorizada para el montaje con música.")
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
