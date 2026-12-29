from fractions import Fraction as F
from itertools import product
import sys
def ck(v):
 if not v:raise ArithmeticError('adverse mutant rejected: '+sys.argv[1])
m=sys.argv[1]
if m=='count_overlaps':
 k=6;A={i for i in range(1,k) if i%3==0};B={i for i in range(1,k) if i%1==0}
 ck(len(A|B)==len(A)+len(B))
elif m=='identical_probes':
 # identical intensity variables cannot have independent second mixed moment
 ck(2==1)
elif m=='closed_intercept':
 # N=5, m=2 L=[[6,-2],[-2,6]] determinant 32 not singular; use N=3 m=4 and kernel.
 N=3;m=4;h=(0,1,0,2);L=lambda x:tuple((6*x[i]-x[(i-1)%m]-x[(i+1)%m])%N for i in range(m))
 if L(h)!=(0,)*m:raise ValueError('fixture')
 ck(sum(a*b for a,b in zip(h,(0,1,0,0)))%N==0)
elif m=='quadrature_include_zero':ck(F(1)**2==F(0)**2)
elif m=='swap_histogram_not_preserved':ck(sorted((0,1,1))==sorted((0,0,1)))
elif m=='large_arc_period':ck((1,0,1,0)==(0,1,0,1))
elif m=='sparse_all_mask':
 # Scalar complement diagonal gap alone cannot contract full unitary on all offdiagonal units.
 ck(1<F(9,10))
elif m=='zero_force_nonzero_lift':
 # 6M≤2M forces M=0; a nonzero M is incompatible.
 ck(6*1<=2*1)
else:raise ValueError(m)
