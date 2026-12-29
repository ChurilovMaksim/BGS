"""Independent integer/rational checks, not a numerical proof of analytic asymptotics."""
from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter,deque,defaultdict
from math import gcd,comb
import json,sys
counts=Counter()
def ck(s,b):
    if not b: raise ArithmeticError(s)
    counts[s]+=1
def add(a,b,n):return tuple((x+y)%n for x,y in zip(a,b))
def neg(a,n):return tuple(-x%n for x in a)
def mul(a,b):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mv(A,v,n):return tuple(sum(x*y for x,y in zip(row,v))%n for row in A)
def symp(a,b):return a[0]*b[1]-a[1]*b[0]
C=((3,4),(2,3)); v0=(0,1)
# Discrete Heisenberg central extension; one-step cancellation using all possible phase labels.
for n in [3,5,9,15,21]:
    half=pow(2,-1,n)
    def heis(x,y):return ((x[0]+y[0]+half*symp(x[1],y[1]))%n,add(x[1],y[1],n))
    for a in product(range(n),repeat=2):
        ca=mv(C,a,n)
        for b in range(n):
            bv=(0,b); an=add(ca,bv,n)
            z,w=heis((0,neg(an,n)),(0,bv))
            ck('gauge_telescope',w==neg(ca,n) and z==(-half*symp(ca,bv))%n)
            ck('egorov_symplectic',symp(ca,mv(C,bv,n))%n==symp(a,bv)%n)
        reach=Counter(add(mv(C,add(ca,(0,b),n),n),(0,c),n) for b,c in product(range(n),repeat=2))
        ck('two_step_uniform',len(reach)==n*n and set(reach.values())=={1})
# Enumerate original independent mark path endpoints, verify conditioned interior independence.
for n,d in [(3,6),(5,5),(9,4)]:
    paths=defaultdict(Counter)
    for marks in product(range(n),repeat=d):
        aa=[(0,0)]
        for b in marks:aa.append(add(mv(C,aa[-1],n),(0,b),n))
        paths[aa[-1]][tuple(aa[t] for t in range(2,d-1,2))]+=1
    ck('anchor_uniform',len(paths)==n*n)
    k=len(range(2,d-1,2))
    for dst,hist in paths.items():
        ck('bridge_sample_uniform',len(hist)==n**(2*k) and set(hist.values())=={n**(d-2-2*k)})
# Two segments with arbitrary initial, middle and terminal endpoints.
n=3
for A in product(range(n),repeat=2):
    hist=Counter()
    for b in product(range(n),repeat=4):
        a=A; trace=[]
        for b0 in b:a=add(mv(C,a,n),(0,b0),n);trace.append(a)
        hist[trace[1],trace[3]]+=1
    ck('arbitrary_segments',len(hist)==n**4 and set(hist.values())=={1})
# Scalar removal identity over integer exponents (central weights).
for gamma,a,b in product(range(18),repeat=3):
    for p,q in product(range(5),repeat=2):
        if p==q:continue
        u=p-q
        ck('mixed_bare_phase_removal',((p-q)*(a+gamma)-u*(b+gamma)+u*b)%18==(u*a)%18)
# Pairwise-independent (not jointly independent) representatives on four GF(3) linear forms.
forms=[(1,0),(0,1),(1,1),(1,2)]
xs=[tuple((a*x+b*y)%3 for a,b in forms) for x,y in product(range(3),repeat=2)]
for Fv in [(0,1,2),(-2,1,8),(1,1,0)]:
    mu=F(sum(Fv),3); var=sum((F(x)-mu)**2 for x in Fv)/3
    for charges in product(range(-2,3),repeat=4):
        yy=[sum(c*Fv[x] for c,x in zip(charges,z)) for z in xs]; E=F(sum(yy),len(yy))
        variance=sum((F(y)-E)**2 for y in yy)/len(yy)
        ck('variance_pairwise_only',variance==var*sum(c*c for c in charges))
# Weight orbit count, check orbit cardinality without representation classifier.
from itertools import permutations
for n in range(2,7):
    for w in product(range(-1,2),repeat=n):
        if 0<abs(sum(w))<n:
            ck('central_weight_orbit',len(set(permutations(w)))>=n)
# Arithmetic fixed-root group via adjugate generators, actual exact matrices.
L=((3,-4),(-2,3)); I=((1,0),(0,1)); A=((3,-2),(-4,3))
def mp(A,m):
    z=I
    for _ in range(m):z=mul(z,A)
    return z
