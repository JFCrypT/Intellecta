import itertools
SEED=(0,1,1,0)
def step(s):return (s[0]^s[-1],*s[:3])
ST=[];s=SEED
while s not in ST:ST.append(s);s=step(s)
SEQ=[s[-1] for s in ST]
RUNS=[(a,len(list(g))) for a,g in itertools.groupby(SEQ)]
AC=[sum(1 if SEQ[i]==SEQ[(i+t)%15] else -1 for i in range(15))for t in range(15)]
M=0xBECA;K=0xFE12;C=M^K
