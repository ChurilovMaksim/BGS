import sys
from fractions import Fraction as F
def ck(v):
 if not v:raise ArithmeticError('adverse mutant rejected: '+sys.argv[1])
m=sys.argv[1]
if m=='parallel_modes':ck(1*0-0*2!=0)
elif m=='spectator_gap':ck(F(1)<=1-F(1,10))
elif m=='nonunit_division':ck(any(3*u%9==1 for u in range(9)))
elif m=='zero_mass_strip':ck(0>F(1,100))
elif m=='wrong_offset':ck((2+(-2-1))%3==1)
elif m=='equal_second_jet':ck(F(21,400)==F(1,400))
elif m=='omit_signed_shore':ck((1+1-1-1)==1)
elif m=='fixed_C_superpoly_closure':
    # closure error is polynomial exponent at C log^2 N, not arbitrary A.
    C,c,A=10,F(1,2),10
    ck(c*C-2>A)
else:raise ValueError(m)
