"""Finite exact profile/anti-concentration/rational recurrence controls.
The native protected trace theorem is a cited input, not a numerically
certified prediction at a particular finite dimension in this script.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
import random
import mpmath as mp
D=Q(41,5)

def valuation(j,cap):
    if not j:return cap
    g=0
    while j%41==0:
        g+=1;j//=41
    return min(g,cap)

def bare_check(n):
    T=5*41**(n-1)
    m=[8*(1+valuation(j,n-1))+(j==0) for j in range(T)]
    assert sum(m)==41**n
    for h in range(n):
        assert Q(sum(m[j] for j in range(0,T,41**h)),T)==(8*h+D)*Q(1,41**h)

def dist(x,y,N):return min((x-y)%N,(y-x)%N)

def profile_brute(N,y,x,r):
    max_short=max(sum(dist(y[i],x[p[i]],N)<=r for i in range(N))
                  for p in permutations(range(N)))
    local=sum(min(m,sum(dist(z,w,N)<=r for w in x)) for z,m in Counter(y).items())
    return max_short,local

def matching_flux():
    # Verify the exact complex Fourier transport identity using analytic arc
    # integrals and a negative/positive oriented seam-crossing matching.
    mp.mp.dps=75
    N=7
    y=list(map(mp.mpf,['.1','2.1','2.1','4.1','4.1','6.7','6.7']))
    x=list(map(mp.mpf,['6.8','1.1','5.24','6.91','.04','.2','2.4']))
    w=2*mp.pi/N
    got=0
    for a,b in zip(y,x):
        d=(b-a+N/2)%N-N/2
        got+=(mp.exp(1j*w*(a+d))-mp.exp(1j*w*a))/(1j*w*N)
    target=(sum(mp.exp(1j*w*z) for z in x)-sum(mp.exp(1j*w*z) for z in y))/(2j*mp.pi)
    assert abs(got-target)<mp.mpf('1e-70')

def bernoulli_anticoncentration():
    for probs in [[Q(1,2)]*k for k in [3,20,100]]+[[Q((i%11)+1,13) for i in range(100)]]:
        p=[Q(1)]
        for t in probs:
            p=[(p[i]*(1-t) if i<len(p) else 0)+(p[i-1]*t if i else 0)
                for i in range(len(p)+1)]
        sig2=sum(t*(1-t) for t in probs)
        assert sum(p)==1 and max(p)**2*sig2<=Q(22,56)

def recurrence():
    # Rational guards for sine lower margin after subtracting the tiny
    # protected secondary amplitude (τ=10^-80).
    tau=Q(1,10**80)
    for k,target in [(42,Q('.0237')),(43,Q('.0232'))]:
        assert Q(1,k)-Q(16,6*k**3)-3*tau/500>target
    # For exact nearest-integer errors in q=41 the robust recurrence guard
    # is rational; at the excluded endpoint 1/42 the integer difference
    # can equal 1, so strict smaller-than-threshold is necessary.
    assert 42*Q(1,43)<1
    assert 41*Q(1,42)-(-Q(1,42))==1
    # Illustrate actual irrational phase arithmetic only, not finite-N W1:
    mp.mp.dps=400
    a=mp.mpf(11)/(20*mp.pi*10**80)
    witness=[]
    for n in range(40,120):
        u=41**n*a
        if abs(u-mp.nint(u))>mp.mpf(1)/43:
            witness.append(n)
    print("Illustrative protected arithmetic escape index sample, not finite spectral certification:",witness[:8])

if __name__=="__main__":
    for n in [2,3,4]:bare_check(n)
    assert (8/D)/41==Q(40,1681)
    # Disjoint cases: exhaustive matching in a little repeated grid.
    N=6;y=[0,0,2,2,4,4]; rng=random.Random(1890)
    for _ in range(35):
        x=[Q(rng.randrange(12),2) for i in range(N)]
        for r in [Q(0),Q(1,2),Q(3,4)]:
            p,q=profile_brute(N,y,x,r);assert p==q
    # Endpoint tension: closed cell sums overcount the one shared label.
    assert profile_brute(6,y,[1,4,4,4,4,4],Q(1))==(3,4)
    matching_flux();bernoulli_anticoncentration();recurrence()
    print("Exact nested multiplicity tails, 105 short-profile exhaustive matches,"
          " boundary counterexample, seam flux harmonic, Bernoulli atom bounds,"
          " and protected trace rational margins passed.")
