"""Finite exact staircase/Parseval algebra; separate floating checks and no native spectrum simulation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import combinations_with_replacement
import cmath, json, math, random
r=random.Random(74142)
def B(x):
    z=x%1
    return z*z-z+F(1,6)
def test(xs):
    n=len(xs); xs=sorted(map(F,xs)); g=F(n,2)-sum(xs)/n
    ds=[i+F(1,2)-x-g for i,x in enumerate(xs)]
    assert sum(ds)==0
    v=sum(d*d for d in ds)/n
    assert sum(B((x-y)/n) for x in xs for y in xs)==2*(v+F(1,12))
    assert (not v)==all((x-y)%n==1 for x,y in zip(xs,xs[-1:]+xs[:-1])) if n>1 else True
    for k in range(1,7):
        def prim(t):return t**(k+1)/(k+1)
        horiz=F(0); cuts=[F(0)]+xs+[F(n)]
        for i,(l,h) in enumerate(zip(cuts,cuts[1:])):horiz+=prim(i-l-g)-prim(i-h-g)
        vert=sum(prim(d+F(1,2))-prim(d-F(1,2)) for d in ds)
        assert horiz==vert
    return v
cases=ties=0
for n in range(2,7):
    grid=[F(i*n,5) for i in range(5)]
    for arr in combinations_with_replacement(grid,n):
        test(arr); cases+=1;ties+=int(len(set(arr))<len(arr))
for n in range(2,15):
    for j in range(15):
        X=[F(r.randrange(21*n),21) for i in range(n)];v=test(X)
        assert test([(x+F(17,21))%n for x in X])==v;cases+=2
cluster=0
for q in range(1,8):
    for k in range(1,13):
        arr=[F(i*k)+F(k-1,2) for i in range(q) for _ in range(k)]
        n=q*k;g=F(n,2)-sum(arr)/n;ds=[i+F(1,2)-x-g for i,x in enumerate(arr)]
        assert sum(d*d for d in ds)/n==F(k*k-1,12);cluster+=1
alias=0
for n in range(6,231):
    for m in range(1,(n+3)//4):
        for h in range(m):
            assert all((m+s)%n for s in range(-h,h+1,2));alias+=1
float_checks=0
for n in (41,82,123,164):
    for h in (1e-2,1e-3,1e-4):
        k=n//41; a=[(2*math.pi/n)*(i+h*math.cos(2*math.pi*i/41)) for i in range(n)]
        z=sum(cmath.exp(1j*k*t) for t in a)/n
        assert abs(z-1j*math.pi*h/41)<h*h/20+1e-13;float_checks+=1
assert test([F(0)]*5)>0 and test([F(i) for i in range(5)])==0
print(json.dumps(dict(status='pass',exact_staircase_and_Bernoulli_arrays=cases,exact_graph_moment_degrees=6,exact_exhaustive_tied_cases=ties,exact_cluster_variances=cluster,exact_no_alias_degree_cases=alias,separate_floating_first_variation_checks=float_checks,negative_unshifted_or_unremoved_cluster=True,native_asymptotic_simulated=False),sort_keys=True))
