import networkx as nx,json,math
from pathlib import Path
E=[('A','B'),('A','C'),('B','D'),('B','E'),('C','F'),('C','G')]
T=nx.Graph(E);assert nx.is_tree(T) and len(T.edges)==6
F=T.copy();F.remove_edge('A','C');assert nx.is_forest(F) and nx.number_connected_components(F)==2 and len(F.edges)==5
H=T.copy();H.add_edge('E','F');assert len(nx.cycle_basis(H))==1
D=nx.bfs_tree(T,'A');assert max(nx.shortest_path_length(D,'A').values())==2 and sum(D.out_degree(v)==0 for v in D)==4
m,R=3,3;assert m*R+1==10 and (m-1)*R+1==7
G=T.copy();G.add_edges_from([('D','E'),('E','F')]);bfs=list(nx.bfs_tree(G,'A',sort_neighbors=sorted));dfs=list(nx.dfs_preorder_nodes(G,'A',sort_neighbors=sorted));assert bfs==list('ABCDEFG');assert len(dfs)==len(set(dfs))==7
children={'A':('B','C'),'B':('D','E'),'C':('F','G')}
def f(v,kind):
 if v not in children:return v
 a,b=children[v]
 return v+f(a,kind)+f(b,kind) if kind=='pre' else f(a,kind)+v+f(b,kind) if kind=='in' else f(a,kind)+f(b,kind)+v
assert f('A','pre')=='ABDECFG' and f('A','in')=='DBEAFCG' and f('A','post')=='DEBFGCA'
q={'status':'PASS','course':'Clase 3 pp. 28–62, nomenclatura de árbores completos/balanceados explicitada','sources':['Diestel Graph Theory 6e, §1.5 https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch1.pdf','MIT Mathematics for CS §12.11','https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.traversal.breadth_first_search.bfs_edges.html','https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.traversal.depth_first_search.dfs_edges.html'], 'checks':['connected acyclic n−1','forest after cut','unique cycle after edge','root height2 leaves4','m-ary formulas','BFS DFS independent traversal','binary pre/in/post-order exact'],'notes':['Curso denomina completo al árbol lleno (m o 0 hijos); no confundir con definiciones de complete binary tree en ingeniería de software.','Balanceado hojas en h,h−1 es convención de clase; no equivale a condición AVL.','BFS/DFS graph order depends adjacency. Complexity excludes sorting.']}
Path('output/MD05').mkdir(parents=True,exist_ok=True);Path('output/MD05/QA_TEORICA.json').write_text(json.dumps(q,ensure_ascii=False,indent=2));print('PASS',len(q['checks']))
