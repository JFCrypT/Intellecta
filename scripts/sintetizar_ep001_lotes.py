"""Banco local de evaluación de inferencia por lote para Orpheus; no publica."""
import argparse, ctypes, json, os, time, wave
from pathlib import Path

import numpy as np
import llama_cpp as lc
from src.voz.orpheus import Orpheus, distribuir, recortar_silencio, BASE, RANGO, FIN, TASA

a=argparse.ArgumentParser()
a.add_argument('lineas',nargs='+',type=int)
a.add_argument('--destino',type=Path,default=Path('build/ep001/inicial'))
a.add_argument('--semilla',type=int,default=42)
a.add_argument('--hilos',type=int,default=2)
args=a.parse_args()
model=Path('build/voz/modelos')
tts=Orpheus(model/'model.gguf',model/'snac',hilos=args.hilos)
blocks=Path('episodes/EP001/produccion/guion.srt').read_text().strip().split('\n\n')
texts=[' '.join(b.splitlines()[2:]) for b in blocks]
ids=args.lineas
seqs=[]
for i in ids:
    text=texts[i-1]
    prompt=[128259,*tts.llm.tokenize(f'male: {text}'.encode(),add_bos=True),128009,128260,128261,128257]
    seqs.append({'i':i,'txt':text,'prompt':prompt,'codes':[],'pos':len(prompt),'rng':np.random.default_rng(args.semilla)})
params=lc.llama_context_default_params()
params.n_ctx=2048*len(seqs)
params.n_batch=256
params.n_ubatch=256
params.n_seq_max=len(seqs)
params.n_threads=args.hilos
params.n_threads_batch=args.hilos
ctx=lc.llama_init_from_model(tts.llm._model.model,params)
if not ctx: raise RuntimeError('No se pudo crear el contexto por lote')
batch=lc.llama_batch_init(256,0,1)
args.destino.mkdir(exist_ok=True,parents=True)
start=time.monotonic()

def decode(rows):
    if len(rows)>256: raise ValueError('Lote demasiado largo')
    batch.n_tokens=len(rows)
    for k,(tok,pos,idx,logits) in enumerate(rows):
        batch.token[k]=tok; batch.pos[k]=pos; batch.n_seq_id[k]=1; batch.seq_id[k][0]=idx; batch.logits[k]=logits
    st=lc.llama_decode(ctx,batch)
    if st!=0: raise RuntimeError(f'llama_decode: {st}')

def escoger(ptr, st):
    prev=st['codes']; lo=BASE+len(prev)%7*RANGO; hi=lo+RANGO
    if not ptr: raise RuntimeError('No se produjeron logits de esta secuencia')
    logits=np.ctypeslib.as_array(ptr,shape=(BASE+RANGO*7,))
    ls=logits[lo:hi].copy()
    toks=np.arange(lo,hi,dtype=int)
    if len(prev)>=28 and len(prev)%7==0:
        ls=np.append(ls,logits[FIN]); toks=np.append(toks,FIN)
    for j in set(prev[-64:]):
        if lo<=j<hi: ls[j-lo] = ls[j-lo] / 1.1 if ls[j-lo]>0 else ls[j-lo]*1.1
    best=np.argpartition(ls,-40)[-40:]
    best=best[np.argsort(ls[best])[::-1]]
    w=np.exp((ls[best]-ls[best[0]])/.5)
    cum=np.cumsum(w/w.sum())
    k=max(1,np.searchsorted(cum,.9,side='left')+1)
    k=min(k,max(1,int(np.sum(w>=.05*w[0]))))
    w=w[:k]
    return int(st['rng'].choice(toks[best[:k]],p=w/w.sum()))

def terminar(st):
    layers=distribuir(st['codes'])
    torch=tts.torch
    with torch.inference_mode():
        audio=tts.codec.decode([torch.tensor([arr],dtype=torch.long) for arr in layers]).squeeze().cpu().numpy()
    audio=recortar_silencio(audio)
    peak=float(np.max(np.abs(audio)))
    if not np.isfinite(peak) or peak<.001: raise RuntimeError('Audio inválido')
    audio*=.9/peak
    base=args.destino/f'voz_{st["i"]:02}'
    tmp=base.with_suffix('.part')
    with wave.open(str(tmp),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(TASA)
        w.writeframes(np.clip(audio*32767,-32767,32767).astype('<i2').tobytes())
    tmp.replace(base.with_suffix('.wav'))
    report=dict(texto=st['txt'],voz_solicitada='male',semilla=args.semilla,tokens=len(st['codes']),
                duracion_s=len(audio)/TASA,tiempo_s=round(time.monotonic()-start,2),
                pico=float(np.max(np.abs(audio))),fin_token=True,publicacion_permitida=False,
                motor='Orpheus inferencia por lote')
    base.with_suffix('.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False),flush=True)

try:
    rows=[]; active=[]
    for idx,s in enumerate(seqs):
        p=s['prompt']; rows.extend((tok,k,idx,int(k==len(p)-1)) for k,tok in enumerate(p))
        active.append((len(rows)-1,idx))
    decode(rows)
    for n in range(1051):
        rows=[]; new=[]
        for loc,i in active:
            s=seqs[i]
            tk=escoger(lc.llama_get_logits_ith(ctx,loc),s)
            if tk==FIN: terminar(s);continue
            if n==1050: print('Sin final de voz:',s['i'],flush=True);continue
            s['codes'].append(tk)
            new.append((len(rows),i))
            rows.append((tk,s['pos'],i,1)); s['pos']+=1
        if not rows: break
        decode(rows)
        active=new
        if n%100==0: print('paso',n+1,'activas',len(active),'s',round(time.monotonic()-start,2),flush=True)
finally:
    lc.llama_batch_free(batch);lc.llama_free(ctx)
