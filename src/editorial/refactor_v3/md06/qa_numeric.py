"""Independent exact MST / cut / component audit; no reliance on animation states."""
from pathlib import Path
import json,itertools,networkx as nx
from network_data import V,W,E,TREE12,TREE15,MST,COURSE,prim,kruskal
G=nx.Graph();G.add_nodes_from(V);G.add_weighted_edges_from([(a,b,w) for (a,b),w in W.items()])
checks={}
def ck(name,ok):
 assert ok,name
 checks[name]="PASS"
def tree(es):
 h=nx.Graph();h.add_nodes_from(V);h.add_edges_from(es);return h
def cost(es):return sum(W[e] for e in es)
ck("dossier tree12 connected acyclic",nx.is_tree(tree(TREE12)) and cost(TREE12)==12)
ck("dossier tree15 connected acyclic",nx.is_tree(tree(TREE15)) and cost(TREE15)==15)
ck("MST given edges connected acyclic",nx.is_tree(tree(MST)) and cost(MST)==11)
poss=[(cost(es),es) for es in itertools.combinations(E,len(V)-1) if nx.is_tree(tree(es))]
ck("exhaustive all candidate trees",min(x[0] for x in poss)==11)
optimal=[es for c,es in poss if c==11]
ck("unique optimum here",len(optimal)==1 and set(optimal[0])==set(MST))
nx_p=nx.minimum_spanning_tree(G,algorithm="prim");nx_k=nx.minimum_spanning_tree(G,algorithm="kruskal")
ck("NetworkX Prim vs Kruskal",nx_p.size(weight="weight")==nx_k.size(weight="weight")==11 and set(map(frozenset,nx_p.edges))==set(map(frozenset,nx_k.edges))==set(map(frozenset,MST)))
ck("graph A–B shortest cost 4",nx.shortest_path_length(G,"A","B",weight="weight")==4)
ck("MST A–C–B path cost 5",nx.shortest_path(nx_p,"A","B")==["A","C","B"] and nx.shortest_path_length(nx_p,"A","B",weight="weight")==5)
forest=tree([("A","C"),("B","C"),("D","E")])
ck("original disconnected graph forest",nx.number_connected_components(forest)==2 and nx.is_forest(forest) and set(map(frozenset,nx.connected_components(forest)))=={frozenset("ABC"),frozenset("DE")})
def serialize_steps(steps):return [{"S_before":sorted(o),"cut":[{"edge":"".join(e),"w":W[e]} for e in cs],"choose":"".join(e),"S_after":sorted(n),"accumulated":a} for o,cs,e,n,a in steps]
def test_prim(root=None,edge=None):
 selected,steps=prim(root=root,initial_edge=edge)
 historical=set() if edge is None else {edge}
 for i,(old,cut,picked,new,acc) in enumerate(steps):
  # Independent cut construction with sets; no animation state involved.
  cut_ref={f for f in E if len(set(f)&old)==1}
  ck(f"Prim {root or edge} cut {i+1}",set(cut)==cut_ref and W[picked]==min(W[f] for f in cut_ref))
  historical.add(picked)
  ck(f"Prim {root or edge} adds one vertex and proper weight {i+1}",len(new-old)==1 and acc==cost(historical) and nx.is_forest(tree(historical)))
 ck(f"Prim {root or edge} correct final",set(selected)==set(MST) and cost(selected)==11)
 return selected,steps
p1,s1=test_prim("A"); p2,s2=test_prim(edge=("D","E"))
ck("Prim A sequence",p1==[("A","C"),("B","C"),("B","D"),("D","E")])
ck("course variant from cheapest global edge",p2==[("D","E"),("B","D"),("B","C"),("A","C")] and W[p2[0]]==min(W.values()))
k,ks=kruskal();h=tree([])
for i,(e,accept,parts,total) in enumerate(ks):
 a,b=e; pre=nx.has_path(h,a,b)
 ck(f"Kruskal step {i+1} accept iff no path",accept== (not pre))
 if accept:h.add_edge(a,b)
 ck(f"Kruskal step {i+1} components and cost",set(map(frozenset,parts))==set(map(frozenset,nx.connected_components(h))) and total==sum(W[tuple(sorted(f))] for f in h.edges) and nx.is_forest(h))
ck("Kruskal rejects AB and final BD",ks[3][0]==("A","B") and not ks[3][1] and ks[4][0]==("B","D") and ks[4][1] and set(k)==set(MST))
ck("Kruskal accepts n-1 edges and stops",len(k)==len(V)-1 and nx.is_tree(h))
# Class slide 68 exactly 11 vertices, 17 weighted edges.
C=nx.Graph();C.add_nodes_from(range(1,12));C.add_weighted_edges_from(COURSE)
ck("Clase 3 exact graph size",len(C)==11 and len(C.edges)==17)
ck("Clase 3 minimal 87 and maximal 159",nx.minimum_spanning_tree(C,algorithm="prim").size(weight="weight")==nx.minimum_spanning_tree(C,algorithm="kruskal").size(weight="weight")==87 and nx.maximum_spanning_tree(C).size(weight="weight")==159)
# Counterexample/test with ties and negative weights: algorithms still work and optima may differ.
H=nx.Graph();H.add_weighted_edges_from([("a","b",-2),("b","c",0),("a","c",0)])
ck("negative and tied weights accepted",nx.minimum_spanning_tree(H,algorithm="prim").size(weight="weight")==-2 and nx.minimum_spanning_tree(H,algorithm="kruskal").size(weight="weight")==-2)
ck("tie example two equal optima",len([z for z in itertools.combinations(H.edges,2) if sum(H[a][b]["weight"] for a,b in z)==-2])==2)
out={"status":"PASS","checks":checks,"assertions":len(checks),"enumerated_subsets":len(list(itertools.combinations(E,4))),"spanning_trees":len(poss),"minimum":11,"unique_optimum":True,"tree12":12,"tree15":15,"mst_path_AB":5,"graph_path_AB":4,"prim_A":serialize_steps(s1),"prim_course":serialize_steps(s2),"kruskal":[{"edge":"".join(e),"w":W[e],"accepted":a,"components":[list(p) for p in ps],"total":t} for e,a,ps,t in ks],"course_example":{"vertices":11,"edges":17,"minimum":87,"maximum":159}}
Path("qa").mkdir(exist_ok=True);Path("qa/qa_teorica.json").write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps(out,ensure_ascii=False,indent=2))
