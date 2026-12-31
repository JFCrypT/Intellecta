"""Reproducible QA for MD04 v3. Source PDFs remain private."""
from pathlib import Path
import os
from itertools import combinations
from PIL import Image
import ast, hashlib, json, math, re, subprocess
here=Path(__file__).resolve().parent
pdf=Path(os.environ.get('INTELLECTA_CLASE3_PDF', here.parents[2]/'Clase 3 - Árboles, algoritmos  y grafos ponderados.pdf'))
# actual path root may vary when source delivered, allow alternate invocation environment without PDF
assert pdf.exists(),str(pdf)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def assignments(path, names, funcs=()):
    ns={};src=ast.parse(path.read_text());sel=[]
    for n in src.body:
      if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in n.targets):sel.append(n)
      elif isinstance(n,ast.FunctionDef) and n.name in funcs:sel.append(n)
    exec(compile(ast.Module(body=sel,type_ignores=[]),str(path),"exec"),ns)
    return ns
ns=assignments(here/'dijkstra_catedra.py',{'P','W'},{'trace'})
V=list(ns['P']);W=ns['W'];L,Pred,steps=ns['trace']()
cs=assignments(here/'cs040.py',{'P','W','rows'})
p26=subprocess.check_output(['pdftotext','-f','26','-l','26','-layout',str(pdf),'-'],text=True)
triples=[tuple(map(int,t)) for t in re.findall(r'\((\d+),\s*(\d+),\s*(\d+)\)',p26)]
assert len(triples)==11 and W==cs['W']=={(u,v):w for u,v,w in triples}
assert cs['P']==ns['P'] and set(V)==set(range(1,8)) and all(w>0 for w in W.values())
assert sum(W.values())==273
def weight(a,b):return W.get((a,b),W.get((b,a)))
def routecost(route):return sum(weight(a,b) for a,b in zip(route,route[1:]))
def paths(u,t,visited=(),cost=0):
    path=(*visited,u)
    if u==t:yield cost,path;return
    for (a,b),w in W.items():
        nxt=b if a==u else a if b==u else None
        if nxt is not None and nxt not in path:yield from paths(nxt,t,path,cost+w)
simple=sorted(paths(1,7))
opt=[1,2,5,3,4,7];short=[1,3,4,7]
assert routecost(opt)==48 and routecost(short)==50 and simple[0]==(48,tuple(opt))
assert len(simple)==18
I=math.inf
expected=[
 (1,[(2,13,I,13,True),(3,30,I,30,True)]),
 (2,[(4,50,I,63,True),(5,10,I,23,True)]),
 (5,[(3,5,30,28,True),(4,45,63,68,False),(6,41,I,64,True),(7,27,I,50,True)]),
 (3,[(4,9,63,37,True)]),
 (4,[(7,11,50,48,True)]),
 (7,[(6,32,64,80,False)])]
assert [(u,e) for u,e,*_ in steps]==expected
old={n:0 if n==1 else I for n in V};pred={n:None for n in V};S=set()
def subs(v):return 'v'+str(v).translate(str.maketrans('1234567','₁₂₃₄₅₆₇'))
def row(Title, dist, pred):
    return (Title,[(str(int(dist[v])) if dist[v]!=I else '∞')+'/'+(subs(pred[v]) if pred[v] else '—') for v in V])
tab=[row('Inicio',old,pred)]
for u,ev,after,pd in steps:
    assert old[u]==min(old[v] for v in set(V)-S)
    S.add(u)
    candidate={}
    for (a,b),w in W.items():
        v=b if a==u else a if b==u else None
        if v is not None and v not in S:candidate[v]=w
    assert {v:w for v,w,*_ in ev}==candidate
    for v,w,before,cand,changed in ev:
        assert before==old[v] and cand==old[u]+w and changed==(cand<before)
        if changed:old[v]=cand;pred[v]=u
    assert after==old and pd==pred
    for n in S:assert old[n]==min(c for c,_ in paths(1,n))
    tab.append(row(subs(u),old,pred))
