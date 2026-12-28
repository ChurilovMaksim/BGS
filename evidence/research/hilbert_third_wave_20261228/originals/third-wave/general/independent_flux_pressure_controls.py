#!/usr/bin/env python3
"""Independent exact finite checks for third-wave flux and pressure-gap audits."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use -O.")
from fractions import Fraction as Q
import random

def flux():
    rng=random.Random(1890);cases=0
    for P in (7,8,17,18,41):
      for N in (1,4,10):
        for trial in range(25):
            ys=[rng.randrange(P) for _ in range(N)]
            xs=[rng.randrange(P) for _ in range(N)]
            rng.shuffle(xs)
            J=[];B=[];F=[]
            for j in range(P):
                t=Q(2*j+1,2)
                signed=unsigned=0
                for y,x in zip(ys,xs):
                    d=(x-y)%P
                    if 2*d>P:d-=P
                    # At d=P/2 allow either sign (implemented switch).
                    if 2*d==P and trial%2:d-=P
                    if d>0 and (t-y)%P<d:signed+=1;unsigned+=1
                    if d<0 and (t-x)%P<-d:signed-=1;unsigned+=1
                J.append(signed);B.append(unsigned)
                F.append(sum(x<=t for x in xs)-sum(y<=t for y in ys))
                assert unsigned>=abs(signed)
            assert len({a+b for a,b in zip(J,F)})==1
            assert sum(B)==sum(min(abs(x-y),P-abs(x-y)) for x,y in zip(xs,ys))
            cases+=1
    print(f"Matching flux: {cases} exact circle arc checks with random labels, simultaneous ties, both half-circle choices and repeats.")

def comb():
    # Use scale-free count of actual 41-power grid rank. Base teeth pitch is 1 here.
    p=41
    for n in range(2,5):
        T=5*p**(n-1)
        m=[8*sum(j%p**r==0 for r in range(n))+(j==0) for j in range(T)]
        assert sum(m)==p**n
        for h in range(1,n):
            v=Q(sum(m[j] for j in range(0,T,p**h)),T)
            assert v==(8*h+Q(p,5))/p**h
        for j in range(n-1):
            ell=p**j;N=p**n
            # Integer grid pitch means the continuous origin is exactly equivalent
            # to the cyclic discrete start over half-step intervals.
            c=sum(m[:ell]);loss=Q(0)
            for i in range(T):
                loss+=abs(Q(c)-Q(p,5)*ell)
                c+=m[(i+ell)%T]-m[i]
            assert loss/T==Q(16,41)
    print("Exact valuation-tail and bare resonant absolute-deviation mass: towers n=2,3,4.")

def pressure():
    # Bounds are transcribed from the audited native analytic source, not sampled.
    # .06 pressure bound, contour threshold, and the two-step Cauchy coefficients.
    R=Q(1,10**20);U=Q(1,10**14);tau=Q(1,10**80)
    assert 100*(10**12*R+10**4*U)<Q(1,10**5)
    rem=Q(6)*10**12*(tau/R)**3/(1-tau/R)
    assert rem<Q(7,10**168)
    response=2*99*tau*Q(1,10**129)+Q(1,10**258)
    gap=97**2*tau*tau-rem-response
    assert gap>Q(9,10**157)
    C=Q(12,100)/U**2
    assert gap*gap/(4*C)>Q(1,10**341)
    # Independent rational strict dimension-deficit remainders.
    e=Q(25,10**185);D2=Q(1,10**245);delta=Q(1,10**155)
    Hmin=Q(17,10);chi_min=Hmin
    Vmax=20000
    assert (8*e+2*D2)/Hmin < Q(2,10**183)
    assert 2*(e+D2)/chi_min + Vmax*tau*tau*delta/(Hmin*chi_min) <Q(1,10**183)
    assert (19331*tau*tau-2*e-2*D2)/Q(18,10)>Q(1,10**156)
    # Rational protected trace margins, using pi<4 and tau=10^-80.
    for q,margin in ((42,Q('.0237')),(43,Q('.0232'))):
        assert Q(1,q)-Q(16,6*q**3)-Q(3,500)*tau>margin
    print("Exact pressure-disk, strict Shannon/collision gap, dimension remainders, and protected phase sine-margin inequalities.")

if __name__=="__main__":
    flux();comb();pressure()

