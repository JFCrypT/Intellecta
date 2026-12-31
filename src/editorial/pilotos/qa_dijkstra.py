import ast, json, math
from pathlib import Path
src=Path(__file__).with_name("dijkstra.py")
parsed=ast.parse(src.read_text())
ns={}
selected=[]
for node in parsed.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in {"P","W"} for t in node.targets):
        selected.append(node)
    if isinstance(node,ast.FunctionDef) and node.name=="compute_dijkstra":
        selected.append(node)
exec(compile(ast.Module(body=selected,type_ignores=[]),str(src),"exec"),ns)
W=ns["W"]
P=ns["P"]
assert all(w>=0 for w in W.values())
d,p,steps=ns["compute_dijkstra"]()
# independent exhaustive traversal of every simple source/target path.
def enum_paths(s,t,path=(),cost=0):
    path=(*path,s)
    if s==t:
        yield path,cost
        return
    for (a,b),w in W.items():
        nxt=b if a==s else a if b==s else None
        if nxt is not None and nxt not in path:
            yield from enum_paths(nxt,t,path,cost+w)
paths=sorted(enum_paths("A","E"),key=lambda q:q[1])
assert paths==[(("A","C","D","E"),9),(("A","B","E"),13)]
assert d=={k:min(cost for _,cost in enum_paths("A",k)) for k in P}
assert [s[0] for s in steps]==["A","C","D","B","E"]
old={k:0 if k=="A" else math.inf for k in P}
parents={k:None for k in P}
remaining=set(P)
events_total=0
for u,events,after,parent_after in steps:
    assert old[u]==min(old[k] for k in remaining)
    remaining.remove(u)
    expected=[]
    for (a,b),w in W.items():
        v=b if a==u else a if b==u else None
        if v in remaining:
            expected.append((v,w))
    assert sorted((v,w) for v,w,*_ in events)==sorted(expected)
    for v,w,pre,cand,changed in events:
        assert pre==old[v]
        assert cand==old[u]+w
        assert changed==(cand<pre)
        if changed:
            old[v]=cand;parents[v]=u
        events_total+=1
    assert after==old and parent_after==parents
route=["E"]
while p[route[-1]] is not None:route.append(p[route[-1]])
assert list(reversed(route))==["A","C","D","E"]
result={"status":"PASS","fuente":"MIT OCW 6.006 Spring 2020 Lecture 13 — Dijkstra, https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/lecture-13-dijkstra/","hipotesis":"grafo no dirigido con pesos no negativos","orden_fijados":[a for a,*_ in steps],"distancias":d,"predecesores":p,"relajaciones_validadas":events_total,"rutas_exhaustivas":paths,"camino_reconstruido":list(reversed(route))}
Path(__file__).with_name("QA_Dijkstra_preliminar.json").write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result,ensure_ascii=False,indent=2))
