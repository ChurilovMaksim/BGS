"""Finite algebra/clock/interval controls for linked weighted null-core candidate.
No actual nonlinear seam/Markov/quantum transfer simulation."""
import json, random
from fractions import Fraction as F
import math
rng=random.Random(310711)
# Exact positive two-cone mixing weights.
mask_cases=0
for _ in range(1200):
    A,B,C,E=(F(rng.randrange(1,100),10) for _ in range(4))
    mass=A*E+B*C
    kappa=min(A,C)/2
    wp=kappa*E/mass; wm=kappa*B/mass
    assert 0<wp<=1 and 0<wm<=1
    assert -A*wp-C*wm==-kappa and B*wp-E*wm==0
    mask_cases+=1

# Core mixed derivative / geometric normalization and scalar amplification.
# Choose synthetic generous local constants; asymptotic proof allows arbitrarily
# small fixed κ, hence sufficiently many distinct integer L as N→∞.
def weight(m,N):
    x=1-4*abs(F(m,N)-F(3,2)); return 16*max(F(0),x)**2
ratio_cases=0; maxLused=0
for N in [10000001,30000001]:
    h=round(1.30*N); s=round(.24*N)
    p=h+s; g=F(7*N,4)-p
    assert h>N and 0<g<s and 2*(s+g)<N and p+N-2*s-g>F(7*N,4)
    kk=F(1,2)**2; M=8
    sumr=F(0); used=0
    for L in range(round(.190*N),round(.200*N)):
        P=s+L; pp=h+P; gg=F(7*N,4)-pp
        assert gg>0 and gg<P and 2*(P+gg)<N and pp+N-2*P-gg>F(7*N,4)
        rat=kk*F(P,N)**2*weight(pp,N)/(M*weight(p,N))
        assert rat>0
        used+=1
        if sumr+rat>=1:
            theta=(1-sumr)/rat
            assert 0<theta<=1 and sumr+theta*rat==1
            sumr+=theta*rat
            break
        sumr+=rat
    assert sumr==1
    maxLused=max(maxLused,used); ratio_cases+=1

# Cyclic interval guard and bounded designated-run presentation controls.
interval_cases=0; max_overlap=0
for P in range(50,150):
    J=2; a=round(.24*P); C=1
    starts=[]
    for t in rng.sample(list(range(P)),P):
        if all(min((t-u)%P,(u-t)%P)>=a-C*J for u in starts):
            starts.append(t)
    count_bound=P//(a-C*J)
    assert len(starts)<=count_bound and count_bound<10
    # Mixed chart labels produce only probability weights ≤1/cut.
    weights=[]
    for _ in starts:
        q=[F(rng.randrange(1,100)) for _ in range(3)]
        q=[v/sum(q) for v in q]
        r=[F(rng.randrange(1,100)) for _ in range(4)]
        r=[v/sum(r) for v in r]
        w=sum(u*v*F(rng.randrange(0,100),100) for u in q for v in r)
        weights.append(w)
    assert sum(weights)/count_bound<=1
    interval_cases+=1

# Feasible intersections of equal 4J core guard blocks overlap <J;
# union length≥3J per event and multiplicity≤2, cyclic included.
guard_cases=0; ie_cases=0
for _ in range(500):
    s=rng.randrange(100,300); J=rng.randrange(2,8); length=4*J
    occ=[]; blocks=[]
    for t in rng.sample(list(range(s)),s):
        block={(t+i)%s for i in range(length)}
        if all(len(block & other)<J for other in blocks):
            blocks.append(block);occ.append(t)
    union=set().union(*blocks)
    multiplicities=[sum(k in b for b in blocks) for k in range(s)]
    assert len(union)>=3*J*len(blocks)
    assert max(multiplicities)<=2
    max_overlap=max(max_overlap,max(multiplicities))
    guard_cases+=1
    # Abstract exact scalar Möbius check for up to 8 actual events:
    vals=[F(rng.randrange(0,31),31) for _ in range(rng.randrange(1,9))]
    target=1-math.prod(1-u for u in vals)
    ie=F(0)
    for k in range(1,1<<len(vals)):
        idx=[i for i in range(len(vals)) if k>>i &1]
        ie+=(-1)**(len(idx)+1)*math.prod(vals[i] for i in idx)
    assert ie==target
    ie_cases+=1
print(json.dumps(dict(status='PASS',mask_cases=mask_cases,ratio_cases=ratio_cases,
 max_distinct_L_used=maxLused,interval_cases=interval_cases,guard_cases=guard_cases,
 ie_cases=ie_cases,max_overlap=max_overlap),sort_keys=True))
