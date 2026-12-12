#!/usr/bin/env python3
"""Directed guards for the parabolic Poisson lower.
Uses O5 and canonical A's quadrature lemma as analytic inputs."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q

def samples(n,D):
    # Directed binary powering: (1-u/B)^B <= exp(-u) <= (1+u/B)^(-B).
    B=1<<80
    W=B*B
    row=[]
    for j in range(n):
        h=n*n-j*j
        u=n*n
        if u>=80*h:
            row.append(0)
            continue
        lo=W*(B*h-u)//(B*h)
        hi=(W*B*h+B*h+u-1)//(B*h+u)
        for _ in range(80):
            lo=(lo*lo)//W
            hi=(hi*hi+W-1)//W
        x=lo*D//W
        assert 0<=x<=D and x*W<=D*lo<=D*hi<=(x+2)*W
        row.append(x)
    return row[:0:-1]+row




def guard():
    n,D=1024,1<<60
    a=samples(n,D)
    e=Q(4*40320*32**8,(6*n)**8)
    eI=2*e+Q(4,D)
    eF=18*e+Q(8,D)
    I=Q(sum(a),n*D)
    assert I-eI>Q(44,100)
    # Normalized nonnegative autocorrelation at k/n; phi is real even.
    def F(k):
        return Q(sum(a[j]*a[j+k] for j in range(len(a)-k)),n*D*D)
    vals=[F(k) for k in range(2*n)]
    assert all(u>=v>=0 for u,v in zip(vals,vals[1:]))
    assert vals[0]-eF>Q(1,10)
    wlo=(vals[0]-eF)**2/(4*(I+eI)**4)
    whi=(vals[0]+eF)**2/(4*(I-eI)**4)
    assert Q(11394567,10**8)<wlo<whi<Q(11394568,10**8)
    cue=sum(Q(min(k+1,n),n)*(v+eF)**2 for k,v in enumerate(vals))/(4*n*(I-eI)**4)
    cue+=Q(1,10**60)
    assert cue<Q(20688,10**6)
    print("w(0), CUE upper:",float(wlo),float(whi),float(cue))
    for eps,H in [(Q(45,1000),Q(794,1000)),(Q(1,100),Q(136,1000))]:
        sigma=1+eps+Q(1,10**6)
        assert sigma**2>(1+eps)**2+Q(20480,10**120)
        root=Q(2236068,10**6)
        assert root**2>5
        lower=3*Q(314,100)*wlo/(5*root*sigma*H)-whi/2-cue
        assert lower>(Q(38,1000) if H>Q(1,2) else Q(621,1000))
        print("epsilon,H; strict lower:",float(eps),float(H),float(lower))

if __name__=="__main__":
    guard()
