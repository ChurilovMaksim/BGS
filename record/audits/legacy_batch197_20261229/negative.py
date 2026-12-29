from fractions import Fraction as F
from itertools import permutations
import sys
def ck(v):
 if not v:raise ArithmeticError('adverse mutant rejected: '+sys.argv[1])
m=sys.argv[1]
if m=='zero_filter_columns':
 a=(0,0); ck((a,(1,0))!=((0,0),(1,0)))
elif m=='seam_all_permutations':
 k=4;T=lambda x:(x+1)%k
 count=sum(all(p[T(i)]==T(p[i]) for i in range(k)) for p in permutations(range(k)))
 ck(count==24)
elif m=='zero_character_uniform':
 # Literal adjoint complement never produces all-zero record; uniform does.
 ck(F(0)==F(1,9))
elif m=='distance_one_bad':
 # Swapping the two opposite crossing mates makes an internal pairing.
 p=(2,1,0,3);q=(0,1,2,3);r=2
 ck(any((i<r)!=(q[i]<r) for i in range(4)))
elif m=='even_missing_phase':
 # Two interlacing regular 2-clocks: all amplitudes 1/4 but sigma differs.
 A=(F(1,4),)*4;B=(F(1,4),)*4
 ck(A!=B or F(1,4)==F(1,3))
elif m=='parity_distribution':
 ck(sum((F(1,2),F(1,4)))==F(1,2))
elif m=='zero_clark_weight':
 ck(min(F(1),F(0))>0)
elif m=='ignore_data_weight':
 # Pearson norms differ at different endpoints.
 p=(F(1,5),F(4,5));q=(F(1,2),F(1,2))
 ck(sum((a-b)**2/a for a,b in zip(p,q))==sum((a-b)**2/b for a,b in zip(p,q)))
else:raise ValueError(m)
