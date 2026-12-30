#!/usr/bin/env python3
"""Finite exact replay only. The density-one/infinite claims are analytic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from random import Random
import json

# Outward-rounded elementary symmetric sums at denominator S.
S = 10**60
limit = 300_000
is_prime = bytearray(b'\x01')*(limit+1)
is_prime[:2] = b'\x00\x00'
for p in range(2, isqrt(limit)+1):
    if is_prime[p]:
        is_prime[p*p:limit+1:p] = bytes((limit-p*p)//p+1)
P = [p for p in range(3, limit+1, 2) if is_prime[p]]
assert len(P) == 25_996
lo = [S]+[0]*9
hi = lo.copy()
for p in P:
    for j in range(9, 0, -1):
        lo[j] += lo[j-1]//p
        hi[j] += (hi[j-1]+p-1)//p
assert all(0 <= lo[j] <= hi[j] for j in range(10))
W = (10**40-10**39)//2
lower = Q(sum((-1)**(j-4)*comb(j-1,3)*(lo[j] if j%2==0 else hi[j]) for j in range(4,10)),S)
correction = Q(sum(comb(j-1,3)*comb(len(P),j) for j in range(4,10)),W)
assert lower-correction > Q(172,1000)
# The truncated indicator is valid for every possible b in the sieve.
for b in range(len(P)+1):
    assert sum((-1)**(j-4)*comb(j-1,3)*comb(b,j) for j in range(4,min(9,b)+1)) <= int(b>=4)

# Finite constants from the original kick and arithmetic period.
C=Q(6,5)
E=Q(416,1000)
assert 6**100 < 10**78
assert C*C*12/101 < Q(415,1000)**2
# second term <= C² sqrt(12r)/2 * 10^-40, r<=4N/3 <=4*10^40/3.
assert C**4*4*10**40*Q(1,10**40)**2 < Q(1,1000)**2
assert Q(415,1000)+Q(1,1000)==E
assert 1-Q(1,2)*(Q(7,4)*E)**2 > Q(735,1000)
R4=Q(4,3)*Q(6,5)*Q(8,7)*Q(12,11)/8
assert R4<Q(1,4)
assert 8*Q(735,1000)**2>Q(430,100)

def tent(x):
    return 16*max(0,1-4*abs(x-Q(3,2)))**2
for den in range(4,90):
    for num in range(1,den//4+1):
        R=Q(num,den)
        peak=Q(3,2)//R
        x=Q(3,2)-peak*R
        assert tent(peak*R)+tent((peak+1)*R)>=32*(1-2*R)**2>=8
# Direct rational evaluation of the flux on atomic elementary intervals.
def flux_data(sources,ds):
    endpoints={Q(0),Q(1)}
    for x,d in zip(sources,ds):
        endpoints.add(x)
        endpoints.add((x+d)%1)
    def H(z):
        return sum((1 if d>0 else -1) for x,d in zip(sources,ds) if
                   (d>0 and (z-x)%1<d) or (d<0 and (x-z)%1<-d))
    es=sorted(endpoints)
    flux=sum((v-u)*H((u+v)/2)**2 for u,v in zip(es,es[1:]))
    return H,flux

def count_window(xs,z,l):
    return sum((x-z)%1<l for x in xs)

def get_count_energy(xs,l):
    ends=sorted({Q(0),Q(1),*xs,*((x-l)%1 for x in xs)})
    integral=sum((v-u)*count_window(xs,(u+v)/2,l)**2 for u,v in zip(ends,ends[1:]))
    # Exact overlap formula on the circle, valid for l<=1/2.
    shifted=sum(max(0,l-abs(x-y+j)) for x in xs for y in xs for j in (-1,0,1))
    assert integral==shifted
    return integral

rng=Random(882331)
flux_checks=0
pair_checks=0
for r in range(1,32):
    for rep in range(18):
        c=[rng.randrange(5) for _ in range(r)]
        if not any(c): c[0]=1
        n=sum(c); cs=max(c); D=Q(sum(a*a for a in c),n)
        shift=Q(rng.randrange(1,20),37)
        a=[(Q(k,r)+shift)%1 for k,v in enumerate(c) for _ in range(v)]
        d=[Q(rng.randrange(-8,9),16) for _ in a]  # seams, ties, ±1/2
        b=[(x+di)%1 for x,di in zip(a,d)]
        H,EH=flux_data(a,d)
        l1=sum(abs(di) for di in d)
        l2=sum(di*di for di in d)
        assert EH<=cs*(3*l1+2*r*l2)
        assert l1*l1 <= n*l2
        l=Q(1,max(2,r+1))
        assert get_count_energy(a,l)==l*n*D
        get_count_energy(b,l)
        pair_checks+=2
        ends=sorted({Q(0),Q(1),*a,*b,*((x-l)%1 for x in a+b)})
        err=Q(0)
        for u,v in zip(ends,ends[1:]):
            z=(u+v)/2
            delta=count_window(b,z,l)-count_window(a,z,l)
            assert delta==H(z)-H((z+l)%1)
            err+=(v-u)*delta**2
        assert err<=4*EH
        flux_checks+=1

print(json.dumps({'odd_prime_count':len(P),'count_lower_decimal':float(lower),'count_floor_error_decimal':float(correction),'guaranteed_population_fraction':float(lower-correction),'literal_min_energy':float(8*Q(735,1000)**2),'r_over_n_four_primes':float(R4),'sieve_indicator_checks':len(P)+1,'finite_flux_checks':flux_checks,'exact_ordered_pair_integrals':pair_checks},sort_keys=True, indent=2))
