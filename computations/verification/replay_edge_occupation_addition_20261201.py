"""Finite exact replay for numbered-edge trace combinatorics (no asymptotic inference)."""
from itertools import product, permutations
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, factorial, prod

def ck(p):
    if not p:
        raise ArithmeticError("edge occupation replay mismatch")

def one_cycle(p):
    seen={0}
    i=p[0]
    while i not in seen:
        seen.add(i);i=p[i]
    return len(seen)==len(p) and i==0

def rank(p):
    seen=set(); c=0
    for i in range(len(p)):
        if i not in seen:
            c+=1
            while i not in seen:
                seen.add(i);i=p[i]
    return len(p)-c

tests=0; cyclic=0; folded=0
for N,max_m in ((2,7),(3,6),(4,5)):
    for m in range(2,max_m+1):
        ps=[p for p in permutations(range(m)) if one_cycle(tuple(p[(j+1)%m] for j in range(m)))]
        for a in (F(0),F(1,3),F(3,5)):
            P=[[a*(i==j)+(1-a)/N for j in range(N)] for i in range(N)]
            grouped=defaultdict(list)
            for x in product(range(N),repeat=m):
                edges=tuple(sorted(Counter(zip(x,x[1:]+x[:1])).items()))
                grouped[edges].append(x)
            exact=F(0); recovery=F(0)
            for ed,words in grouped.items():
                w=prod(P[u][v]**n for (u,v),n in ed)
                exact+=w*len(words)**2
                d=prod(factorial(n) for _,n in ed)
                for x in words:
                    k=sum(all(x[j]==x[p[j]] for j in range(m)) for p in ps)
                    ck(m*k==len(words)*d)
                    recovery+=w*k/d; cyclic+=1
            ck(exact==m*recovery);tests+=1
        g=F(factorial(m),N**m)*(comb(N+m,m+1)-(comb(N,m+1) if m+1<=N else 0))
        ck(m*sum((F(1,N)**rank(p) for p in ps),F(0))==g);folded+=1

# Fractional smoothing identity for balanced occupancy vectors.
def occup(N,m):
    return [v for v in product(range(m+1),repeat=N) if sum(v)==m]
poisson=0
for N in (2,3):
    for m in range(1,5):
        S=occup(N,m)
        for v,w in product(S,repeat=2):
            h=sum(min(x,y) for x,y in zip(v,w))
            d=sum(abs(x-y) for x,y in zip(v,w))
            ck(d==2*(m-h))
            for r in (F(1,5),F(2,3),F(7,8)):
                ck(sum(comb(h,j)*r**(2*(m-j))*(1-r*r)**j for j in range(h+1))==r**d)
                poisson+=1
print(f"PASS {tests} exact weighted sector identities, {cyclic} rooted multiplicity checks, {folded} Gaussian formulas, {poisson} exact occupancy damping identities")

# Compare explicit rooted complex (here rational real) path pair sums with
# inclusion-exclusion of exact group-occupation Fourier projections.
from itertools import combinations
U=((F(1,3),F(-2,3),F(-2,3)),
   (F(-2,3),F(1,3),F(-2,3)),
   (F(-2,3),F(-2,3),F(1,3)))
systems=(((0,1),),((0,),(2,)),((0,2),),((1,),(2,)))
for m in range(1,6):
    words=[]
    for x in product(range(3),repeat=m):
        n=tuple(x.count(i) for i in range(3))
        keys=tuple(tuple(sum(n[j] for j in g) for g in sys) for sys in systems)
        a=prod(U[i][j] for i,j in zip(x,x[1:]+x[:1]))
        words.append((keys,a))
    direct=sum(a*b for k,a in words for l,b in words if any(x==y for x,y in zip(k,l)))
    alt=0
    for z in range(1,5):
        for take in combinations(range(4),z):
            h=defaultdict(F)
            for k,a in words:
                h[tuple(k[i] for i in take)]+=a
            t=sum(v*v for v in h.values())
            direct_inter=sum(a*b for k,a in words for l,b in words if all(k[i]==l[i] for i in take))
            ck(t==direct_inter)
            alt+=(-1)**(z+1)*t
    ck(direct==alt)
print("PASS 75 independent exact phase-mask intersections and 5 once-counted signed unions")

# Actual orthogonal counterexample to nonnegativity of a union.
A=((1618,-1900,-524),(1460,700,1970),(-1324,-1550,1532))
ck(all(sum(x*y for x,y in zip(A[i],A[j]))==2550**2*(i==j) for i,j in product(range(3),repeat=2)))
h=defaultdict(int)
for i,j in product(range(3),repeat=2):
    h[tuple((k==i)+(k==j) for k in range(3))]+=A[i][j]*A[j][i]
def sector(groups):
    sums=defaultdict(int)
    for count,val in h.items():
        key=tuple(sum(count[i] for i in g) for g in groups)
        sums[key]+=val
    return sum(x*x for x in sums.values())
x,y,z=sector(((0,),)),sector(((0,1),)),sector(((0,),(0,1)))
ck((x,y,z,x+y-z)==(34855596671056,33735681967056,82603201279056,-14011922640944))
print("PASS exact negative once-counted union for one real orthogonal 3x3 matrix")
