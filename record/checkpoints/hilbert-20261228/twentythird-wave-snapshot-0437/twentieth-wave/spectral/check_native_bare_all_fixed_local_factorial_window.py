if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
from math import prod, ceil
from collections import Counter
from random import Random
P=41
a=F(41,5)
def v_trunc(x,n):
    r=0
    while r<n and x%P==0:
        x//=P
        r+=1
    return r

def multiplicities_from_clocks(n):
    T=5*P**(n-1)
    arr=[0]*T
    for depth in range(1,n+1):
        step=P**(n-depth)
        for l in range(0,T,step): arr[l]+=8
    arr[0]+=1
    return arr

def fall(z,k):
    return prod(z-i for i in range(k)) if z>=k else 0

# Exact physical comb, all coordinates including singleton; compare arithmetic tail law.
comb_checks=0
pair_checks=0
for n in range(1,5):
    arr=multiplicities_from_clocks(n); T=len(arr); N=P**n
    assert sum(arr)==N
    actual=Counter(arr); expected=Counter()
    for j in range(n-1): expected[8*(1+j)]+=T//P**j-T//P**(j+1)
    expected[8*n]+=4; expected[8*n+1]+=1
    assert actual==expected
    for l,r in enumerate(arr):
        assert r==8*(1+v_trunc(l,n-1))+(l==0)
        comb_checks+=1
    # Pair exact in finite comb, via independent simultaneous congruence probability.
    for d in [0,1,-1,2,-2,40,41,-41,42,82,41**2,41**3,5*41**(n-1)]:
        exact=sum(r*arr[(l+d)%T] for l,r in enumerate(arr))
        # Baseline from 8 sums of divisibility indicators, plus exact fixed singleton.
        baseline=64*sum(T//P**max(j,k) for j in range(n) for k in range(n) if d%P**min(j,k)==0)
        correction=8*(1+v_trunc(d,n-1))+8*(1+v_trunc(-d,n-1))+(d%T==0)
        assert exact==baseline+correction
        pair_checks+=1
        if d%T==0: assert sum(fall(r,2) for r in arr)==exact-N
    for p in range(1,9):
        moment=F(sum(r**p for r in arr),N)
        bound=F(1,a)*sum(F((8*(j+1)+1)**p,P**j) for j in range(n))
        assert moment<=bound
# Exact finite CRT coupling, independent uniform residue modulo 5 and 41^(n-1).
crt_checks=0
for n in range(1,4):
    mod=P**(n-1); T=5*mod; seen=set()
    arr=multiplicities_from_clocks(n)
    for h in range(mod):
        for z in range(5):
            j=h+mod*((z-h)*pow(mod,-1,5)%5)
            seen.add(j)
            assert j%mod==h and j%5==z
            for lag in [-43,-2,-1,0,1,2,43]:
                assert arr[(j+lag)%T]==8*(1+v_trunc(h+lag,n-1))+((j+lag)%T==0)
                crt_checks+=1
    assert seen==set(range(T))
# Infinite-law geometric first/second exact sums and finite tail error.
EZ=F(41,40); EZ2=F(41*42,40**2)
assert 8*EZ==a
assert (64*EZ2-8*EZ)/a==F(37,5)
assert 64*EZ2/a==F(42,5)
assert 1-1/a==F(36,41)
for r in range(0,8):
    # Sum all terms with min(j,k)<=r by a finite number of exact geometric tails.
    band=sum(F(1,P**max(j,k)) for j in range(r+1) for k in range(r+1))
    side=2*(r+1)*F(1,P**(r+1))*F(P,P-1)
    assert band+side==EZ2*(1-F(1,P**(r+1)))
# Independent common-origin hard interval integration for finite comb: length L/a=q+rho.
# Formula from uniform offset equals direct enumeration of offset breakpoints and ordered labels.
interval_checks=0
for n in [1,2,3]:
    arr=multiplicities_from_clocks(n); T=len(arr)
    for L in [F(1),a,F(11,10)*a,2*a,F(29,10)*a]:
        l=L/a; q=int(l); rho=l-q
        # All origins J+R, integrations between tooth crossings at rho.
        for k in range(1,7):
            fsum=0; dsum=0
            for J in range(T):
                c0=sum(arr[(J+j)%T] for j in range(1,q+1))
                c1=c0+arr[(J+q+1)%T]
                fsum+=(1-rho)*fall(c0,k)+rho*fall(c1,k)
                # Exact integral on scaled [0,1) by midpoint count in (R,R+l).
                for b,c in [(F(0),1-rho),(1-rho,F(1))]:
                    if c>b:
                        R=(b+c)/2
                        ids=[j for j in range(0,q+3) if R<j<R+l]
                        dsum+=(c-b)*fall(sum(arr[(J+j)%T] for j in ids),k)
            assert fsum==dsum
            if k==1: assert fsum/T==L
            interval_checks+=1
# Exact parameter choices and interpolation exponents in all fixed-order windows.
exponent_checks=0
for k in range(3,19):
    for eta in [F(j,100*k) for j in range(-10,100,7)]:
        assert eta<F(1,k)
        s=F(k-1)+ (1/eta-k)/2 if eta>0 else F(k)
        assert s>k-1 and s>=2 and eta*(s+1)<1
        p=ceil((k*(s-1)+1)/(s+1-k))
        assert p*(s+1-k)>=k*(s-1)+1
        exponent_checks+=1
rng=Random(1980)
for s in range(2,9):
    for _ in range(17):
        x=[F(rng.randrange(-30,31),rng.randrange(1,9)) for _ in range(41)]
        maximum=max(map(abs,x))
        assert sum(abs(z)**s for z in x)<=maximum**(s-2)*sum(z*z for z in x)
        exponent_checks+=1
print(f'PASS: {comb_checks} exact native multiplicities; {pair_checks} finite congruence pair identities; {crt_checks} CRT-local coupling checks; 8 exact infinite separation coefficients; {interval_checks} exact origin-averaged factorial interval controls; {exponent_checks} interpolation/eligibility controls.')
print('Finite/rational tests only: no numerical proof of actual eigenphase matching, DCT, fixed-coupling BGS or full asymptotic transfer.')
