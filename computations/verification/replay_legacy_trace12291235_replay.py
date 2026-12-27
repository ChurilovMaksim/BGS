if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial,comb
# Hook identity via exact integer symmetric-function recurrence and direct elementary-complete product
def elementary(vals,p):
    e=[1]+[0]*p
    for v in vals:
        for i in range(p,0,-1):e[i]+=v*e[i-1]
    return e
def complete(vals,p):
    h=[1]+[0]*p
    for v in vals:
        for i in range(1,p+1):h[i]+=v*h[i-1]
    return h
cnt=0
for N in range(1,5):
    for vals in product(range(-2,3),repeat=N):
        for p in range(1,12):
            e=elementary(vals,p);h=complete(vals,p)
            direct=[(-1)**j*e[j]*h[p-j] for j in range(p+1)]
            hooks=[sum((-1)**i*h[p-j+i]*e[j-i] for i in range(j+1)) for j in range(min(p,N))]
            rhs=[0]*(p+1)
            for j,v in enumerate(hooks):
                rhs[j]+=(-1)**j*v;rhs[j+1]-=(-1)**j*v
            assert direct==rhs
            cnt+=1
print("exact paired-hook scalar coefficients",cnt)
# Rational trace-norm overlap for ranked computational projections and all modular Weyl permutations.
# Modulation phase unit => squared overlap simply # rows lying in both subspace after shift / dimension.
cnt=0
for dim in range(2,10):
    for a,b in product(range(1,dim+1),repeat=2):
        for shift in range(dim):
            rank=sum((j+shift)%dim<a for j in range(b))
            assert F(rank,dim)<=F(min(a,b),dim)
            cnt+=1
print("maximally entangled aperture overlap checks",cnt)
# Finite-component charge neutrality lower bound; two level and several skipped levels.
cnt=0;zeros=0
for labels in ((0,1),(0,2),(1,3),(0,1,2),(0,2,4),(1,2,3)):
    # enumerate possible lower charges by first index, solve last exactly
    for prefix in product(range(-85,86),repeat=len(labels)-1):
        s=-sum(v*41**j for v,j in zip(prefix,labels))
        m=41**labels[-1]
        if s%m:continue
        v=prefix+(s//m,)
        if any(v):
            assert sum(abs(x) for x in v)>=42
            zeros+=1
        cnt+=1
print("nonzero exact carry vectors",zeros,"of",cnt,"neutral candidates")
assert 41-1682*41+41*1681==0
assert F(41)-F(1682,41)+F(41,1681)==0
# Character orthogonality conditions behind discrete and continuous reserve construction.
cnt=0
for r in range(1,9):
    P=41**r; ks=[41**j for j in range(r)]
    for i,j in product(range(r),repeat=2):
        assert ((ks[i]-ks[j])%P==0)==(i==j)
        assert (ks[i]+ks[j])%P!=0
        cnt+=1
    L=2*ks[-1]+1
    for i,j in product(range(r),repeat=2):
        assert ((ks[i]-ks[j])%L==0)==(i==j)
        assert (ks[i]+ks[j])%L!=0
        cnt+=1
print("finite phase polydisk and reserve orthogonality constraints",cnt)
# Exact partition singleton/attachment cancellation for connected margins.
def partitions(seq):
    if not seq:yield [];return
    first=seq[0]
    for p in partitions(seq[1:]):
        yield [[first]]+[a[:] for a in p]
        for i in range(len(p)):
            q=[a[:] for a in p];q[i].append(first);yield q
cnt=0
for n in range(2,9):
    for i in range(n):
        grouped={}
        for p in partitions(list(range(n))):
            coeff=(-1)**(len(p)-1)*factorial(len(p)-1)
            q=tuple(sorted(tuple(sorted(x for x in b if x!=i)) for b in p if any(x!=i for x in b)))
            grouped[q]=grouped.get(q,0)+coeff
            cnt+=1
        assert all(v==0 for v in grouped.values())
print("connected partition removal cancellations",cnt)
# Discrete root compatibility and protected prefix algebra tested exact integer ratios.
cnt=0
for nstar in range(1,9):
    for n0 in range(nstar+1):
        for a in (0,1,2,40,41,42,41**max(0,nstar-1)-1,41**nstar-1):
            shift=F(a,41**nstar)
            for n in range(n0,nstar+2):
                phase_turn=(shift*41**n)%1
                assert (phase_turn*41)%1==(shift*41**(n+1))%1
                if n>=nstar:assert phase_turn==0
                if shift%1:assert min(shift%1,1-shift%1)>=F(1,41**nstar)
                cnt+=1
print("exact coherent digit/repeat phase identities",cnt)
# Threshold and exponent checks arithmetically (relative rate slack)
assert F(5,10**4)-F(2,10**4)==F(3,10**4)
assert 2*(F(5,10**4)-F(2,10**4))==F(6,10**4)
assert F(5,10**4)+2*F(1,10**4)<F(8,10**4)<F(1,1000)
# Radial analytic zero-free bound uses positivity (R*.415<1)
assert F(415,1000)*F(6,5)<1
print("exact numerical slack guards")
