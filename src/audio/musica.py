"""Cortina original v0.8: electrónica luminosa, 116 BPM, sin muestras externas."""
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d

BPM = 116


def cortina(n, sr=24000, bpm=BPM):
    if n <= 0 or sr < 8000 or bpm <= 0:
        raise ValueError('Parámetros musicales inválidos')
    beat = 60 / bpm
    bar = 4 * beat
    audio = np.zeros(n, dtype=np.float64)
    rng = np.random.default_rng(8126)
    # Cmaj9, Gadd9/B, Fmaj7, Gsus4: centro tonal mayor y movimiento ascendente.
    chords = ((48, 60, 64, 67, 74), (47, 55, 62, 67, 69),
              (41, 57, 60, 64, 65), (43, 55, 60, 62, 67))

    def add(start, dur, sound):
        a = round(start * sr)
        b = min(n, a + round(dur * sr))
        if b > a:
            x = np.arange(b-a) / sr
            audio[a:b] += sound(x)

    def tone(note, x):
        p = 2*np.pi*440*2**((note-69)/12)*x
        return np.sin(p) + .20*np.sin(2*p) + .06*np.sin(3*p)

    for j, start in enumerate(np.arange(0, n/sr, bar)):
        chord = chords[j % len(chords)]
        # Capa armónica corta y aireada, sin ocupar continuamente el habla.
        for off in (0, 1.5, 2.5):
            add(start+off*beat, 1.4*beat, lambda x, c=chord: .035*sum(tone(k,x) for k in c[1:])*np.clip(x/.025,0,1)*np.exp(-x*4))
        # Bajo sincopado y arpegio de ataque suave, con variación por compás.
        for off in (0, 1.5, 2, 3.5):
            add(start+off*beat, .48*beat, lambda x, k=chord[0]: .24*tone(k,x)*np.clip(x/.015,0,1)*np.exp(-x*8))
        for k, off in enumerate((.5, 1, 1.75, 2.5, 3, 3.75)):
            note = chord[1+((k+j)%4)] + (12 if k in (2,5) else 0)
            add(start+off*beat, .65*beat, lambda x, note=note: .095*tone(note,x)*np.clip(x/.012,0,1)*np.exp(-x*11))
        # Bombo suave y percusión sintética breve. Sin muestras ni voces.
        for off in (0, 2, 3.5):
            add(start+off*beat, .20, lambda x: .22*np.sin(2*np.pi*(52*x+1.1*(1-np.exp(-x*38))))*np.clip(x/.006,0,1)*np.exp(-x*23))
        for off in (1, 3):
            add(start+off*beat, .10, lambda x: .047*rng.standard_normal(len(x))*np.clip(x/.004,0,1)*np.exp(-x*46))
        for off in (.5, 1.5, 2.5, 3.5):
            add(start+off*beat, .045, lambda x: .018*rng.standard_normal(len(x))*np.exp(-x*100))
    t = np.arange(n)/sr
    audio *= np.minimum(np.clip(t/.35,0,1), np.clip((n/sr-t)/.9,0,1))
    return (audio/max(np.sqrt(np.mean(audio**2)),1e-9)).astype(np.float32)


def mezclar(voz, sr=24000):
    voz = np.asarray(voz, dtype=np.float32)
    if voz.ndim != 1 or not len(voz) or not np.isfinite(voz).all():
        raise ValueError('Voz inválida')
    k = sr//100
    pad = (-len(voz)) % k
    rms = np.sqrt(np.mean(np.pad(voz,(0,pad)).reshape(-1,k)**2,axis=1))
    actividad = maximum_filter1d((rms>.012).astype(float),size=31)
    duck = uniform_filter1d(actividad,size=15)
    ganancia = np.interp(np.arange(len(voz))/k,np.arange(len(duck)),.025-.016*duck)
    musica = cortina(len(voz),sr)*ganancia
    mezcla = voz+musica
    factor = min(1,.88/max(float(np.max(abs(mezcla))),1e-9))
    return (mezcla*factor).astype(np.float32),(musica*factor).astype(np.float32)
