if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
u=Q(1,2**53)
# sqrt(2)*(2u+u²)<3u; absolute local bound each complex multiply <5t.
sqrt2_hi=Q(14142135623731,10**13)
assert sqrt2_hi**2>2
assert sqrt2_hi*(2*u+u*u)<3*u
assert sqrt2_hi*(3+2*u)<5
# two successive complex multiplications (even real tau via complex product).
prod=(1+3*u)**2-1
assert prod<7*u
# Intermediate HA=fl(A−P), followed by E=fl(HA−BH).
# For base A coefficient (1+u)^2-1; for P (1+u)^2*(1+prod)-1.
assert (1+u)**2-1<16*u
assert (1+u)**2*(1+prod)-1<16*u
# Absolute per two-multiplication rank product ≤5t[(1+3u)tau+1].
# Subsequent pair of complex subtraction absolute errors ≤2t each.
# Hence total for two branches ≤ 2(1+u)^2*5((1+3u)tau+1)D t
# + 2(1+u)*2D t + 2D t.
# Guard tau≤4, D≥5, then budget ≤ 24 D² t (unscaled).
assert 2*(1+u)**2*5*((1+3*u)*4+1)+4*(1+u)+2<24*5
# dot underflow < 8 D^(3/2)t for each vector, D≥1;
# both rank propagation ≤16 D² t * a for a=tau||w||.
# Even including 1+16u cross factor, 24+16(1+16u)a ≤64(1+a)^2.
assert 24<64 and 16*(1+16*u)<128
print("five strict rounding inequalities, plus two strict tiny polynomial coefficients PASS")
