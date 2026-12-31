"""Exact five-node dossier graph, plus the 11-node course example for QA."""
V=tuple("ABCDE")
W={("A","B"):4,("A","C"):3,("B","C"):2,("B","D"):5,("C","D"):6,("C","E"):7,("D","E"):1,("B","E"):8}
E=tuple(W)
TREE12=(("A","B"),("B","C"),("B","D"),("D","E"))
TREE15=(("A","B"),("A","C"),("C","E"),("D","E"))
MST=(("D","E"),("B","C"),("A","C"),("B","D"))
COURSE=[(1,2,2),(1,3,10),(1,4,17),(2,3,11),(2,8,1),(3,8,6),(3,4,20),(4,5,14),(4,7,6),(5,6,13),(6,7,3),(6,11,16),(7,8,10),(7,10,20),(8,9,13),(9,10,18),(10,11,17)]
def edge(u,v): return tuple(sorted((u,v)))
def wt(edges):return sum(W[e] for e in edges)
def cut(S):return sorted([e for e in E if (e[0] in S)!=(e[1] in S)],key=lambda e:(W[e],e))
def prim(root="A",initial_edge=None):
    S={root} if initial_edge is None else set(initial_edge)
    selected=[] if initial_edge is None else [initial_edge]
    steps=[]
    while len(S)<len(V):
        cand=cut(S); e=cand[0]; old=set(S)
        S.update(e); selected.append(e)
        steps.append((old,cand,e,set(S),wt(selected)))
    return selected,steps
def kruskal():
    comps={v:{v} for v in V};chosen=[];steps=[]
    for e in sorted(E,key=lambda e:(W[e],e)):
        a,b=e;accept=comps[a]!=comps[b]
        if accept:
            merged=comps[a]|comps[b]
            for v in merged:comps[v]=set(merged)
            chosen.append(e)
        partitions=sorted({tuple(sorted(c)) for c in comps.values()})
        steps.append((e,accept,partitions,wt(chosen)))
        if len(chosen)==len(V)-1:break
    return chosen,steps
