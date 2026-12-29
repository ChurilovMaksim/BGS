#!/usr/bin/env python3
"""Independent rational controls for TRACE1865--1868 constituents, not native asymptotics."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product, permutations
from collections import Counter
from random import Random
import argparse, json, math
parser=argparse.ArgumentParser()
parser.add_argument('--wrong-center', action='store_true')
parser.add_argument('--wrong-variance', action='store_true')
parser.add_argument('--wrong-marker', action='store_true')
parser.add_argument('--wrong-mass', action='store_true')
parser.add_argument('--wrong-floor', action='store_true')
args=parser.parse_args()
checks=Counter()
def check(b,description):
    if not b:
        raise ArithmeticError(description)
    checks[description]+=1
def mod(x,n):return x%n
def bern(x):
    t=x%1
    return t*t-t+Q(1,6)
def intpow(a,b,k):
    return (b**(k+1)-a**(k+1))/(k+1)
def inttail(a,b,h):
    # direct integral of |u| on either outside tail
    x=max(a,h); y=min(b,-h)
    return (intpow(x,b,1) if x<b else Q(0))-(intpow(a,y,1) if a<y else Q(0))
def winding(xs):
    n=len(xs); xs=sorted(xs)
    mean=Q(n,2)-sum(xs)/n
    if args.wrong_center:mean+=Q(1,2)
    ds=[j+Q(1,2)-x-mean for j,x in enumerate(xs)]
    check(sum(ds)==0,'centered exact displacement')
    intervals=[(j-b-mean,j-a-mean) for j,(a,b) in enumerate(zip([Q(0)]+xs,xs+[Q(n)]))]
    bins=[(d-Q(1,2),d+Q(1,2)) for d in ds]
    for k in (0,1,2,3,4,5):
        check(sum(intpow(a,b,k) for a,b in intervals)==sum(intpow(a,b,k) for a,b in bins),'signed graph power law')
    for h in (Q(0), Q(1,4), Q(1,2),Q(1),Q(3,2),Q(3)):
        check(sum(inttail(a,b,h) for a,b in intervals)==sum(inttail(a,b,h) for a,b in bins),'graph absolute tail law')
    v=sum(d*d for d in ds)/n
    check(sum(intpow(a,b,2) for a,b in intervals)/n==v+Q(1,12),'uniform shift variance')
    check(sum(bern((x-y)/n) for x in xs for y in xs)==2*(v+Q(1,12)),'Bernoulli pair normalization')
    return v
rng=Random(18651868)
for n in range(2,8):
    for xs in combinations_with_replacement([Q(j*n,5) for j in range(5)],n):
        v=winding(xs)
        if len(set(xs))==1:check(v==Q(n*n-1,12),'full cluster variance')
        else: check(v>=0,'variance nonnegative')
for n in (5,9,17,41):
    for _ in range(30):
        xs=[Q(rng.randrange(12*n),12) for j in range(n)]
        v=winding(xs)
        check(v==winding([(x+Q(5,7))%n for x in xs]),'seam invariant exact variance')
# Positive density, exact transformed-coordinate graph.  Independently integrate on original t
# and in z coordinates with exact affine inverse; check bounded density recentering and all labels.
def F(t,w):
    n=len(w); k=t//n;t-=k*n;i=int(t)
    return k*n+sum(w[:i],Q(0))+w[i]*(t-i)
def inv(z,w):
    n=len(w); k=z//n;z-=k*n
    for j,c in enumerate(w):
        if z<c:return k*n+j+z/c
        z-=c
    raise ArithmeticError('outside inverse domain')
def variance(xs,w):
    cuts=sorted(set([Q(j) for j in range(len(w)+1)]+xs)); n=len(w)
    un=[Q(0)]*3; wt=[Q(0)]*3
    for a,b in zip(cuts,cuts[1:]):
        c=w[int(a)]; count=sum(x<=a for x in xs); v=count-F(a,w); u=v-c*(b-a)
        for k in range(3):
            z=intpow(u,v,k)
            un[k]+=z/c/n;wt[k]+=z/n
    return un,wt
for n in (5,8,13):
    for trial in range(110):
        w=[Q(rng.randrange(1,30),29) for _ in range(n)]
        w=[x*n/sum(w) for x in w]
        if args.wrong_mass:w[-1]+=Q(1,7)
        check(sum(w)==n,'positive density mass')
        xs=sorted(Q(rng.randrange(n*16),16) for _ in range(n)); zs=[F(x,w) for x in xs]
        un,wt=variance(xs,w)
        check(wt[0]==1 and un[0]==1,'weighted integration normalized')
        check(wt[2]-wt[1]**2<=max(w)*(un[2]-un[1]**2),'weighted centered variance cap')
        mean=Q(n,2)-sum(zs)/n
        check(wt[1]==mean,'density clock exact mean')
        d=[j+Q(1,2)-z-mean for j,z in enumerate(zs)]
        check(wt[2]-wt[1]**2==sum(t*t for t in d)/n+Q(1,12),'density transformed shift variance')
        for j,x in enumerate(xs):
            z0=j+Q(1,2)-mean;y=inv(z0,w)
            check(F(y,w)==z0,'periodic inverse exact')
            check(abs(x-y)*min(w)<=abs(d[j]),'inverse physical displacement')
# Bare hierarchy: direct exact integration over union of teeth, not covariance formula reused.
for n in (1,2,3):
    lengths=[1]+[5*41**j for j in range(n)]
    weights=[1]+[8]*n
    teeth=sorted(set(Q(j,l) for l in lengths for j in range(l))|{Q(1)})
    out=Q(0)
    for a,b in zip(teeth,teeth[1:]):
        f=lambda t: -sum(w*(t*l-int(a*l)-Q(1,2)) for l,w in zip(lengths,weights))
        u,v=f(a),f(b)
        out+=(b-a)*(u*u+u*v+v*v)/3
    expected=Q(1,12)+Q(16,60)*sum(Q(1,41**j) for j in range(n))+Q(64,12)*(n+2*sum(Q(n-d,41**d) for d in range(1,n)))
    check(out==expected,'direct bare staircase variance')
# Derive coefficient square sum using rational geometric tail; exact independent covariance in digit sum.
for n in range(1,65):
    c=[sum(Q(1,41**(j-s)) for s in range(min(n,j))) for j in range(1,n+1)]
    v=sum(v*v for v in c)+c[-1]**2/Q(41**2-1)
    check(v<=Q(n+1,1600),'digit Hoeffding coefficient cap')
    var=sum(Q((j-20)**2,41) for j in range(41))
    if args.wrong_variance:var+=1
    check(var==140,'digit variance exact')
    check(var*v==sum(Q(1,12*41**abs(i-j)) for i in range(n) for j in range(n)),'digit covariance equality')
    check(Q(64)*var/Q(40**2)==Q(28,5),'CLT variance scaling')
# Pointwise tail and excess bounds: strict boundary, nonmaximal path length.
for a,b,h in product((Q(j,3) for j in range(18)),(Q(j,4) for j in range(18)),(Q(j,3) for j in range(1,13))):
    for s in (a+b, abs(a-b), (a+b)/2):
        check((s if s>2*h else 0)<=2*(a if a>h else 0)+2*(b if b>h else 0),'two-edge tail composition')
        check((s if s>2*h else 0)<=2*max(Q(0),s-h),'tail from excess')
# Explicit common-seam finite prefix controls with integer isqrt outward rounding, independently.
def sqrt_bounds(x,den=10**14):
    z=math.isqrt((x.numerator*den*den)//x.denominator)
    return Q(z,den),Q(z+1,den)
barelo,barehi=Q('13.3389305'),Q('13.3389307')
for n,w,dl,du in [(30,'1.345e-9','13.057','13.624'),(31,'3.53e-7','9.075','18.421'),(32,'9.65e-5','0','207.112')]:
    N=41**n;J=0
    while (4<<J)<N:J+=1
    d=Q(41,5)*Q(w)*(558*J+198*(8*n+1))
    a,_=sqrt_bounds(barelo);_,b=sqrt_bounds(barehi);_,e=sqrt_bounds(d)
    check((b+e)**2<Q(du),'strict finite prefix upper')
    check(max(a-e,Q(0))**2>=Q(dl) if dl=='0' else (a-e)**2>Q(dl) and a>e,'finite prefix lower')
# Independent 4th matched marker count via ordered pair collision multiplicities; integer complex arithmetic.
for size in range(1,6):
    for weights in product(range(4),repeat=size):
        v=sum(weights); sq=sum(w*w for w in weights)
        pairs=Counter(tuple(sorted((i,j))) for i in range(size) for j in range(size))
        fourth=sum(count**2*weights[i]*weights[j] for (i,j),count in pairs.items())
        if args.wrong_marker:fourth+=sq+1
        check(fourth==2*v*v-sq,'ordered matched multiplicity fourth')
# Proper divisor sums bounded by a larger geometric series; no floating powers.
a=Q(83,200)
for m in range(1,221):
    divs=[d for d in range(1,m//2+1) if m%d==0]
    check(sum(a**(m-2*d) for d in divs)<=1/(1-a*a),'repeat amplitude geometric bound')
    check(sum(a**(2*(m-d)) for d in divs)<=a**m/(1-a*a),'imprimitive square geometric bound')
for k in range(2,221):
    check(sum(Q(1,j*(k-j)) for j in range(1,k))==2*sum(Q(1,j) for j in range(1,k))/k,'repeat convolution harmonic identity')
# Exact Re g>1/2 (rational unit circle and rational z), and Cauchy Gram identity
# Gaussian rational numbers represented as pairs, avoiding approximate complex arithmetic.
def C(a,b=0):return Q(a),Q(b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def con(a):return a[0],-a[1]
def div(a,b):
    d=b[0]**2+b[1]**2
    z=mul(a,con(b));return z[0]/d,z[1]/d
def csum(xs):
    z=C(0)
    for x in xs:z=add(z,x)
    return z
def unit(x): return (1-x*x)/(1+x*x),2*x/(1+x*x)
def solve(A,b):
    A=[r[:]+[v] for r,v in zip(A,b)];n=len(A)
    for j in range(n):
        k=next(k for k in range(j,n) if A[k][j]!=C(0));A[j],A[k]=A[k],A[j]
        t=A[j][j];A[j]=[div(v,t) for v in A[j]]
        for k in range(n):
            if k!=j:
                t=A[k][j];A[k]=[sub(v,mul(t,w)) for v,w in zip(A[k],A[j])]
    return [row[-1] for row in A]
units=[unit(Q(k,5)) for k in range(-4,5)]
for size in range(1,7):
    for trial in range(15):
        u=rng.sample(units,size);s=Q(rng.randrange(1,19),20)
        G=[[div(C(1),sub(C(1),mul(C(s),mul(x,con(y))))) for y in u] for x in u]
        v=solve(G,[C(1)]*size)
        target=C(1-s**size)
        if args.wrong_floor:target=C(1-s)
        check(csum(v)==target,'exact Cauchy Gram inverse clock floor identity')
        z=mul(C(s),units[trial%len(units)])
        raw=[rng.randrange(1,10) for _ in u];w=[Q(x,sum(raw)) for x in raw]
        g=csum(mul(C(t),div(C(1),sub(C(1),mul(z,x)))) for t,x in zip(w,u))
        check(g[0]>Q(1,2),'exact Clark positive-real')
print(json.dumps({'status':'pass','checks':dict(sorted(checks.items())),'total':sum(checks.values()),'scope':'finite rational constituents only; not native asymptotic, not Lean replay'},sort_keys=True))
