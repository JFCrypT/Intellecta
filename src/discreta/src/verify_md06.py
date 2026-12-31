import networkx as nx,itertools,json
from pathlib import Path
G=nx.Graph();G.add_weighted_edges_from([('A','B',4),('A','C',3),('B','C',2),('B','D',5),('C','D',6),('C','E',7),('D','E',1),('B','E',8)])
r=[]
for alg in ['prim','kruskal']:
 T=nx.minimum_spanning_tree(G,algorithm=alg);assert nx.is_tree(T) and T.size(weight='weight')==11;r.append(set(map(frozenset,T.edges)))
assert r[0]==r[1]==set(map(frozenset,[('D','E'),('B','C'),('A','C'),('B','D')]))
weights=[]
for es in itertools.combinations(G.edges,4):
 h=nx.Graph();h.add_nodes_from(G);h.add_edges_from(es)
 if nx.is_tree(h):weights.append(sum(G[u][v]['weight']for u,v in es))
assert min(weights)==11
assert nx.shortest_path_length(G,'A','B',weight='weight')==4 and nx.shortest_path_length(nx.minimum_spanning_tree(G),'A','B')==2
assert nx.shortest_path_length(nx.minimum_spanning_tree(G),'A','B',weight='weight')==5
q={'status':'PASS','course':'Clase 3 pp.63–70','sources':['MIT 6.046J Design and Analysis of Algorithms Lecture 4 minimum spanning trees https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2012/bb54568c86c60d86b25e9c1111470384_MIT6_046JS12_lec04.pdf','https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.tree.mst.minimum_spanning_tree.html','Diestel Graph Theory 6e §1.5'],'checks':['Prim/Kruskal NetworkX exact same optimal edges and cost11','exhaustive spanning trees minimum11','MST vs shortest path A-B 5 vs 4','connected 5 vertices 4 edges','Kruskal rejects cycle AB, greedy cut correct'],'note':'Prim standard starts arbitrary vertex, class variant starts global lightest edge compatible with MST. No weights nonnegative precondition; connected graph; forest for disconnected.'}
Path('output/MD06').mkdir(parents=True,exist_ok=True);Path('output/MD06/QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