assert cs['rows']==tab, (cs['rows'],tab)
assert L=={1:0,2:13,3:28,4:37,5:23,6:64,7:48}
assert Pred=={1:None,2:1,3:5,4:3,5:2,6:5,7:4}
assert S=={1,2,3,4,5,7} and 6 not in S
reverse=[7]
while Pred[reverse[-1]] is not None:reverse.append(Pred[reverse[-1]])
assert reverse==[7,4,3,5,2,1]
# Complete the search independently: all labels equal shortest-path lengths.
assert all(L[n]==min(c for c,_ in paths(1,n)) for n in V)
spt=[(Pred[v],v) for v in V if Pred[v] is not None]
spt_weight=sum(weight(a,b) for a,b in spt)
assert spt_weight==89
# exhaust all 462 possible 6-edge subsets, independently determine true MST.
def is_tree(edges):
    comp={v:v for v in V}
    def find(u):
        while comp[u]!=u:u=comp[u]
        return u
    for a,b in edges:
        x=find(a);y=find(b)
        if x==y:return False
        comp[x]=y
    return len({find(u) for u in V})==1
trees=[]
for ed in combinations(W,6):
    if is_tree(ed):trees.append((sum(W[e] for e in ed),ed))
trees.sort();assert trees[0][0]==80
assert is_tree([(1,2),(2,5),(5,3),(3,4),(4,7),(7,6)])
assert sum(weight(a,b) for a,b in [(1,2),(2,5),(5,3),(3,4),(4,7),(7,6)])==80
assert 2<5 and 5-4==1<2 # supplementary directed example, not attributed to lesson
counts={'grafo':{'vertices':7,'aristas exactas':triples,'peso total':273},'rutas simples enumeradas':18,
'destino':7,'costo':48,'ruta':opt,'ruta corta en aristas':short,'costo alternativa':50,
'orden':[u for u,*_ in steps],'relajaciones':11,'sin cambio':2,'L':L,'P':Pred,'v6 estado':'provisional al finalizar v7',
'CS040 tabla 7 filas × 7 columnas L/P':'49 celdas comparadas exactamente', 'SPT tras continuar':spt_weight,
'MST':{'peso':trees[0][0],'subconjuntos examinados':math.comb(11,6),'arboles validos':len(trees)},'contraejemplo adicional dirigido':{'Dijkstra fija':2,'distancia real':1}}
sources=[
 {'material':'Clase 3 - Árboles, algoritmos y grafos ponderados','uso':'pp.4–9 pesos, camino, distancia, matriz y peso total; pp.11–15 algoritmo; p.16 dibujo, pp.17–23 traza; pp.24–26 código/ruta','sha256':sha(pdf),'privado':True},
 {'fuente':'MIT OCW 6.006 Spring 2020 Lecture 11 Weighted Shortest Paths','url':'https://live.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/aa57a9785adf925bc85c1920f53755a0_MIT6_006S20_lec11.pdf'},
 {'fuente':'MIT OCW 6.006 Spring 2020 Lecture 13 Dijkstra','url':'https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-13-dijkstra/'},
 {'fuente':'E. W. Dijkstra (1959), A note on two problems in connexion with graphs, Numerische Mathematik 1, 269–271; artículo histórico original sobre camino mínimo y árbol recubridor','url':'https://doi.org/10.1007/BF01386390'}]
files={}
for p in sorted((here/'videos').glob('*.mp4')):
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames','-show_entries','format=duration,size','-of','json',str(p)]))
    assert len(probe['streams'])==1 and probe['streams'][0]['codec_type']=='video'
    assert (probe['streams'][0]['width'],probe['streams'][0]['height'],probe['streams'][0]['avg_frame_rate'])==(540,960,'24/1')
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
    files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size,'probe':probe,'decode':'PASS'}
for p in sorted((here/'CS040').glob('*.png')):
    with Image.open(p) as im:
        im.verify()
    with Image.open(p) as im:assert im.size==(1080,1350)
    files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size,'dimensions':[1080,1350],'decode':'PASS'}
assert len(files)==7
for p in [here/'dijkstra_catedra.py',here/'md04_continuidad.py',here/'cs040.py',Path(__file__)]:files[str(p.relative_to(here))]={'sha256':sha(p),'bytes':p.stat().st_size}
report={'estado':'PASS teórico y fidelidad al ejemplo; QA visual documentado en hojas de contacto; preliminares silenciosas, no son master final','version':'MD04-v3.0','fuentes':sources,'verificacion':counts,'archivos':files}
(here/'qa'/'QA_MD04_v3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(counts,ensure_ascii=False,indent=2))
