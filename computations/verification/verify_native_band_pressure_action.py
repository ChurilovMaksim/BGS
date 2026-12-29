"""Finite pressure-certificate controls only. Never an asymptotic verification."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json
getcontext().prec=72
C=Counter()
def dec(x): return D(x.numerator)/D(x.denominator)
def ps(y):
    assert y>0
    return (2/y).ln()+y/2-1 if y<2 else D(0)
def delta(s,l): return max(Q(0),l*s-Q(1,2))
# Exact summation by parts + one budget for all weighted string tails. Use
# alternating negative/positive signed masses rather than a pointwise cap.
for k in range(1,6):
    for xs in product((-2,0,3),repeat=k):
        st=[sum(xs[i:]) for i in range(k)]
        b=max([0]+st)
        for inc in ((1,)*k,tuple(range(1,k+1)),tuple(int(i%2==0) for i in range(k)),tuple(range(k,0,-1))):
            direct=sum(sum(inc[:i+1])*x for i,x in enumerate(xs))
            byparts=sum(a*x for a,x in zip(inc,st))
            assert direct==byparts and direct<=sum(inc)*b
            C['exact_signed_Abel_and_budget']+=1
# Exact interval layer lengths, including endpoints, and physical 1/t weight.
for N in range(5,65):
    grid=[Q(m,N) for m in range(N+1,2*N)]
    for e in [Q(1,4),Q(1,7),Q(1,9),Q(1,17),Q(1,33),Q(3,8)]:
        l=(1+e)/4
        us=[max(Q(0),l-1/(2*t)) for t in grid]
        assert us==sorted(us) and max(us)<=e/4
        for a in range(8):
            s=e*a/32
            exact=max(Q(0),2-max(Q(1),1/(2*(l-s))))
            ticks=[i for i in range(len(grid)) if us[i]>s]
            assert ticks==list(range(len(grid)-len(ticks),len(grid)))
            assert abs(Q(len(ticks),N)-exact)<=Q(2,N)
            C['exact_terminal_layer_and_one_tick']+=1
        # empirical signed excess: pointwise 0<=density<=1 is false, but
        # every terminal interval of alternating density 0,2 has excess <=1.
        weights=[2*(j%2) for j in range(len(us))]
        excess=sum(u*(w-1) for u,w in zip(us,weights))
        assert excess<=max(us)
        C['clustered_tail_not_pointwise']+=1
tol=D(10)**-65
for y,x,r in product(range(1,20),range(1,28),range(1,6)):
    yy=D(y)/4;xx=D(x)/6; rr=D(r)
    g=max(D(0),1/yy-D(1)/2)
    assert rr*ps(xx/rr)+tol>=rr*ps(yy)+g*(rr*yy-xx)
    C['heterogeneous_convex_support']+=1
# Independent primitive on a constant-density band, exact cancellation at edge:
# I=(1+e/2)log(1+e)-e. Verify representation and the error O(e^4).
for den in (2,3,7,10,20,37,100,10**3,10**4,10**6,10**9,10**12):
    e=1/D(den);l=(1+e)/4;a=1/(2*l)
    direct=(1+e/2)*(1+e).ln()-e
    def prim(t):return l*t*((2*l*t).ln()-2)+t.ln()/2
    assert abs(direct-(prim(D(2))-prim(a)))<tol and direct>0
    z=direct/e**3
    assert abs(z-D(1)/12)<e/8
    C['high_precision_cubic_primitive']+=1
# Pointwise large local deficit certifies gap even when the global Jensen test
# vanishes. Conversely a lower bound cannot be deduced for every individual clock.
l=D('0.30'); e=4*l-1
assert l<D(2).ln()/2 and ps(D(2).ln()/l)==0 and (1+e/2)*(1+e).ln()-e>0
assert ps(D(3))==0 and ps(D(1))>0
C['global_Jensen_and_false_necessity_controls']=2
# The signed total, not absolute individual path weights, gives exact sign halves.
for vals in product(range(-2,3),repeat=4):
    p=sum(max(0,x) for x in vals);n=sum(max(0,-x) for x in vals)
    v=sum(abs(x) for x in vals);j=sum(vals)
    assert 2*p==v+j and 2*n==v-j
    C['signed_mass_split']=C['signed_mass_split']+1
print(json.dumps(dict(C),sort_keys=True,indent=2))
