import json, hashlib, pathlib, os, argparse
from src.voz.orpheus import Orpheus
ROOT=pathlib.Path(__file__).parent
a=argparse.ArgumentParser();a.add_argument('cues',nargs='+',type=int);a.add_argument('--seed',type=int,default=123);args=a.parse_args()
texts={
6:("Tomemos dos pulsos de amplitud unitaria que duran","Tomemos dos pulsos de amplitud unitaria que duran"),
11:("Así obtenemos una función triangular,","Así obtenemos una función triangular,"),
16:("Con la transformada de Laplás, obtenemos un producto.","Con la transformada de Laplace, obtenemos un producto."),
17:("Por ejemplo, en un circuito erre ce,","Por ejemplo, en un circuito RC,"),
19:("Calculá la convolución con un escalón de un voltio","Calculá la convolución con un escalón de un voltio"),
20:("y obtenés el voltaje en el capacitor.","y obtenés el voltaje en el capacitor."),
}
model=ROOT/'build/voz/modelos'
engine=Orpheus(model/'model.gguf',model/'snac',hilos=2)
out=ROOT/f'retakes_{args.seed}';out.mkdir(exist_ok=True)
for i in args.cues:
 speech,screen=texts[i];target=out/f'voz_{i:02}.wav';meta=out/f'voz_{i:02}.json'
 print('retake',i,speech,flush=True)
 r=engine.sintetizar(speech,target,max_tokens=800,semilla=args.seed,voz='male');r['texto_sintesis']=speech;r['texto']=screen;r['cue']=i;r['sha256']=hashlib.sha256(target.read_bytes()).hexdigest();meta.write_text(json.dumps(r,ensure_ascii=False,indent=2))
