from pathlib import Path
import ast, json, math, re, subprocess, hashlib, os
here=Path(__file__).parent
src=here/'dijkstra_catedra.py'
pdf=Path(os.environ.get('INTELLECTA_CLASE3_PDF',here.parent/'Clase 3 - Árboles, algoritmos  y grafos ponderados.pdf'))
tree=ast.parse(src.read_text());namespace={}
selected=[]
for n in tree.body:
    if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in {'P','W'} for t in n.targets):selected.append(n)
    if isinstance(n,ast.FunctionDef) and n.name=='trace':selected.append(n)
exec(compile(ast.Module(body=selected,type_ignores=[]),str(src),'exec'),namespace)
P=namespace['P'];W=namespace['W'];L,Pred,steps=namespace['trace']()
p26=subprocess.check_output(['pdftotext','-f','26','-l','26','-layout',str(pdf),'-'],text=True)
triples=[tuple(map(int,t)) for t in re.findall(r'\((\d+),\s*(\d+),\s*(\d+)\)',p26)]
assert W=={(u,v):w for u,v,w in triples} and len(triples)==11
assert set(P)==set(range(1,8)) and all(w>=0 for w in W.values())
# Independently enumerate ALL simple source/goal paths.
def paths(u,t,visited=(),cost=0):
    path=(*visited,u)
    if u==t:
        yield cost,path
        return
    for (a,b),w in W.items():
        v=b if a==u else a if b==u else None
        if v is not None and v not in path:yield from paths(v,t,path,cost+w)
simple=sorted(paths(1,7))
assert simple[0]==(48,(1,2,5,3,4,7))
assert simple[1]==(50,(1,2,5,7)) or simple[1][0]==50
assert (50,(1,3,4,7)) in simple
# Validate actual explicitly transcribed course trace pages 17–22
I=math.inf
expected=[
 (1,[(2,13,I,13,True),(3,30,I,30,True)]),
 (2,[(4,50,I,63,True),(5,10,I,23,True)]),
 (5,[(3,5,30,28,True),(4,45,63,68,False),(6,41,I,64,True),(7,27,I,50,True)]),
 (3,[(4,9,63,37,True)]),
 (4,[(7,11,50,48,True)]),
 (7,[(6,32,64,80,False)])]
assert [(u,e) for u,e,*_ in steps]==expected
old={n:0 if n==1 else I for n in P}; pred={n:None for n in P};S=set()
for u,events,after,pred_after in steps:
    assert old[u]==min(old[x] for x in set(P)-S)
    S.add(u)
    neighbor_costs={}
    for (a,b),w in W.items():
        v=b if a==u else a if b==u else None
        if v is not None and v not in S:neighbor_costs[v]=w
    assert {v:w for v,w,*_ in events}==neighbor_costs
    for v,w,before,cand,c in events:
        assert old[v]==before and old[u]+w==cand and c==(cand<before)
        if c:old[v]=cand;pred[v]=u
    assert old==after and pred==pred_after
    for n in S:assert old[n]==min(c for c,_ in paths(1,n))
assert S=={1,2,3,4,5,7} and L[6]==64 and Pred[6]==5
chain=[7]
while Pred[chain[-1]] is not None:chain.append(Pred[chain[-1]])
assert chain==[7,4,3,5,2,1]
report={'status':'PASS',
 'material_privado':{'nombre':pdf.name,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'verificacion':'p.16 grafo; pp.17–22 etiquetas y relajaciones; p.23 predecesores; pp.24–26 código y resultado; 11 aristas exactas contrastadas visualmente y mediante código PDF p.26'},
 'fuente_teorica':'MIT OCW 6.006, Lecture 13: Dijkstra, https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-13-dijkstra/',
 'vertices':list(P),'aristas':triples,'orden_fijacion':[u for u,*_ in steps], 'L':L,'P':Pred,
 'relajaciones':sum(len(x[1]) for x in steps),'relajaciones_sin_cambio':2,
 'v6':'L=64 provisional: no integrado en S al terminar',
 'rutas_simples_enumeradas':len(simple),'camino_minimo':list(reversed(chain)), 'peso_minimo':48,
 'comparacion':{'v1_v3_v4_v7':50,'v1_v2_v5_v3_v4_v7':48}}
(here/'QA_Dijkstra_catedra_preliminar.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False,indent=2))
