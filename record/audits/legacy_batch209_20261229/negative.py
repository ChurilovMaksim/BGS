import sys
from fractions import Fraction as F
def req(x):
 if not x:raise ArithmeticError('adverse mutant rejected')
case=sys.argv[1]
if case=='one_axis_arbitrary_support':
 # coordinate rank 1 with both projections concentrated, cannot satisfy k epsilon ->0
 req(F(1)<F(1,100))
elif case=='overlap_apertures':
 # same coordinate two channels z,w multiply would differ from incompatible additive aperture formula
 req(2*3==2+3-1)
elif case=='hermitian_metric_complex':
 c=1j;req(c*c==abs(c)**2)
elif case=='forget_anchor_density':
 req(1==1/41**2)
elif case=='globally_unmask':
 # bare alpha=0, beta=0, previous offset 1. First clean mask excludes.
 req((6*0-1-0)%5==0)
elif case=='scalar_removes_all':
 req(5-1==0)
elif case=='raw_is_consistent':
 # left pair permits image label 0, right pair permits 1; no shared choice.
 req(bool({0}&{1}))
elif case=='absolute_before_coherent':
 req(abs(7)+abs(-7)==abs(7-7))
else:raise ValueError(case)
