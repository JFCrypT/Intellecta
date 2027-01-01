"""Recreate checked EP085 scene-2 wording from two pre-existing takes.
Same Orpheus Rioplatense male voice. Exact phrase boundaries; no tempo change.
The two input WAVs are private authorized production assets.
"""
from pathlib import Path
import json,wave,hashlib
import numpy as np
P=Path(__file__).resolve().parent.parent
d=P/'voz/EP085';a=P.parent/'EP085/EP085/voice/voz_02.wav';b=d/'voz_02_43.wav'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(a)=='6848185fa39a5ad82ebf2fd6a5800f14f20271d3cb98e08fe41a3cb802a90864'
assert sha(b)=='3964ab3af8f33495c4653c5b5b510cccefab6b6c293d82d0a5a651ecacbac606'
def read(p):
 with wave.open(str(p),'rb') as f:
  assert f.getframerate()==24000 and f.getnchannels()==1 and f.getsampwidth()==2
  return np.frombuffer(f.readframes(f.getnframes()),'<i2').copy()
x=read(a)[:round(3.10*24000)];y=read(b)[round(5.15*24000):]
n=round(.025*24000);x[-n:]=(x[-n:]*np.linspace(1,0,n)).astype('<i2');y[:n]=(y[:n]*np.linspace(0,1,n)).astype('<i2')
z=np.concatenate([x,np.zeros(round(.17*24000),dtype='<i2'),y]);p=d/'voz_02_99.wav'
with wave.open(str(p),'wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(24000);f.writeframes(z.tobytes())
assert sha(p)=='a430f427574a1e99a08ee82fb67147833ced9365c1f6a9e082d9e652e870865a'
