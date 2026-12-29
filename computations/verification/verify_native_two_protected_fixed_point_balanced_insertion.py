"""Exact finite index controls for the native balanced insertion sector.
These do not verify hyperbolic shadowing, weighted equidistribution, action
ribbons, or asymptotic W6 estimates.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
import math

P=-1
Q=-2

def make_word(d,t,l,k):
    return list(range(t)) + [Q]*k + list(range(t,d)) + [P]*l

def shift(x,v):
    y=[None]*len(x)
    for j,z in enumerate(x):
        y[(j+v)%len(x)]=z
    return y

def run():
    pair_checks=entries=distinct_checks=0
    for d in [17,20,25,32,41]:
        for l in range(2,5):
            for k in range(2,5):
                m=d+l+k
                # Both source corridors much longer than seam shifts.
                for t in range(2*(l+k),d-2*(l+k)+1):
                    a=make_word(d,t,l,k)
                    af={z:i for i,z in enumerate(a) if z>=0}
                    # v aligns second source start. w is shift of q-start.
                    for v in range(-l+1,l):
                        for w in range(-k+1,k):
                            tp=t+w-v
                            if not 0<tp<d:
                                continue
                            b=shift(make_word(d,tp,l,k),v)
                            assert any(x==y==P for x,y in zip(a,b))
                            assert any(x==y==Q for x,y in zip(a,b))
                            bf={z:i for i,z in enumerate(b) if z>=0}
                            for i in range(d):
                                j=(i+v)%d
                                if af[j]!=bf[i]:
                                    # The paired first/second source forecasts
                                    # are each opposite the SAME inserted point.
                                    assert a[bf[i]] in (P,Q)
                                    assert a[bf[i]]==b[af[j]]
                                entries+=1
                            pair_checks+=1
                    # Length-balanced words from same source cannot coincide
                    # under any cyclic shift, tested without requiring l/k
                    # block overlap (different counts of P, Q also suffice
                    # for this unique-label schematic; physical proof uses
                    # actual source goodness because physical p/q visits exist).
                    a1=make_word(d,t,l+1,k)
                    b1=make_word(d,t,l,k+1)
                    assert len(a1)==len(b1)==m+1
                    for v in range(m+1):
                        assert a1!=shift(b1,v)
                        distinct_checks+=1
    assert pair_checks>0
    scale_checks=0
    for n in range(1,151):
        N=41**n
        for lambda_p in [Fraction(57,10),Fraction(58,10),Fraction(59,10)]:
            for b in [1,3,7]:
                # Exact ceiling via integer/rational comparisons rather than
                # floating log at these giant dimensions.
                r0=max(0,int(n*math.log(41)/math.log(float(lambda_p))))
                while lambda_p**r0<N:
                    r0+=1
                while r0 and lambda_p**(r0-1)>=N:
                    r0-=1
                r=r0+b
                value=N/(lambda_p**r)
                assert 1/lambda_p**(b+1)<value<=1/lambda_p**b
                assert (41**n)%2==1
                scale_checks+=1
    print(f"PASS {pair_checks} overlapping same-length descriptions, {entries} matched source entries, {distinct_checks} balanced word seam checks, {scale_checks} exact critical scales/odd protected signs")
if __name__=="__main__":
    run()
