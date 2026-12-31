import itertools,numpy as np
V='ABCDEF';EDGES=['AB','BC','CD','DE','EF','AC','BE','CF'];E={frozenset(x)for x in EDGES}
def valid(path):return len(path)==6 and set(path)==set(V) and all(frozenset([a,b])in E for a,b in zip(path,path[1:]))
PATHS=[''.join(x) for x in itertools.permutations(V)if valid(x)]
def ster(w,r=2.4):
 a,b=w.real,w.imag;q=abs(w)**2
 return r*np.array([2*a,2*b,q-1])/(1+q)
