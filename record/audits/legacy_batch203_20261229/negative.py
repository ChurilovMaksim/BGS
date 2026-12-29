from fractions import Fraction as F
import sys
def ck(v):
 if not v:raise ArithmeticError('adverse mutant rejected: '+sys.argv[1])
m=sys.argv[1]
if m=='halo_no_change':
 # unchanged center has nonzero flat sum, cannot apply changed-center cancellation
 u=(F(3,5),F(4,5));ck(sum(x*x for x in u)==0)
elif m=='forget_common_labels':
 ck((0,1,0)==(0,2,0))
elif m=='use_one_lift':
 N=3;m=4;L=lambda d:tuple((6*d[i]-d[(i+1)%m]-d[(i-1)%m])%N for i in range(m));d=(0,1,0,2)
 ck(L(d)!=(0,)*m or d==(0,)*m)
elif m=='force_period_equals_offset':
 N=3;m=4;L=lambda d:tuple((6*d[i]-d[(i+1)%m]-d[(i-1)%m])%N for i in range(m));d=(0,0,1,1);r=L(d)
 ck(len(set(r))!=1 or len(set(d))==1)
elif m=='all_near_without_discard':
 ck(0>=F(1,10**75))
elif m=='sine_upper_native':
 ck(F(413,1000)<F(290,1000))
elif m=='level33_transport':
 n=33;N=41**n;s=F(N,10**80);ck(s*s*N<F(672,10**8))
elif m=='rotation_stencil_zero':
 ck(4-4!=0)
else:raise ValueError(m)
