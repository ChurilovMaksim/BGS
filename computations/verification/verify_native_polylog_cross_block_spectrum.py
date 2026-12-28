#!/usr/bin/env python3
"""Exact fourth-phase, local small-ball and spectral-frame adversarial fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
from random import Random

PHASE = ((1,0),(0,1),(-1,0),(0,-1))


def mul(z,w):
    a,b=z; c,d=w
    return a*c-b*d,a*d+b*c


def norm2(z):
    return z[0]**2+z[1]**2


def four_phase_test(u):
    n=len(u); su=sum(map(norm2,u)); m2=m4=real2=real4=tail=0
    phases=list(product(PHASE,repeat=n))
    for xi in phases:
        terms=[mul(z,w) for z,w in zip(xi,u)]
        x,y=map(sum,zip(*terms)); sq=x*x+y*y
        m2+=sq; m4+=sq*sq; real2+=x*x; real4+=x**4
        tail+=16*x*x>=su
    count=len(phases)
    assert Q(m2,count)==su
    assert Q(m4,count)==2*su*su-sum(norm2(z)**2 for z in u)
    assert Q(real2,count*su)==Q(1,2)
    assert Q(real4,count*su*su)<=3
    assert Q(tail,count)>Q(1,100)
    return count


def phi(t):
    return max(0,min(1,8*abs(t)-1))


def contraction_test(rng):
    tested=0
    for n in (1,2,3,4,5):
        for _ in range(12):
            mat=[[Q(rng.randrange(-7,8),16) for j in range(n)] for i in range(7)]
            s1=s2=0
            for eps in product((-1,1),repeat=n):
                s1+=max(sum(a*phi(b) for a,b in zip(eps,row)) for row in mat)
                s2+=max(sum(a*8*b for a,b in zip(eps,row)) for row in mat)
            assert s1<=s2
            tested+=1
    return tested


def circular_clusters(points,rad,N):
    ev=sorted({(x+d)%N for x in points for d in (-rad,rad)})
    xs=ev+[((ev[i]+((ev[(i+1)%len(ev)]-ev[i])%N)/2)%N) for i in range(len(ev))]
    def cluster(y):
        return tuple(j for j,x in enumerate(points) if min((x-y)%N,(y-x)%N)<=rad)
    full={cluster(y) for y in xs}
    for k in range(97):
        assert cluster(Q(k,97)*N) in full
    assert len(full)<=4*len(points)+1


def main():
    rng=Random(2033); models=0; vectors=0
    for n in (1,2,3,4):
        for _ in range(8):
            u=[(rng.randrange(-3,4),rng.randrange(-3,4)) for i in range(n)]
            if not any(map(norm2,u)):
                u[0]=(1,0)
            models+=four_phase_test(u); vectors+=1
    ct=contraction_test(rng); clusters=0
    for N in (5,9,13):
        for rad in (Q(1,9),Q(1,2),Q(3,2)):
            for k in range(4):
                pts=[Q(0)]*N if k==0 else [Q(rng.randrange(2*N),2) for _ in range(N)]
                circular_clusters(pts,rad,N); clusters+=1
    # Identical probes can miss an orthogonal local direction no matter how many repetitions.
    v=[(1,0),(1,0)]; u=[(1,0),(-1,0)]
    assert tuple(map(sum,zip(*(mul(a,b) for a,b in zip(v,u)))))==(0,0)
    # No uniform *upper* subgaussian claim follows from a fourth-moment input alone.
    # Y has an atom at K with probability K^-4; E(Y^4) <2, E(Y^2)>=1/2.
    for K in (4,8,16,32):
        prob=Q(1,K**4)
        assert Q(1,2)<=1-prob+prob*K*K<=2 and 1-prob+prob*K**4<2
    print('PASS exact four-phase directional moments / small-ball: %d vectors, %d enumerated columns'%(vectors,models))
    print('PASS exact one-sign contraction for %d test classes; %d circular-cluster sweeps including ties'%(ct,clusters))
    print('PASS repeated-column and fourth-moment-only upper-tail negative controls; no BGS evaluation.')


if __name__=='__main__':
    main()
