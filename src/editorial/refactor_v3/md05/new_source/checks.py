from model import *
import json
from collections import Counter
from math import ceil,log
checks=[]
def chk(name,test,detail):
 assert test,(name,detail);checks.append({'test':name,'status':'PASS','detail':detail})
def keyset(E):return {frozenset(e) for e in E}
def comp(pos,E):
 remain=set(pos);res=[]
 while remain:
  seen={next(iter(remain))}
  while True:
   grown=seen|{v for u,v in E if u in seen}|{u for u,v in E if v in seen}
   if grown==seen:break
   seen=grown
  remain-=seen;res.append(seen)
 return res
def forest(pos,E):
 # independent union-find to detect cycle
 par={v:v for v in pos}
 def find(v):
  while par[v]!=v:v=par[v]
  return v
 for u,v in E:
  a,b=find(u),find(v)
  if a==b:return False
  par[a]=b
 return True
def leaf(E):return set(v for u,v in E)-set(u for u,v in E)
def rooted_levels(pos,E,r):
 d={r:0}
 while len(d)<len(pos):
  old=len(d)
  for a,b in E:
   if a in d and b not in d:d[b]=d[a]+1
  assert len(d)>old
 return d
chk('p29 exact tree',len(T)==8 and len(TE)==7 and len(comp(T,TE))==1 and forest(T,TE),TE)
for e in TE:
 sub=[a for a in TE if a!=e];chk('every edge is bridge: '+str(e),len(comp(T,sub))==2 and forest(T,sub),[sorted(x) for x in comp(T,sub)])
chk('p29 after deleting v4-v7',len([e for e in TE if e!=(4,7)])==6 and len(comp(T,[e for e in TE if e!=(4,7)]))==2,[4,7])
extra=TE+[(5,6)]
chk('p29 cycle after addition',not forest(T,extra) and all(frozenset(e) in keyset(extra) for e in zip(CYCLE,CYCLE[1:])) and len(set(CYCLE[:-1]))==len(CYCLE)-1,CYCLE)
chk('unique cycle rank after addition',len(extra)-len(T)+len(comp(T,extra))==1,len(extra)-len(T)+len(comp(T,extra)))
chk('p30 counterexample 9v/8e disconnected with cycle',len(N)==9 and len(NE)==8 and len(comp(N,NE))==2 and not forest(N,NE),NE)
chk('p31 exact forest',len(F)==15 and len(FE)==13 and forest(F,FE) and len(comp(F,FE))==2,FE)
d=rooted_levels(R,RE,8);chk('p35 root v8 and four leaves',set(leaf(RE))=={3,6,5,2} and max(d.values())==3 and set(u for u,v in RE)=={8,1,7,4},d)
chk('root orientation preserves p29 topology',keyset(RE)==keyset(TE),RE)
chk('p37 binary topology and height',len(B)==10 and len(BE)==9 and max(Counter(u for u,v in BE).values())==2 and max(rooted_levels(B,BE,1).values())==3,BE)
chk('p38 3-ary not full',len(M11)==11 and len(ME11)==10 and Counter(u for u,v in ME11)[4]==1 and max(Counter(u for u,v in ME11).values())==3,ME11)
cnt=Counter(u for u,v in ME)
chk('p39 ternary full',len(M)==13 and len(ME)==12 and len(cnt)==4 and set(cnt.values())=={3},dict(cnt))
chk('p39 V=mR+1',len(M)==3*len(cnt)+1,len(M))
chk('p39 H=(m−1)R+1',len(leaf(ME))==(3-1)*len(cnt)+1==9,sorted(leaf(ME)))
for name,pos,e,m in [('ternary full',M,ME,3),('binary',B,BE,2),('p42a',U,UE,2),('p42b',V,VE,2),('p42c',PER,PERE,2)]:
 d=rooted_levels(pos,e,1);h=max(d.values());H=len(leaf(e))
 chk(name+' bound',H<=m**h and h>=ceil(log(H,m)),{'H':H,'h':h,'m':m})
d=rooted_levels(U,UE,1);chk('p42a unbalanced',set(d[v] for v in leaf(UE))=={2,4},d)
d=rooted_levels(V,VE,1);chk('p42b balanced',set(d[v] for v in leaf(VE))=={4},d)
d=rooted_levels(PER,PERE,1);chk('p42c perfect',max(d.values())==3 and len(PER)==15 and len(leaf(PERE))==8==2**3,d)
chk('p39 full balanced equality',max(rooted_levels(M,ME,1).values())==ceil(log(len(leaf(ME)),3))==2,'H=9,m=3,h=2')
chk('p45 original graph',len(G)==10 and len(GE)==16 and len(comp(G,GE))==1,GE)
for i,tree in enumerate([GT1,GT2]):
 chk('p45 recubridor '+str(i+1),len(tree)==9 and keyset(tree)<=keyset(GE) and forest(G,tree) and len(comp(G,tree))==1,tree)
b,bp,be=bfs(BFS,BFSE,1)
f,fp,fe=dfs(DFS,DFSE,1)
chk('p58–61 BFS order exact',b==[1,2,3,4,8,5,7,9,6,10,11],b)
chk('p58–61 BFS edges exact',[(bp[v],v) for v in b[1:]]==[(1,2),(1,3),(1,4),(2,8),(4,5),(4,7),(8,9),(5,6),(7,10),(6,11)],bp)
chk('p50–54 DFS order exact',f==[1,3,2,4,5,6,7,8,9,10,11],f)
chk('p50–54 DFS edges diagram exact (errata p53/54)',[(fp[v],v) for v in f[1:]]==[(1,3),(3,2),(3,4),(4,5),(5,6),(6,7),(6,8),(8,9),(9,10),(9,11)],fp)
chk('p53 erroneous edge not present',frozenset([10,11]) not in keyset(DFSE) and frozenset([9,11]) in keyset(DFSE),'correct parent for 11 = 9')
for name,pos,E,p in [('BFS',BFS,BFSE,bp),('DFS',DFS,DFSE,fp)]:
 tree=[(u,v) for v,u in p.items() if u is not None];chk(name+' covering tree valid',len(tree)==len(pos)-1 and forest(pos,tree) and keyset(tree)<=keyset(E) and len(comp(pos,tree))==1,tree)
# Independent BFS distances via repeated relaxation over all edges.
dist={v:(0 if v==1 else 100)for v in BFS}
for _ in BFS:
 for u,v in BFSE:dist[v]=min(dist[v],dist[u]+1);dist[u]=min(dist[u],dist[v]+1)
for v in BFS:
 c=0;u=v
 while bp[u] is not None:c+=1;u=bp[u]
 chk('BFS shortest distance v'+str(v),dist[v]==c,c)
_,p2,_=dfs(BFS,BFSE,1)
chk('same p58 graph gives different BFS/DFS tree',keyset([(u,v) for v,u in bp.items() if u is not None])!=keyset([(u,v) for v,u in p2.items() if u is not None]),p2)
manual={'pre':[1,3,6,9,10,2,5,4,8,7],'in':[9,6,10,3,1,5,2,8,4,7],'post':[9,10,6,3,5,8,7,4,2,1]}
for method,seq in manual.items():
 chk('p37 ordered '+method,order(1,method)==seq and set(seq)==set(B),seq)
 for u,v in zip(seq,seq[1:]):
  rt=route(B,BE,u,v);chk(method+' actual cursor route '+str(u)+'→'+str(v),all(frozenset(e) in keyset(BE) for e in zip(rt,rt[1:])),rt)
print(json.dumps({'status':'PASS','count':len(checks),'checks':checks},indent=2,ensure_ascii=False))
