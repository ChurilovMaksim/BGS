if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import gcd
for p,e in [(7,1),(7,2),(7,3),(17,2),(23,2)]:
    d=p**e
    hist=[0]*(e+1)
    # split product coordinates: exact count
    for u in range(d):
        for v in range(d):
            a=u*v%d; s=0
            while s<e and a%p==0: s+=1;a//=p
            hist[s]+=1
    assert hist[e]==(e+1)*d-e*d//p
    assert hist[e-1]==e*(d-d//p)*(p-1)
    # all unit labels: Ramanujan magnitude exact. The excluded-class correction
    # has modulus p^(e-1) on surviving norm valuations, zero below.
    mass_all=Q(hist[e]*(d-d//p)+hist[e-1]*(d//p),d*d)
    mass_bound=Q(hist[e]*d+hist[e-1]*2*d//p,d*d)
    assert mass_bound<=4*(e+1)
    if p==23 and e==2:
        assert mass_all==Q(2442,529)>4
    print(p,e,hist,mass_all,mass_bound)
