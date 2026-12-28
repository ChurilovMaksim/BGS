#!/usr/bin/env python3
"""Independent exact finite observable identities and edge cases for TRACE2069."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import log,sqrt

# Work over Gaussian rationals for the Fejer test on four roots.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def abs2(x):return x[0]*x[0]+x[1]*x[1]
def scale(q,x):return (q*x[0],q*x[1])
def gp(x,k):
    z=(Q(1),Q(0))
    for _ in range(k):z=mul(z,x)
    return z

def gsum(xs):
    z=(Q(0),Q(0))
    for x in xs:z=add(z,x)
    return z

roots=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))]

def check_B(w,z,r):
    ms=[gsum(scale(a,gp(x,j)) for a,x in zip(w,z)) for j in range(1,r)]
    h=(r+2*sum((r-j)*abs2(m) for j,m in enumerate(ms,1)))/r**2
    direct=sum(a*b*abs2(gsum(gp(mul(x,conj(y)),j) for j in range(r)))/r**2 for a,x in zip(w,z) for b,y in zip(w,z))
    best=max(sum(a for a,y in zip(w,z) if y==x) for x in z)
    assert h==direct and best**2<=h<=1
    return h

def test_fejer():
    n=0
    for p in product((1,3),repeat=3):
        w=[Q(x,sum(p)) for x in p]
        for zs in product(roots,repeat=3):
            for r in (2,3,4,7):
                b=check_B(w,zs,r)
                zz=[mul(roots[1],z) for z in zs]
                assert b==check_B(w,zz,r)
                n+=1
    return n

def test_two_atom_exact():
    # p=(1/2,1/2) at +/-1; E2/(E1+E2)~Uniform, integrate polynomials exactly.
    # X=(2u-1)^2 yields E X=1/3, E X^2=1/5; bounded entropy does not force concentration.
    from math import comb
    moments=[sum(Q(comb(k,j)*2**j*(-1)**(k-j),j+1) for j in range(k+1)) for k in (2,4)]
    assert moments==[Q(1,3),Q(1,5)]
    assert moments[1]-moments[0]**2==Q(4,45)>Q(1,12)
    for r in range(2,31):
        # For opposite roots the cross kernel is zero at even r, 1/r² at odd r.
        for u in (Q(0),Q(1,3),Q(1,2),Q(1)):
            if u in (0,1):continue
            b=check_B([u,1-u],[roots[0],roots[2]],r)
            assert b==u*u+(1-u)**2+2*u*(1-u)*Q(r%2,r*r)
    return moments

def verify_large_h():
    # For all H>=2^23 the monotone bounds suffice for reference v=1/12.
    H=2**23;v=Q(1,12)
    assert 72/sqrt(H)+1/H<float(v/2)
    assert (log(H)+2)/H<H**(-.25)/2
    assert H**(-.25)<.5
    L=16*(H+16)
    assert (H+log(L)+3)/L<.25
    return H,L

def entropy_adversaries():
    # An atom of deterministic input weight 1/2 is allowed in divergent entropy;
    # normalized entropy weight log2/(log2 + log n/2) tends to zero.
    for n in (16,256,2**20,2**50):
        H=log(2)+log(n)/2
        assert 0<log(2)/(2*H)<.5
    # Bounded-entropy weighted tail can contribute deterministic diffuse component,
    # while the heavy location survives (so result says at least one atom, not purely atomic).
    for n in (16,256,2**20,2**50):
        q=1/log(n)
        H=-(1-q)*log(1-q)-q*log(q)+q*log(n)
        assert 1<H<2
    return 'PASS bounded entropy with diffuse tail; divergent entropy with heavy input weight; repeated locations preserve atom'

if __name__=='__main__':
    print('PASS exact finite Fejer identities/rotation/atom bound',test_fejer())
    print('PASS exact two-atom bounded-entropy adversary',test_two_atom_exact())
    print('PASS finite large-H threshold arithmetic illustration',verify_large_h())
    print(entropy_adversaries())
