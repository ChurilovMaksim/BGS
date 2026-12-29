"""Deliberately invalid narrow identities must be rejected in both execution modes."""
from fractions import Fraction as F
from math import factorial
import sys
def ck(x):
 if not x:raise ArithmeticError(sys.argv[1]+' rejected')
k=sys.argv[1]
if k=='transpose_sign':
 a,b,a2,b2,c,d=2,3,1,4,5,6
 original=b*(2*c+a)+b2*(2*(c+d)-a2)
 wrong=(b+b2)*(2*c+a)+b2*(2*d-a+a2)
 ck(original==wrong)
elif k=='paired_sine_sign':
 # D³ terms must cancel; wrong sign doubles them.
 ck((-1)**3-1==0)
elif k=='critical_cutoff':
 # Without gain, h>N^(2/3) permits no alpha with alpha>1/3, alpha<1-beta.
 beta=F(4,5);ck(F(1,3)<1-beta)
elif k=='cyclic_pedestal':
 # k-cycle centralizer is k, not all k! permutations.
 ck(4==factorial(4))
elif k=='radical_valuation':
 # On prime 41 tower, k=41² and h divisible by 5: exact |H_k[N]|=41⁴, not k.
 ck(41**4==41**2)
elif k=='independent_teeth':
 rho=F(1,41);a=F(41,5)
 actual=F(42,5)*(1-rho); independent=a
 ck(actual==independent)
elif k=='spacing_void':
 a=F(41,5);ck(max(F(0),1-a/a)==F(36,41))
else:raise ValueError(k)
