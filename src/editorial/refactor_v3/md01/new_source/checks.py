from graphs import *
from collections import Counter,deque
from itertools import combinations
import json
checks=[]
def verify(label,condition,detail):
 assert condition,(label,detail)
 checks.append({'test':label,'result':'PASS','detail':detail})
def canon(edges):return [tuple(sorted(e)) for e in edges]
def deg(edges):return Counter(v for e in edges for v in e)
def distance(pos,edges,start):
 adj={v:set() for v in pos}
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 ds={start:0};Q=deque([start])
 while Q:
  a=Q.popleft()
  for b in adj[a]-ds.keys():ds[b]=ds[a]+1;Q.append(b)
 return ds
def route_check(route,edges):return all(e in canon(edges) for e in canon(zip(route,route[1:])))
def trail(route):return len(set(canon(zip(route,route[1:]))))==len(route)-1
def path(route):return len(set(route))==len(route)
verify('p20 exact simple degree sequence', [deg(SE)[i] for i in range(1,11)]==[5,5,2,2,3,2,2,3,2,0],dict(deg(SE)))
verify('p20 |V|,|E| and handshaking', len(simple)==10 and len(SE)==13 and sum(deg(SE).values())==26,[len(simple),len(SE),sum(deg(SE).values())])
verify('p23 exact multigraph degree sequence',len(ME)==12 and [deg(ME)[i] for i in range(1,8)]==[3,4,4,5,2,4,2],dict(deg(ME)))
verify('p23 loops and multiplicity',Counter(canon(ME))[(1,3)]==3 and Counter(canon(ME))[(2,6)]==2 and Counter(canon(ME))[(4,4)]==1,repr(Counter(canon(ME))))
out=Counter(a for a,b in DE);inc=Counter(b for a,b in DE)
verify('p25 directed counts',len(DE)==9 and (out[1],inc[1],out[3],inc[3],out[4],inc[4])==(2,0,1,3,1,1) and sum(out.values())==sum(inc.values())==9,[dict(out),dict(inc)])
verify('p47 2-regular nonconnected',all(deg(RE)[v]==2 for v in reg) and len(distance(reg,RE,1))==4,[dict(deg(RE)),distance(reg,RE,1)])
verify('p48 K5 complete',len(list(combinations(complete,2)))==10,len(complete))
verify('p53 K4,3',len(bipart)==7 and 4*3==12,'4×3')
for i,r in enumerate(routes,1):
 verify(f'p30/31 C{i} is a legal sequence',route_check(r,WE),r)
verify('C1 simple and trail',trail(routes[0]) and path(routes[0]),routes[0])
verify('C2 repeats edge {7,8}',not trail(routes[1]) and Counter(canon(zip(routes[1],routes[1][1:]))) [(7,8)]==2,routes[1])
verify('C3 trail not simple',trail(routes[2]) and not path(routes[2]),routes[2])
verify('C4 closed trail not cycle',routes[3][0]==routes[3][-1] and trail(routes[3]) and not path(routes[3][:-1]),routes[3])
verify('C5 cycle',routes[4][0]==routes[4][-1] and path(routes[4][:-1]) and trail(routes[4]),routes[4])
verify('p32 BFS exact 7 distances',[distance(walk,WE,1)[i] for i in range(2,9)]==[3,3,2,1,2,1,2],distance(walk,WE,1))
verify('p37 Euler exact route',route_check(ER,EE) and trail(ER) and len(ER)-1==len(EE) and set(canon(zip(ER,ER[1:])))==set(canon(EE)),ER)
verify('p37 exactly two odd, graph connected',[v for v in sorted(euler) if deg(EE)[v]%2]==[3,5] and len(distance(euler,EE,1))==5,dict(deg(EE)))
verify('p39 exactly four odd, graph connected',[v for v in sorted(bad) if deg(BE)[v]%2]==[1,2,3,4] and len(distance(bad,BE,1))==6,dict(deg(BE)))
verify('p43 dodecahedron 20v,30e all degree 3',len(ham)==20 and len(HE)==30 and all(deg(HE)[v]==3 for v in ham) and len(distance(ham,HE,0))==20,dict(deg(HE)))
verify('p43 exact Sage Hamilton cycle',route_check(HC,HE) and HC[0]==HC[-1] and set(HC[:-1])==set(ham) and path(HC[:-1]),HC)
verify('p43 exact Sage Hamilton path',route_check(HP,HE) and path(HP) and set(HP)==set(ham),HP)
verify('Euler example Hamilton path',route_check([5,1,2,3,4],EE) and path([5,1,2,3,4]),[5,1,2,3,4])
r=[1,5,2,6,3,4,1]
verify('p39 has Hamiltonian cycle despite no Euler',route_check(r,BE) and path(r[:-1]) and set(r)==set(bad),r)
bow=[(1,2),(1,3),(2,3),(3,4),(4,5),(3,5)]
verify('Articulation counterexample δ≥2',min(deg(bow).values())==2 and len(distance({1:None,2:None,4:None,5:None},[(1,2),(4,5)],1))==2,dict(deg(bow)))
verify('Dirac non-necessity dodecahedron',min(deg(HE).values())==3 and 3<20/2 and route_check(HC,HE),'δ=3<10; explicit cycle')
print(json.dumps({'status':'PASS','checks':checks,'count':len(checks)},indent=2,ensure_ascii=False))
