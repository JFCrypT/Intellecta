"""Single-head, single-block pedagogical decoder; fixed handpicked weights, not trained or a real vocabulary/tokenizer."""
import numpy as np
TOKENS=["¿","Tomamos"," café","?"," sí"," no"]
DISPLAY_IDS=[17,8,23,5,31,42]  # old teaching labels retained solely for audit; new visual uses compact IDs
INPUT_IDS=[0,1,2,3]           # explicit remapping to compact toy
E=np.array([[1.,0.],[-.1,1.],[1.,.8],[.7,0.],[.2,.3],[-.3,.5]])
P=np.array([[0.,0.],[.1,0.],[0.,.2],[.3,0.],[0.,.4]])
WQ=np.eye(2);WK=np.eye(2);WV=np.diag([2.,4.]);WO=np.eye(2)
W1=np.array([[1.,0.],[0.,1.]]);W2=np.diag([.5,.5])
# Output vocabulary 6, exactly same compact vocabulary as input. First four logits are -2,-1,-2,0.
# Last two approximately 2 and 1 from h, with untied projection and bias.
WOUT=np.array([[0.,0.,0.,0.,1.,1.],[0.,0.,0.,0.,-1.,0.]])
BOUT=np.array([-2.,-1.,-2.,0.,0.,0.])
EPS=1e-5
def softmax(z):
 ex=np.exp(z-np.max(z,axis=-1,keepdims=True));return ex/ex.sum(axis=-1,keepdims=True)
def layernorm(z):
 return (z-z.mean(axis=-1,keepdims=True))/np.sqrt(z.var(axis=-1,keepdims=True)+EPS)
def compute(ids=INPUT_IDS):
 X=E[ids]+P[:len(ids)]
 Q=X@WQ;K=X@WK;V=X@WV
 S=Q@K.T/np.sqrt(K.shape[-1])
 M=np.where(np.arange(len(ids))[None,:]<=np.arange(len(ids))[:,None],0.,-np.inf)
 A=softmax(S+M)
 O=A@V@WO
 R1=X+O;H1=layernorm(R1)
 F=np.maximum(H1@W1,0)@W2
 R2=H1+F;H2=layernorm(R2)
 Z=H2@WOUT+BOUT
 probs=softmax(Z[-1])
 return dict(X=X,Q=Q,K=K,V=V,S=S,M=M,A=A,O=O,R1=R1,H1=H1,F=F,R2=R2,H2=H2,Z=Z,probs=probs)
D=compute()
if __name__=="__main__":
 for k,v in D.items():print(k,np.round(v,5))
 print("CDF",D['probs'].cumsum(),"argmax",np.argmax(D['probs']))
