"""Monte Carlo reproducible: QPSK y 16-QAM, Gray cuadrada, AWGN coherente.
Sin FEC, sincronización perfecta, símbolos equiprobables, Es media=1.
Solo simulación numérica; no canal físico."""
import numpy as np
import json

def constellation(k):
    # Orden corresponde al gráfico: I varía primero; etiquetas Gray I,Q.
    levels = np.array([-1,1]) if k == 2 else np.array([-3,-1,1,3])
    gray = ['0','1'] if k == 2 else ['00','01','11','10']
    c = np.array([complex(i,q) for q in levels for i in levels])
    c /= np.sqrt(np.mean(abs(c)**2))
    labels = np.array([[int(b) for b in gray[i]+gray[j]]
                       for j in range(len(levels)) for i in range(len(levels))])
    return c,labels

def simulate():
    rng = np.random.default_rng(20261227)
    N = 200000
    results = []
    for k in (2,4):
        c, labels = constellation(k)
        idx = rng.integers(len(c), size=N)
        s = c[idx]
        for db in (0,2,4,6,8):
            n0 = 1/(k*10**(db/10))
            n = np.sqrt(n0/2)*(rng.normal(size=N) + 1j*rng.normal(size=N))
            r = s+n
            j = np.argmin(abs(r[:,None]-c)**2,1)
            errors = np.count_nonzero(labels[j]!=labels[idx])
            ber = np.mean(labels[j]!=labels[idx])
            results.append(dict(k=k,db=db,errors=int(errors),bits=N*k,ber=float(ber)))
    return results

if __name__ == '__main__':
    print(json.dumps(simulate(),indent=2))
