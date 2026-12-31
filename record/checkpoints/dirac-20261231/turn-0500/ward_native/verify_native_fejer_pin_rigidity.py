"""Finite Fejer, exact Jensen slack and mesoscopic pair/diffraction controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import cmath
import itertools
import json
import math
import random

def e(t):return cmath.exp(2j*math.pi*t)
def circ(i,j,N):return min((i-j)%N,(j-i)%N)
def variance(n,Y,L):
    # A finite cyclic Haar group: exact rational substitute for exp(-BQ/2).
    # B is chosen even so the AM-GM square-root powers are rational.
    B=2*math.ceil(max(sum(circ(x,y,n)<=2*L for y in Y) for x in range(n))/2)
    assert B
    base=lambda i:F(2+circ(i,0,n)**2,3+circ(i,0,n)**2)
    v=lambda t:1-base(t)**B if circ(t,0,n)<=L else F(0)
    full=F(0);baseline=F(0);var=F(0)
    for x in range(n):
        S=[j for j in Y if circ(x,j,n)<=L]
        sqrtFactors=[base(x-j)**B for j in S]+[F(1)]*(B-len(S))
        assert len(sqrtFactors)==B
        EG2=sum(z*z for z in sqrtFactors)/B
        EG=sum(sqrtFactors,F(0))/B
        # exact AM-GM in powered form; no floating or log needed
        assert EG**B>=math.prod(sqrtFactors)
        Fr=math.prod(base(x-y)**2 for y in Y)
        assert EG2-Fr>=EG2-EG*EG>=0
        full+=1-Fr;baseline+=1-EG2;var+=EG2-EG*EG
    v2=sum((v(x)**2 for x in range(n)),F(0))
    corr=[sum(v(x)*v((x+t)%n) for x in range(n))/v2 for t in range(n)]
    energy=sum(corr[(y-w)%n] for y in Y for w in Y)
    exact=n*v2/B*(1-energy/(n*B))
    assert full-baseline>=var==exact>=0
    assert corr[0]==1 and all(F(0)<=r<=1 for r in corr)
    for i,r in enumerate(corr):
        if circ(i,0,n)>2*L:assert r==0
    return n

def fejer(n,Y,h):
    p=[sum(e(m*y/n) for y in Y) for m in range(h)]
    vals=[abs(sum(e(k*t/n) for k in range(h)))**2/h for t in range(n)]
    c=0
    for x in range(n):
        lhs=sum(vals[(y-x)%n] for y in Y)
        rhs=n+2*sum((1-m/h)*(p[m]*e(-m*x/n)).real for m in range(1,h))
        assert abs(rhs-lhs)<2e-10
        c+=1
    total=sum(vals[(y-w)%n] for y in Y for w in Y)
    tr=n*n+2*sum((1-m/h)*abs(p[m])**2 for m in range(1,h))
    assert abs(total-tr)<2e-9
    return c

def comb(h,M):
    n=h*M;Y=[j*M for j in range(h) for _ in range(M)]
    D={}
    for x in Y:
        for y in Y:D[(y-x)%n]=D.get((y-x)%n,0)+1
    assert D=={j*M:n*M for j in range(h)}
    for m in range(-2*h,2*h+1):
        tr=sum(e(m*y/n) for y in Y)/n
        dual=sum(c*e(-m*t/n) for t,c in D.items())/(n*n)
        assert abs(dual-abs(tr)**2)<1e-12
        assert abs(dual-(m%h==0))<1e-12
    return 4*h+1

def main():
    rng=random.Random(310532)
    vr=fr=di=0
    for n in range(5,16):
        for Y in [list(range(n)),[0]*n]+[[rng.randrange(n) for _ in range(n)] for _ in range(3)]:
            for L in range(1,(n+3)//4):vr+=variance(n,Y,L)
            for h in range(2,min(n,7)):fr+=fejer(n,Y,h)
    for G in [2,3,5,7,9,13]:
        for M in [2,3,5,7]:di+=comb(G,M)
    fill=0; beta=1.27
    constant=max(m/beta**m for m in range(1,200))+1
    for n in range(101,1300,11):
        G=math.ceil(math.log(n)/math.log(beta));s,r=divmod(n,G)
        for m in range(1,min(3*G,112)):
            # Use irrationally rotated filler symbol numerically; envelope
            # independent of its rotation. The complete G-clock sums exactly.
            p=n-r if m%G==0 else 0
            if r and m%r==0:p+=r*e(m*math.sqrt(2))
            assert abs(p)<=constant*beta**m+1e-9
            fill+=1
    print(json.dumps({'exact_Jensen_variance_sites':vr,'physical_fejer_clock_identities':fr,
                      'exact_primal_dual_comb_controls':di,'nondivisible_clock_filler_trace_checks':fill},sort_keys=True))
if __name__=='__main__':main()
