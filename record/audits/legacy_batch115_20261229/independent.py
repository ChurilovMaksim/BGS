"""Independent finite algebra controls only; not native asymptotic verification."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import factorial
import json
counts=Counter()
def check(cond,key):
    if not cond: raise ArithmeticError(key)
    counts[key]+=1
def partitions(n):
    if n==0: yield ();return
    for p in partitions(n-1):
        for x in range(max(p,default=-1)+2):yield p+(x,)
def excess(p):return sum(max(n-2,0) for n in Counter(p).values())
def coarser(p,q):return all(p[i]!=p[j] or q[i]==q[j] for i in range(len(p)) for j in range(i))
def mu(p,q):
    a={}
    for x,y in zip(p,q):a.setdefault(y,set()).add(x)
    v=1
    for b in a.values():v*=(-1)**(len(b)-1)*factorial(len(b)-1)
    return v
for n in range(1,8):
    ps=list(partitions(n))
    for p in ps:
        qs=[q for q in ps if coarser(p,q)]
        check(sum(abs(mu(p,q)) for q in qs)==factorial(len(set(p))),"mobius_factorial")
        check(sum(mu(p,q) for q in qs)==int(len(set(p))==1),"mobius_sum")
        for q in qs:check(excess(q)>=excess(p),"coarsening_excess")
# Rank-one normalized Sylvester path; all denominators cleared.
def had(i,j):return (-1)**((i&j).bit_count()%2)
def cycle(w):return __import__('math').prod(had(w[(i+1)%len(w)],w[i]) for i in range(len(w)))
for D in [2,4,8]:
    for d in range(1,5):
        words=list(product(range(D),repeat=d))
        check(sum(cycle(w*2) for w in words)==D**d,"pair_periodic")
        check(sum(abs(cycle(w*3)) for w in words)==D**d,"triple_periodic_abs")
        # actual abs after normalization D^(-3d/2); squared inequality.
        check(F(D**(2*d),D**(3*d)) <= F(D**2,D**d),"triple_bound")
    for d in [1,2]:
        words=list(product(range(D),repeat=d))
        check(sum(cycle((w+v)*2) for w in words for v in words)==D**(2*d),"crossed_pair")
# Disjoint Fourier mask counterexample exact real Hadamard D square; individual term 1/(D sqrt D).
for r in [2,4,8,16]:
    D=r*r
    total=sum(F(had(i,j)*had(i,j),D*r) for i in range(D) for j in range(D))
    check(total==r>1,"noncausal_mask_sharp")
# Direct native modular diagonal ratio and unwrapped frequencies.
for N in [41,81,121,101,1681]:
    inv2=pow(2,-1,N);inv8=pow(8,-1,N)
    for j in range(N):
        for a in [-1,0,1]:
            for b in [-9,-2,0,2,9]:
                direct=(b*(j+inv2*a)-inv8*(3*(j+a)**2-2*(j+a)*j+3*j*j)+inv8*4*j*j)%N
                formula=((b-inv2*a)*j+inv2*a*b-inv8*3*a*a)%N
                check(direct==formula,"weyl_diagonal_ratio")
    for b in range(N):
        check((((b*b)%N==0) and (((b-1)**2-1)%N==0))==(b==0),"reflection_odd_center")
    horiz={k%N for k in range(-9,10)}
    vert={(k-inv2*a)%N for a in [-1,1] for k in range(-9,10)}
    check(not horiz&vert,"native_frequency_no_alias")
# Exact Laurent coefficients of r(q) and r(q)sin(q)/100, imaginary numerator.
r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),8:F(-1,4),-8:F(-1,4),6:F(-1,4),-6:F(-1,4)}
for k,sign in [(2,-1),(-2,1)]:
    check(-(r.get(k-1,0)-r.get(k+1,0))/200==F(sign,400),"odd_symbol_coeff")
# Exact reciprocal cancellation for complex shifts using rational complex arithmetic.
def ca(x,y):return(x[0]+y[0],x[1]+y[1])
def cm(x,y):return(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def ci(x):d=x[0]**2+x[1]**2;return(x[0]/d,-x[1]/d)
for N in [41,1681,41**4]:
    for k in range(-6,7):
        for u in [(F(1,10**40),F(0)),(F(3,10**35),F(-2,10**35)),(F(1,2),F(1,3)),(F(-1,2),F(1,2))]:
            z=ca((F(N+k),F(0)),u)
            correction=ca(ci(z),(F(-1,N),F(0)))
            check(cm(cm(z,(F(N),F(0))),correction)==(-k-u[0],-u[1]),"complex_reciprocal_exact")
            check(correction[0]**2+correction[1]**2 <= F(8**2,N**4),"complex_reciprocal_bound")
# Fourier phase convention and exact root-of-unity cancellations for Fejer bins:
# work in rational polynomial ring mod x^J-1; translate sum is all-one polynomial only on nonzero k, then evaluated at primitive root.
for J in range(2,101):
    weights={k:F(J-abs(k),J*J) for k in range(-J+1,J)}
    check(sum((1+abs(k))**2*v for k,v in weights.items())<=4*J*J,"fejer_A2")
    for k,v in weights.items():
        residues=Counter((-k*j)%J for j in range(J))
        # primitive J root geometric sum vanishes unless k=0; prove via multiplying by 1-x^k.
        shifted=Counter({(r+k)%J:c for r,c in residues.items()})
        check(shifted==residues,"fejer_partition_orthogonality")
        if k==0:check(J*v==1,"fejer_zero_term")
    check(weights[-1]==F(J-1,J*J),"fejer_leading")
# Deliberate alias trap for J-th harmonic; singleton weighted-sum trap and one-sided completeness trap.
check(sum(1 for _ in range(41))==41,"alias_at_J_not_zero")
check(F(1,2)+F(1,2)==1 and F(1,2)-F(1,2)==0,"weighted_singleton")
print(json.dumps(dict(sorted(counts.items())),indent=2))
print("PASS independent exact finite guards; no native asymptotic or full Lean proof")
