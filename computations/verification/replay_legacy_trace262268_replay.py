if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd,isqrt
from collections import Counter
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def mul(a,b,m=None):
    v=(a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    return tuple(x%m for x in v) if m else v
def pw(a,n,m=None):
    r=(1,0)
    while n:
        if n&1:r=mul(r,a,m)
        a=mul(a,a,m);n//=2
    return r
# CRT Gauss |Fhat| exactly, using additive cyclic group-ring coefficients
# Unit coefficient c at modulus M=2D, A=c or -2c. For each t, difference phase sum in x
# vanishes unless M | 2 A t; in exceptional t=0,D, survives as M phase.
count=0
for M in range(2,62,4):
    for c in range(1,M):
        if gcd(c,M)!=1:continue
        for A in (c,-2*c):
            for t in range(M):
                hh=Counter((A*((x+t)**2-x*x))%M for x in range(M))
                coeff=2*A*t
                g=gcd(coeff,M)
                want=Counter({(A*t*t+j*g)%M:g for j in range(M//g)})
                assert hh==want
                if t not in (0,M//2):assert g<M
                else:assert g==M
                count+=1
            active=[k for k in range(M) if (A*(M//2)**2-k*(M//2))%M==0]
            assert len(active)==M//2
print("CRT one-dimensional exact difference distributions",count)
# Pell and prime-rank arithmetic: all odd primes p<=401, exact no factorization required for identities.
count=0
for p in range(3,402,2):
    if not prime(p):continue
    h,y=pw((1,1),p);hm,ym=pw((1,1),3*p);K=4*h*h+3
    assert hm==h*K and gcd(h,K)==1
    assert h*h-2*y*y==-1 and pw((3,2),p,2*h)==(1,0)
    assert pw((3,2),3*p,K)==(1,0)
    assert pw((3,2),p,K)!=(1,0)
    if p!=3: assert K%7==0 and h%7!=0
    else: assert K==199 and K%7!=0
    # Exact seven valuations via n=3p, 1+v7(p)
    v=hm;a=0
    while v%7==0:v//=7;a+=1
    assert a==1+(p==7)
    count+=1
print("Pell factorisation, coprimality, no K folding and v7",count)
# All small prime factors of K for prime p<=31, rank exact.
count=0
for p in range(3,32,2):
    if not prime(p):continue
    h,y=pw((1,1),p);K=4*h*h+3
    for q in range(3,10002,2):
        if K%q or not prime(q):continue
        r=3 if q==7 else 3*p
        assert pw((3,2),r,q)==(1,0)
        for d in {1,3,p}:
            if d<r: assert pw((3,2),d,q)!=(1,0)
        count+=1
print("prime factor exact order checks",count)
# Exact character quadrature on split lines. Tr((a+b√2)(u+v√2))=2au+4bv.
count=0
for q in range(3,102,2):
    if not prime(q):continue
    ss=[s for s in range(q) if s*s%q==2]
    for s in ss:
        # Ideal gamma a+s*b=0; annihilator beta=(s*t,t) since 2a s+4b=2s(a+s*b)
        for a in range(-q//2,q//2+1):
            for b in range(-q//2,q//2+1):
                hh=Counter((2*a*s*t+4*b*t)%q for t in range(q))
                if (a+s*b)%q==0:
                    assert hh=={0:q};assert (a*a-2*b*b)%q==0
                else:assert len(hh)==q and set(hh.values())=={1}
                count+=1
print("split line character orthogonality exact cases",count)
# Exact cusp recurrence/endpoint norm controls, all beta at odd q<=101 using eps=1/16.
# For each beta, iterate actual residues until repeated; near run with k>=3.
# The simultaneous endpoint norm proof gives stronger constant 70.
ld=F('5.82842712474619');lu=F('5.82842712474620')
assert (ld-3)**2<8<(lu-3)**2
eps=F(1,16);count=0
for q in range(3,102,2):
    if not prime(q):continue
    for a in range(q):
        for b in range(q):
            if not a and not b:continue
            aa,bb=a,b
            run=[]
            for j in range(10):
                z=(2*aa)%q
                z=z-q if 2*z>q else z
                if abs(z)*16<=q:run.append(z)
                else:break
                aa,bb=mul((aa,bb),(3,2),q)
            k=len(run)
            if k<3:continue
            # trace beta and trace beta lambda exact, subtract chosen nearest integer.
            t0=2*a;t1=6*a+8*b
            n0=(t0-run[0])//q;n1=(t1-run[1])//q
            assert t0-run[0]==q*n0 and t1-run[1]==q*n1
            delta=(8*a-4*q*n0,8*b-q*(n1-3*n0))
            nm=delta[0]**2-2*delta[1]**2
            assert nm!=0 and (delta[0]%q,delta[1]%q)==(8*a%q,8*b%q)
            if (a*a-2*b*b)%q==0: assert nm%q==0 and ld**(k-1)<=70*eps**2*q
            else: assert ld**(k-1)<=70*eps**2*q*q
            for j in range(1,k-1):assert run[j+1]==6*run[j]-run[j-1]
            count+=1
print("nonzero cusp runs at least three, exact recurrence and norm",count)
# Constant 70 from K>=2, lambda>5.8.
assert F(64)/(1-F(1,1)/F('5.8')**2)**2<70
# q=2 counterexample: trace every power even.
for j in range(20):assert (2*pw((3,2),j)[0])%2==0
print("q=2 unrestricted cusp counterexample confirmed")
# Exact finite threshold comparisons (sufficient rounded eta values, not iff).
base8=F('1.9154753')**2/F('2.4586893');base16=F('1.6677')**2/F('2.4586893')
# B^(1+eta) < lambda^(1/3); raise to 3 times denominator.
for B,e in [(base8,F('.4678')),(base16,F('3.766'))]:
    x=1+e
    assert B**(3*x.numerator)<ld**x.denominator
# q lower threshold rate vs actual base for eta<=.578.
rlo=(1+F('1.4142135623730950488'))/F('1.28359')
assert F('1.4142135623730950488')**2<2
x=1+F('.578')
assert base8**x.numerator<rlo**x.denominator
# prose eta16=3.77 can fail (no iff). Exact robust counter-bound.
x=1+F('3.77')
assert base16**(3*x.numerator)>lu**x.denominator
print("exact sufficient eta cutoffs (.4678,3.766,.578), invalid iff 3.77")
# Finite projection vs full cubic trace demonstration.
# A=[[0,1],[1,1]], P=diag(1,0). PAP=0, but (A^3)_00=1.
def matmul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
A=[[0,1],[1,1]];P=[[1,0],[0,0]]
PAP=matmul(matmul(P,A),P)
assert matmul(matmul(PAP,PAP),PAP)==[[0,0],[0,0]]
assert matmul(matmul(P,matmul(matmul(A,A),A)),P)==[[1,0],[0,0]]
print("finite projection cubic identity not exact for unprojected operator")
