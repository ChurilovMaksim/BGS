from fractions import Fraction as F
from itertools import product
import sys
def ck(v):
 if not v:raise ArithmeticError('adverse mutant rejected: '+sys.argv[1])
m=sys.argv[1]
if m=='flag_nonconstant':ck((1,0,1)==(0,1,1))
elif m=='forget_bad_neighbors':
 bits=(0,1,0,0);g=sum(not(bits[i] or bits[i+1]) for i in range(len(bits)-1));ck(g>=len(bits)-1-sum(bits))
elif m=='period_force_equals_offset':
 # N=3, m=4: d=(0,0,1,1) primitive but Ld=(2,2,2,2).
 d=(0,0,1,1);r=tuple((6*d[i]-d[(i-1)%4]-d[(i+1)%4])%3 for i in range(4));ck(len(set(r))!=1 or len(set(d))==1)
elif m=='wrong_gauge':
 y=(1,2,0);N=5;x=tuple((y[(j+1)%3]-6*y[j])%N for j in range(3));h=tuple((y[(j+2)%3]-6*y[(j+1)%3]+y[j])%N for j in range(3));ck(all((x[(j+1)%3]-y[j])%N==h[j] for j in range(3)))
elif m=='unnormalized_parseval':ck(sum((1,1,1))==1)
elif m=='prouhet_wrong_sign':
 r=3;sg=[(-1)**(r-u.bit_count()) for u in range(8)];sg[0]*=-1;ck(sum(sg)==0)
elif m=='same_histogram_energy_collision':
 # cubic Prouhet gap is 3!*2^3
 sg=[(-1)**(3-u.bit_count()) for u in range(8)];ck(sum(s*u**3 for u,s in enumerate(sg))==0)
elif m=='noninvariant_one_shore_test': ck((1+1)%5==1)
else:raise ValueError(m)
