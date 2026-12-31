"""Exact examples from approved Estimacion_Algoritmos_Manim_v2.0 checkpoint."""
import numpy as np, math
SEED=21;N=61;Q=.01;R=.36;TRUTH=5.;X0=3.;P0=1.
Z=TRUTH+np.random.default_rng(SEED).normal(0,.6,N)
def kalman():
 xs=[];ps=[];ks=[];priors=[];innov=[];x=X0;P=P0
 for z in Z:
  xp=x;pp=P+Q;k=pp/(pp+R);e=z-xp
  x=xp+k*e;P=(1-k)*pp
  xs.append(x);ps.append(P);ks.append(k);priors.append((xp,pp));innov.append(e)
 return np.array(xs),np.array(ps),np.array(ks),np.array(priors),np.array(innov)
X,P,K,PRIOR,INNOV=kalman()
RMSE_Z=math.sqrt(np.mean((Z-TRUTH)**2));RMSE_X=math.sqrt(np.mean((X-TRUTH)**2))
PINF=(-Q+math.sqrt(Q*Q+4*Q*R))/2
FS=12.;F1=3.;F2=15.;FC=4.
TS=np.arange(13)/FS
SAMPLES=np.sin(2*np.pi*F1*TS)
def fold(f):return abs((f+FS/2)%FS-FS/2)
def rc(f):return 1/(1+1j*f/FC)
A=list(range(1,32,2));TARGET=29
def search(arr,t):
 lo,hi=0,len(arr)-1;h=[]
 while lo<=hi:
  m=(lo+hi)//2;h.append((lo,hi,m))
  if arr[m]==t:return m,h
  if arr[m]<t:lo=m+1
  else:hi=m-1
 return None,h
RESULT,HISTORY=search(A,TARGET)
UART_DATA=0xA5;UART_BITS=[(UART_DATA>>k)&1 for k in range(8)];UART_FRAME=[0,*UART_BITS,1]
SPI_BITS=[1,0,1,1] # original four clock cycles, mode 0
CAN_IDS=[0x120,0x128];CAN_BITS=[list(map(int,f'{i:011b}')) for i in CAN_IDS];CAN_DIFF=next(i for i,(a,b) in enumerate(zip(*CAN_BITS)) if a!=b)
