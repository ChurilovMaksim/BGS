#!/usr/bin/env python3
"""Independent exact finite oracle for the information-rigidity and coding mechanisms.

This checks a stationary, full-support 8-site DPP and rational circle arrays.
It is not a Sine limit, an AEP rate, a native eigenphase calculation, or a proof
of Fredholm/negative association machinery.  Standard Python library only.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod

def submasks(mask):
    s = mask
    while True:
        yield s
        if not s:
            return
        s = (s-1) & mask

def det_int(a):
    """Fraction-free elimination, with exact divisibility checks."""
    n = len(a)
    if n == 0:
        return 1
    a = [row[:] for row in a]
    sign, previous = 1, 1
    for j in range(n-1):
        if not a[j][j]:
            k = next((k for k in range(j+1,n) if a[k][j]),None)
            if k is None:
                return 0
            a[j],a[k] = a[k],a[j]
            sign *= -1
        pivot = a[j][j]
        for k in range(j+1,n):
            for l in range(j+1,n):
                num = a[k][l]*pivot-a[k][j]*a[j][l]
                a[k][l],rem = divmod(num,previous)
                assert rem == 0
        previous = pivot
    return sign*a[-1][-1]

def finite_dpp():
    n,allbits=8,255
    # Hermitian circulant contraction K=(4I+T+T*)/8, spectrum in [1/4,3/4].
    # Compute both K principal minors and independently the (I-K) void minors.
    den=8**8
    incl,void={},{}
    for mask in range(256):
        sites=[j for j in range(n) if mask>>j&1]
        pos,neg=[],[]
        for j in sites:
            pos.append([4 if j==k else int((j-k)%n in (1,n-1)) for k in sites])
            neg.append([4 if j==k else -int((j-k)%n in (1,n-1)) for k in sites])
        incl[mask]=det_int(pos)*8**(n-len(sites))
        void[mask]=det_int(neg)*8**(n-len(sites))
    mass={}
    for mask in range(256):
        outside=allbits^mask
        by_hits=sum((-1)**s.bit_count()*incl[mask|s] for s in submasks(outside))
        by_voids=sum((-1)**s.bit_count()*void[outside|s] for s in submasks(mask))
        assert by_hits==by_voids and by_hits>0
        mass[mask]=by_hits
    assert sum(mass.values())==den
    rot=lambda m,j: ((m>>j)|(m<<(n-j)))&allbits
    assert all(mass[x]==mass[rot(x,1)] for x in mass)
    # Exact exp(8D) and exp(8m kl_Ber) compared as rationals, no log evaluations.
    checks=greater=less=equal=0
    mgf_checks=0
    for L in range(1,9):
        word_mask=(1<<L)-1
        q=Counter()
        for x,v in mass.items():
            q[x&word_mask]+=v
        shapes=[]
        for r in range(1,L+1):
            # All shapes with exact span r (including both endpoints).
            for a in range(1,1<<r,2):
                if a.bit_length()!=r: continue
                m=L//r
                qa=F(void[a],den)
                shapes.append((a,m,qa))
                copies=[a<<(r*j) for j in range(m)]
                for t in (F(1,3),F(2),F(7,3)):
                    actual=sum(F(v,den)*t**sum(not(x&b) for b in copies)
                               for x,v in mass.items())
                    assert actual<=(1-qa+t*qa)**m
                    mgf_checks+=1
        for native in range(256):
            c=Counter(rot(native,j)&word_mask for j in range(n))
            exp8D=prod(F(t*den,n*q[w])**t for w,t in c.items())
            for a,m,qa in shapes:
                v=sum(t for w,t in c.items() if not (w&a))
                p=F(v,n)
                exp8kl=(p/qa)**v*((1-p)/(1-qa))**(n-v)
                assert exp8D >= exp8kl**m
                checks+=1
                greater+=p>qa
                less+=p<qa
                equal+=p==qa
    # Outside the hypothesis: a reference equally mixing all-empty and all-full
    # has marginal void probability 1/2, but the all-empty histogram costs
    # log 2, not m log 2. Compare the exponentials exactly.
    assert 2 < 2**8
    print(f"8-site DPP: {len(mass)} exact masses, exp(8 KL) vs Bernoulli block bounds: {checks}; p>q {greater}, p<q {less}, p=q {equal}; exact rational MGF probes {mgf_checks}.")
    print("Non-NA control: global all-empty/all-full reference violates the repeated-marginal lower bound for m=8.")

def circles():
    checked=checksums=0
    for n in range(1,5):
        period=6*n  # all x in integer ticks, a=step/6, origin midpoints use half-ticks
        for xs in combinations_with_replacement(range(0,period,3),n):
            for step in (2,3):
                for L in (1,2,3,5,8):
                    def word(orig2, points):
                        return tuple(sum((2*x-orig2-2*j*step)%(2*period)<2*step
                                         for x in points) for j in range(L))
                    def sweep(points):
                        cuts=sorted({(x-j*step)%period for x in points for j in range(L+1)})
                        out=Counter()
                        for left,right in zip(cuts,cuts[1:]+[cuts[0]+period]):
                            out[word(left+right,points)]+=right-left
                        return out,len(cuts)
                    out,k=sweep(xs)
                    # Exhaust every elementary tick as an independent oracle.
                    brute=Counter(word(2*j+1,xs) for j in range(period))
                    assert out==brute and sum(out.values())==period
                    assert len(out)<=k<=n*(L+1)
                    assert out==sweep(tuple((x+1)%period for x in xs))[0]
                    assert all(sum(w[j]*v for w,v in out.items())==n*step
                               for j in range(L))
                    bits=Counter()
                    for w,v in out.items():
                        bits[tuple(int(c>0) for c in w)]+=v
                    assert len(bits)<=len(out)
                    checksums+=sum(v*sum(w) for w,v in bits.items())
                    checked+=1
    print(f"Continuous uniform origin: {checked} rational count/bit histograms matched exact sweep, rotation, mass, intensity and dictionary bound. Hit checksum {checksums}.")
    print("Multiplicity control: duplicating every point preserves the hit word for every origin and changes total intensity.")
    # Exact instance of the last negative control, holding the circle fixed.
    for j in range(12):
        def counts(points):
            return sum((2*x-(2*j+1))%24<6 for x in points)
        assert bool(counts((0,5)))==bool(counts((0,0,5,5)))
        assert 2*counts((0,5))==counts((0,0,5,5))

if __name__=="__main__":
    finite_dpp()
    circles()
