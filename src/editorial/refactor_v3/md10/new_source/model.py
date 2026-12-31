AL='ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
PGRID=['ABCDE','FGHIK','LMNOP','QRSTU','VWXYZ']
PENC={c:f'{r}{k}'for r,row in enumerate(PGRID,1)for k,c in enumerate(row,1)};PENC['J']=PENC['I']
PDEC={v:k for k,v in PENC.items()if k!='J'};PDEC['24']='I/J'
def caesar(m,k):return ''.join(AL[(AL.index(c)+k)%27]for c in m.upper())
def repeatkey(k,n):
 k=k.upper()
 if not k or any(x not in AL for x in k):raise ValueError('Clave no vacía del alfabeto')
 return ''.join(k[i%len(k)]for i in range(n))
def vig(m,k,dec=False):
 m=m.upper();ks=repeatkey(k,len(m));sign=-1 if dec else 1
 return ''.join(AL[(AL.index(a)+sign*AL.index(b))%27]for a,b in zip(m,ks))
def poly(m):return [[PENC[c]for c in w]for w in m.upper().split()]
def polydec(words):return [''.join(PDEC[c]for c in w)for w in words]
