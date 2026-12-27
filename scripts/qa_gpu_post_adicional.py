import json,random,math
from pathlib import Path
import numpy as np
from fractions import Fraction
rng=random.Random(27121707)
matrix_count=0
for _ in range(120):
    m,k,n=[rng.randint(1,12) for _ in range(3)]
    a=[[complex(rng.randint(-5,5),rng.randint(-5,5)) for _ in range(k)] for _ in range(m)]
    b=[[complex(rng.randint(-5,5),rng.randint(-5,5)) for _ in range(n)] for _ in range(k)]
    ref=[[sum(a[i][p]*b[p][j] for p in range(k)) for j in range(n)] for i in range(m)]
    np.testing.assert_array_equal(np.asarray(a,dtype=np.complex128)@np.asarray(b,dtype=np.complex128),ref)
    matrix_count+=1
grid_count=0
for _ in range(200):
    N=rng.randrange(1,4097);B=rng.choice([32,64,128,256,512,1024]);g=(N+B-1)//B
    assert g*B>=N>(g-1)*B
    for i in [0,N-1,g*B-1]:
        b,t=divmod(i,B);assert 0<=b<g and 0<=t<B and b*B+t==i
    grid_count+=1
assert Fraction(16,1)/Fraction(3,10)==Fraction(160,3)
assert Fraction(58,10)/27==Fraction(29,135)
assert 1/Fraction(29,135)==Fraction(135,29)
# No inferencia de tiempo completo a partir de tiempos de operación.
assert 1000//256==3 and math.ceil(1000/256)==4
print(json.dumps(dict(complex_matrix_products=matrix_count,independent_random_grid_boundaries=grid_count,large_speedup_exact='160/3',small_speedup_exact='29/135',cpu_advantage_small='135/29',status='PASS'),indent=2))
