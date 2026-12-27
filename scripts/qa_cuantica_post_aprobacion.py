from pathlib import Path
import hashlib,json,numpy as np
root=Path('build')
for path,ids in [('prev_bloch',{'EP061','EP062'}),('bloch',{'CS024'}),('bridge_v1',{'EP063'})]:
 d=root/path;n=0
 for f in json.loads((d/'manifest.json').read_text())['frames']:
  if f['id'] in ids:
   assert hashlib.sha256((d/f['file']).read_bytes()).hexdigest()==f['sha256'];n+=1
 print(path,n,'hashes')
I=np.eye(2);X=np.array([[0,1],[1,0]]);H=np.array([[1,1],[1,-1]])/np.sqrt(2)
# Independent construction using projectors rather than row permutation.
C=np.kron(np.diag([1,0]),I)+np.kron(np.diag([0,1]),X)
for g in [X,H,C]:
 np.testing.assert_allclose(g.T.conj()@g,np.eye(len(g)),atol=1e-15)
 np.testing.assert_allclose(g@g,np.eye(len(g)),atol=1e-15)
assert [np.argmax(C[:,i]) for i in range(4)]==[0,1,3,2]
phi=C@np.kron(H,I)@np.array([1,0,0,0])
p=np.abs(phi)**2
np.testing.assert_allclose(p,[.5,0,0,.5]);assert np.linalg.matrix_rank(phi.reshape(2,2))==2
rho=np.outer(phi,phi.conj()).reshape(2,2,2,2)
for a,b in ((0,2),(1,3)): np.testing.assert_allclose(np.trace(rho,axis1=a,axis2=b),I/2)
# Unconditioned local channel/no-signaling: dephase first qubit; marginal on second invariant.
p0=np.kron(np.diag([1,0]),I);p1=np.kron(np.diag([0,1]),I)
r=rho.reshape(4,4);r_deph=p0@r@p0+p1@r@p1
np.testing.assert_allclose(np.trace(r_deph.reshape(2,2,2,2),axis1=0,axis2=2),I/2)
assert np.allclose(np.diag(r_deph),p) and not np.allclose(r_deph,r) # same Z correlations, classical separable
Y=np.array([[0,-1j],[1j,0]])
rng=np.random.default_rng(2047)
for a,b in rng.uniform([0,0],[np.pi,2*np.pi],(300,2)):
 s=np.array([np.cos(a/2),np.exp(1j*b)*np.sin(a/2)])
 r0=np.array([np.vdot(s,M@s).real for M in [X,Y,np.diag([1,-1])]])
 np.testing.assert_allclose(r0,[np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)],atol=1e-15)
 np.testing.assert_allclose(np.linalg.norm(r0),1)
s=np.array([np.sqrt(3)/2,.5j]);np.testing.assert_allclose(np.abs(s)**2,[.75,.25])
assert [pow(2,i,7) for i in range(6)]==[1,2,4,1,2,4] and 5*7==35
assert [2**(k//2)**1 for k in [128,256]]==[2**64,2**128]
print('Independent numerical tests PASS: gates, Bell, no signalling, Bloch 300, Shor period and Grover exponents')
