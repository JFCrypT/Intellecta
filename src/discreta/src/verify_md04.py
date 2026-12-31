import networkx as nx,json
from pathlib import Path
g=nx.Graph();g.add_weighted_edges_from([('A','B',4),('A','C',1),('B','C',2),('B','D',1),('C','D',5),('D','E',3),('C','E',9)])
d,p=nx.single_source_dijkstra(g,'A');assert d=={'A':0,'C':1,'B':3,'D':4,'E':7};assert p['E']==list('ACBDE');assert nx.path_weight(g,list('ACE'),'weight')==10
for v in g:
 for q in nx.all_simple_paths(g,'A',v) if v!='A' else [['A']]:assert nx.path_weight(g,q,'weight')>=d[v]
h=nx.DiGraph();h.add_weighted_edges_from([('A','B',2),('A','C',5),('C','B',-4)]);assert nx.bellman_ford_path_length(h,'A','B')==1
out={'status':'PASS','course':'Clase 3 pp.4–26','sources':['Dijkstra, E. W. A note on two problems in connexion with graphs. Numerische Mathematik 1, 269–271 (1959), DOI:10.1007/BF01386390','MIT OCW 6.006 Introduction to Algorithms, Dijkstra shortest paths','NetworkX shortest paths dijkstra and bellman-ford reference'],'checks':['Independent networkx Dijkstra distances (0,3,1,4,7)','exact shortest route A-C-B-D-E','two-hop cost10','exhaustive all simple paths from A','negative weight example Bellman-Ford =1'],'note':'Use nonnegative weights only for Dijkstra; no false guarantee with negative edge.'}
Path('output/MD04').mkdir(parents=True,exist_ok=True);Path('output/MD04/QA_TEORICA.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('PASS',len(out['checks']))
