"""Exact outward arithmetic for the u207 order and moment certificate."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from math import factorial

def main():
    u=F(1, 2**53)
    gam=lambda k:k*u/(1-k*u)
    z=F('3.15')
    assert 24 > sum(z**i/factorial(i) for i in range(18)) + (z**18/factorial(18))/(1-z/19)
    assert max(z**36/factorial(36),z**37/factorial(37))<F(1,10**22)
    assert gam(80)*24+F(1,10**14)+2*F(1,10**22)<F(1,10**12)
    assert F(1,2**1074)*100*20**100<F(1,10**22)
    num_ops=19_108_999+2+32+10
    assert gam(num_ops)<F('.000000003')
    b=(F(1,10**10)+17*gam(3105))*239**2
    assert b<F('.000007')
    rel=F('.000000003')
    dv=F('.172')**2*F('.000007')
    assert 46/(1-rel)<49
    err4=F('.0000031')
    assert 46*rel/(1-rel)+14*dv+dv**2<err4
    dm=F(2,10**12)*239*F('.172')
    assert gam(6210+2+32+10)<F(1,10**11)
    err2=F(1,10**8)
    assert 4*F(1,10**11)/(1-F(1,10**11))+5*dm+dm**2<err2
    m2=F('3.90784390')
    assert F(float('3.90784392'))-err2>m2
    m4=F('45.925156')
    assert F(float('45.9251528'))+err4<m4
    # The exact order script gives the first-return error bound d/2.
    d=F('.107316396062')
    L=F(32,33)*(F('.379')*m2-F(113,6250)*m4)
    a,b,c=map(F,['0.79437172','0.60743195','0.99855937'])
    assert a*a<L and b*b>1-L and c*c>1-d*d/4
    q=(1-d*d/2)*a-d*c*b
    bound=F('.689061')
    assert q>0 and q*q>1-bound**2
    N=8580979595478143954656616202175343242743343779428011232600606964941898988567007
    assert F(2*N,10**80)<F('.172')
    angle=2*F(22,7)*414*16/N
    assert (1-F('.15546949'))*(2-angle*angle/2)-1>bound
    print("u207 spherical transfer: trace < 0.689061; off-grid fraction > 0.15546949")

if __name__ == "__main__":
    main()
