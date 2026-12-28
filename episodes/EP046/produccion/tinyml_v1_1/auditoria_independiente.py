"""Auditoría independiente del modelo didáctico, sin importar ejemplo.py."""
import math,json,random,struct
from pathlib import Path
from decimal import Decimal,getcontext
getcontext().prec=40
D=Decimal
pairs=[('0.65','0.15'),('0.90','0.30'),('0.70','0.10'),('0.55','0.30')]
rows=[(D(a),D(b),D(1)) for a,b in pairs]+[(D(b),D(a),D(0)) for a,b in pairs]
def sigmoid(t):return D(1)/(1+(-t).exp())
def gradient(w):
    g=[D(0),D(0)]
    for a,b,target in rows:
        delta=sigmoid(w[0]*a+w[1]*b)-target
        g[0]+=delta*a;g[1]+=delta*b
    return [v/8 for v in g]
def loss(w):
    v=D(0)
    for a,b,t in rows:
        p=sigmoid(w[0]*a+w[1]*b); v-=t*p.ln()+(1-t)*(1-p).ln()
    return v/8
rng=random.Random(46)
maxgrad=D(0)
for _ in range(120):
    w=[D(str(rng.uniform(-6,6))) for k in range(2)]
    g=gradient(w)
    h=D('0.000001')
    for k in range(2):
        a=w.copy();b=w.copy();a[k]+=h;b[k]-=h
        est=(loss(a)-loss(b))/(2*h)
        maxgrad=max(maxgrad,abs(est-g[k]))
assert maxgrad < D('1e-10')
w=[D(0),D(0)]
for it in range(1000):
    g=gradient(w);w=[x-D('.2')*dx for x,dx in zip(w,g)]
def f32(x):return struct.unpack('<f',struct.pack('<f',float(x)))[0]
w32=list(map(f32,w));assert w32[0]==-w32[1]
assert abs(w32[0]-6.2446722984313965)<1e-12
# independent SI-normalized centered RMS
g0=D('9.80665')
x=[]
for A in [D('.813'),D('.237')]:
    data=[A*g0,-A*g0,A*g0,-A*g0];m=sum(data)/4
    x.append((sum((x-m)**2 for x in data)/4).sqrt()/g0)
assert x==[D('.813'),D('.237')]
# validate mean invariance and sign invariance over synthetic signals
rmserr=0
for _ in range(500):
    seq=[rng.uniform(-3,3) for j in range(16)];shift=rng.uniform(-10,10)
    def rms(a):
        mu=sum(a)/len(a)
        return math.sqrt(sum((x-mu)**2 for x in a)/len(a))
    rmserr=max(rmserr,abs(rms(seq)-rms([x+shift for x in seq])),abs(rms(seq)-rms([-x for x in seq])))
assert rmserr <1e-12
sx=D('.01')
sw=D(str(w32[0]))/D(127)
qr=lambda x,s:max(-127,min(127,int((x/s).to_integral_value())))
qx=[qr(t,sx) for t in x];qw=[qr(D(str(t)),sw) for t in w32]
acc=sum(a*b for a,b in zip(qx,qw));z=D(str(w32[0]))*x[0]+D(str(w32[1]))*x[1];zq=sx*sw*acc
assert qx==[81,24] and qw==[127,-127] and acc==7239
assert abs(z-D('3.596931219100952'))<D('1e-6')
assert abs(zq-D('3.5594632625579834'))<D('1e-6')
assert abs(sigmoid(z)-D('0.9733234414058509'))<D('1e-7')
assert abs(sigmoid(zq)-D('0.9723331423471122'))<D('1e-7')
# worst case accumulation bound, exhaustive independent comparison to integer threshold
assert 2*127*127<2**31
for a in range(-127,128):
    for b in range(-127,128):
        pred=127*a-127*b>=0
        assert pred==(a>=b)
# counterexample near threshold, affirm limitation explicitly
p=[D('.501'),D('.504')];assert p[0]<p[1]
q=[qr(v,sx) for v in p];assert q==[50,50]
# with tie -> X, FP predicts Y and quantized predicts X
# independent inspect visual manifest source hashes
import hashlib
base=Path(__file__).parent
story=json.loads((base/'storyboard.json').read_text())
for f in story['frames']:
    assert hashlib.sha256((base/'frames'/f['file']).read_bytes()).hexdigest()==f['sha256']
out=dict(gradient_component_checks=240,max_finite_difference_error=float(maxgrad),rms_random_vectors=500,max_rms_error=rmserr,train_steps=1000,w32=w32,x=list(map(float,x)),qx=qx,qw=qw,acc=acc,z=float(z),zq=float(zq),p=float(sigmoid(z)),pq=float(sigmoid(zq)),acc_bound=2*127*127,exhaustive_integer_cases=65025,quantization_boundary_counterexample={'x':list(map(float,p)),'q':q,'fp':'Y','quantized_tie':'X'},manifest_frames=7)
print(json.dumps(out,indent=2))