def sub(A,B):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def Q(z):return 2*z[0]**2-z[1]**2
for m in range(1,7):
    B=sub(mp(L,m),I);D=abs(det(B)); Ac=sub(mp(A,m),I)
    for u in product(range(-7,8),repeat=2):
        k=tuple(sum(x*y for x,y in zip(row,u)) for row in Ac)
        ck('quadratic_annihilator',Q(k)==-D*Q(u))
        if u!=(0,0):ck('shortest_frequency',abs(Q(k))>=D and 2*sum(x*x for x in k)>=D)
    if m>4:continue
    ad=((B[1][1],-B[0][1]),(-B[1][0],B[0][0]))
    gg=[(ad[0][j]%D,ad[1][j]%D) for j in range(2)]
    group={(0,0)};q=deque(group)
    while q:
        a=q.popleft()
        for g in gg:
            b=add(a,g,D)
            if b not in group:group.add(b);q.append(b)
    ck('periodic_group_cardinality',len(group)==D)
    for x in group:ck('periodic_group_member',mv(B,x,D)==(0,0))
    for lag in range(1,m):
        K=sub(mp(L,lag),I); hist=Counter(mv(K,x,D) for x in group)
        ck('constant_nonempty_fibers',set(hist.values())=={abs(det(sub(mp(L,gcd(lag,m)),I)))})
# Exact two-library weighted/counting Cauchy with rational floor, excess, threshold.
for W in product(range(1,5),repeat=4):
    for e in product(range(4),repeat=4):
        den=sum(w*w*x*x for w,x in zip(W,e));minW=min(W)
        ck('weighted_library_cauchy',sum(w*x for w,x in zip(W,e))**2<=4*den)
        ck('unweighted_library_cauchy',minW**2*sum(e)**2<=4*den)
        for t in range(1,4):ck('exception_count',sum(x>=t for x in e)*minW**2*t*t<=den)
# Strict numeric entropy threshold via rational log series and upper remainder.
x=F(1,5000); upper=x+x*x/(2*(1-x))
ck('threshold',4*upper<F(801,1000000) and 2*upper<F(401,1000000))
# Exact normalized diagonal mass and Fourier series with Walsh ±1 phases;
# orthogonal Hadamard basis gives a rational doubly stochastic p matrix.
for n in (2,4,8,16):
    for bits in range(1<<min(n,9)):
        p=[[F(1,n) for _ in range(n)] for i in range(n)]
        z=[(-1 if (bits>>(j%9))&1 else 1) for j in range(n)]
        Cg=[[sum(p[i][a]*p[i][b] for i in range(n)) for b in range(n)] for a in range(n)]
        mu=Counter()
        for a,b in product(range(n),repeat=2):mu[z[a]*z[b]]+=Cg[a][b]
        ck('adjoint_mass',sum(mu.values())==n)
        for d in range(3):
            T=sum(m*(s**d) for s,m in mu.items())
            diag=[sum(p[i][a]*z[a]**d for a in range(n)) for i in range(n)]
            ck('diagonal_positive_transform',T==sum(x*x for x in diag) and T>=0)
            ck('unweighted_pair_Cauchy',sum(z[a]**d for a in range(n))**2<=n*T)
        for M in (2,3,5,8):
            mass=sum(F(m,M)*sum(s**j for j in range(M))**2 for s,m in mu.items())
            for h in range(-4,5):
                val=sum(F(m,M)*sum(s**j for j in range(M))**2*(1 if h%2==0 else s) for s,m in mu.items())
                val=F(val) # h negative only ±1, exactly representable
                ck('translated_fejer_bound',0<=val<=mass)
# cluster counting lower bound for arbitrary stochastic permutation average, no Haar assumption.
for n in (3,4,5):
    ps=[[F(((i-j)%n in (0,1)),2) for j in range(n)] for i in range(n)]
    for d in range(1,n+1):
        for labels in product(range(d),repeat=n):
            nh=Counter(labels)
            lhs=sum(sum(sum(ps[i][j] for j in range(n) if labels[j]==h)**2 for i in range(n)) for h in nh)
            ck('weighted_cluster_floor',lhs>=F(sum(v*v for v in nh.values()),n)>=F(n,d))
print(json.dumps({'counts':dict(counts),'total':sum(counts.values())},sort_keys=True))
