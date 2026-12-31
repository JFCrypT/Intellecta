import numpy as np
import json
from pathlib import Path
SEED=20261227
N=200000
def constellation(k):
    gray=['0','1'] if k==2 else ['00','01','11','10']
    raw=np.array([-1,1]) if k==2 else np.array([-3,-1,1,3])
    levels=raw/np.sqrt(2 if k==2 else 10)
    c=np.array([x+1j*y for y in levels for x in levels])
    labels=np.array([[int(b) for b in gray[i]+gray[j]] for j in range(len(raw)) for i in range(len(raw))])
    return c,labels
def simulate(return_samples=False):
    rng=np.random.default_rng(SEED)
    data=[];samples={}
    for k in [2,4]:
        c,labels=constellation(k)
        idx=rng.integers(len(c),size=N)
        s=c[idx]
        for db in [0,2,4,6,8]:
            n0=1/(k*10**(db/10))
            n=np.sqrt(n0/2)*(rng.normal(size=N)+1j*rng.normal(size=N))
            r=s+n
            j=np.argmin(abs(r[:,None]-c)**2,1)
            errors=int(np.count_nonzero(labels[j]!=labels[idx]))
            data.append(dict(k=k,db=db,errors=errors,bits=N*k,ber=errors/(N*k)))
            if return_samples and db==6:samples[k]=(c,labels,idx[:128],s[:128],r[:128],j[:128],n0)
    return (data,samples) if return_samples else data
if __name__=='__main__':
    data=simulate();print([r['errors'] for r in data])
    orig=json.loads((Path(__file__).parent/'mc_ber_original.json').read_text())
    print("exact matches",data==orig)
