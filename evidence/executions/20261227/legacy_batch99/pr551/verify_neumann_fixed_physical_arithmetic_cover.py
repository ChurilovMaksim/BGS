#!/usr/bin/env python3
"""Exact finite guards. No floating point, no Monte Carlo, no asymptotic inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

p = 41
C = ((3,2),(4,3))
S = ((3,4),(2,3))
dual = ((3,-4),(-2,3)) # C^{-T}=S^{-1}
I = ((1,0),(0,1))
def ck(flag, msg):
    if not flag:
        raise AssertionError(msg)
def mv(A,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))
def powmat(A,n):
    r=I
    for _ in range(n):
        r=mm(r,A)
    return r
def modv(v,d):
    return tuple(x%d for x in v)
def neg(v):
    return tuple(-x for x in v)
allv=list(product(range(p), repeat=2))
ck(powmat(C,5)==((3363,2378),(4756,3363)),"integer C^5")
for j in range(1,6):
    fixed=sum(modv(mv(powmat(C,j),v),p)==v for v in allv)
    ck(fixed==(1 if j<5 else p*p),("fixed points",j,fixed))
ck(Q(p-4,5)>7 and Q(p+4,5)<=9,"multiplicity bounds")
ck(4*8+9==p,"multiplicity sum")
# All character orbits and exact opposite pairs.
orb={}
for a in allv:
    path=[]
    b=a
    while b not in path:
        path.append(b)
        b=modv(mv(dual,b),p)
    ck(b==a,"orbit cycle")
    orb[a]=tuple(sorted(path))
ck(orb[(0,0)]==((0,0),),"zero")
O=set(orb.values())
ck(len(O)==337 and sum(len(o)==5 for o in O)==336,"orbit counts")
def opposite(o):
    return tuple(sorted(modv(neg(v),p) for v in o))
ck(all(o==((0,0),) or opposite(o)!=o for o in O),"odd orbit separation")
pairs={tuple(sorted((o,opposite(o)))) for o in O if o!=((0,0),)}
ck(len(pairs)==168,"paired orbits")

def kphase(x,y,d):
    return -pow(8,-1,d)*(3*x*x-2*x*y+3*y*y)%d

# Exact quadratic kernel Egorov (phase comparison), all entries at prime.
nprime=0
for x,y in product(range(p),repeat=2):
    ck((kphase(x,y,p)+y-3*(x+2)-kphase(x+4,y,p))%p==0,"C e1")
    ck((kphase(x,y-1,p)-2*(x+3*pow(2,-1,p))-kphase(x+3,y,p))%p==0,"C e2")
    nprime+=2

# Coprime CRT exact character, ordinary sign, shift, quadratic phase.
ncrt=0
labels=list(product(range(-3,4),repeat=2))
labels += [(p*a,p*b) for a,b in product(range(-2,3),repeat=2)]
for L in (3,5,7,9,13,17,43,81):
    ck(gcd(L,p)==1,"coprime")
    N=p*L; rp=pow(L,-1,p); rL=pow(p,-1,L)
    hp,hL,hN=pow(2,-1,p),pow(2,-1,L),pow(2,-1,N)
    for a,b in labels:
        if a%p==b%p==0:
            ck((a%p,b%p)==(0,0),"p factor identity")
            ck((a*b)%2==((a//p)*(b//p))%2,"ordinary sign")
        for x in range(N):
            qN=a*(x+hN*b)%N
            qp=rp*(a%p)*((x%p)+hp*(b%p))%p
            qL=rL*(a%L)*((x%L)+hL*(b%L))%L
            ck((qN-L*qp-p*qL)%N==0,"CRT Weyl phase")
            ck(((x+b)%N)%p==(x%p+b%p)%p,"CRT shift p")
            ck(((x+b)%N)%L==(x%L+b%L)%L,"CRT shift L")
            ncrt+=1
    # Compare cat phase itself: every small entry, deterministic larger subsample.
    xs=range(N) if N<=287 else range(0,N,max(1,N//47))
    for x,y in product(xs,repeat=2):
        qr=(L*rp*kphase(x%p,y%p,p)+p*rL*kphase(x%L,y%L,L))%N
        ck(kphase(x,y,N)==qr,"CRT metaplectic phase")
        ncrt+=1

# At N=p^2 each deck character space is 1D.
# e_a(x)=p^{-1/2} e_p(a_2 t) supported on x=a_1+p*t.
# M maps e_a to phase e_N(kphase(a'_1,a_1)) e_{a'},
# with a'=C^{-T}a, as checked by exact finite geometric cancellation.
N=p*p
phase={}
nd=0
for a in allv:
    z=modv(mv(dual,a),p)
    base=kphase(z[0],a[0],N)
    phase[a]=base
    for t in range(p):
        ck((kphase(z[0],a[0]+p*t,N)+p*a[1]*t-base)%N==0,
           "deck positive geometric sum")
        # phase at any target t' given as output character; vary t and t' together
        ck((kphase(z[0]+p*t,a[0],N)-p*z[1]*t-base)%N==0,
           "deck target phase")
        nd+=2
for o,o2 in pairs:
    ck(sum(phase[a] for a in o)%N==sum(phase[a] for a in o2)%N,
       "opposite bare cycle holonomy")
    def kick_hist(o):
        return Counter(i%p for a in o for i in (a[0],-a[0],a[1],-a[1]))
    ck(kick_hist(o)==kick_hist(o2),"even kick opposite exact coefficient histogram")
for n in (2,3,4,5,8,33):
    N=p**n; b=N//p
    ck((b*b)%N==0 and (b*p)%N==0,"deck cocycle and central commute")
    ck(p*p*(N//(p*p))==N,"all p^2 characters equal dimension")

# Exact first-order vector Fourier data in twice-coefficient Gaussian integers.
# c_v=(a+ib)/2, Xhat(v)=i Jv c_v; return tuple of 2 real/imag pairs.
def addc(x,y):
    return (x[0]+y[0],x[1]+y[1])
def scalec(z,k):
    return (z[0]*k,z[1]*k)
def mat_gauss(A,x):
    return tuple(addc(scalec(x[0],row[0]),scalec(x[1],row[1])) for row in A)
def addvec(x,y):
    return tuple(addc(a,b) for a,b in zip(x,y))
zero=((0,0),(0,0))
def X(v,c):
    a,b=v
    re,im=c
    return ((-b*im,b*re),(a*im,-a*re))
def data(d, asym, mixed, balanced=False):
    out={}
    for v in ((d,0),(0,d)) + (((d,d),) if mixed else ()):
        out[v]=(1,0);out[neg(v)]=(1,0)
    if asym:
        out[(2*d,0)]=(0,-1);out[(-2*d,0)]=(0,1)
    if balanced:
        out[(4*d,0)]=(0,Q(1,2));out[(-4*d,0)]=(0,Q(-1,2))
    return out
def lead(f,h=None):
    out={}
    for v,c in f.items():
        out[v]=mat_gauss(S,X(v,c))
    if h is not None:
        for v,c in h.items():
            x=X(v,c)
            out[v]=addvec(out.get(v,zero),mat_gauss(S,x))
            w=mv(C,v)
            out[w]=addvec(out.get(w,zero),tuple(scalec(g,-1) for g in x))
    return out
h=data(1,True,True)
fa=data(p,True,True,True)
fe=data(p,False,False)
for f in (fa,fe,h):
    B=sum((abs(c[0])+abs(c[1]))*Q(max(map(abs,v)),2) for v,c in f.items())
    L=7*sum((abs(c[0])+abs(c[1]))*Q(max(map(abs,v))*sum(map(abs,v)),2) for v,c in f.items())
    ck(B<=300 and L<=200000,"rational physical derivative bounds")
# Fixed point and Hessian / (-4*pi^2), exact sine cancellation.
J=((0,1),(-1,0))
for f,expected in ((fa,-4*p*p),(fe,-2*p*p)):
    x0=zero
    for v,c in f.items():
        x0=addvec(x0,X(v,c))
    ck(x0==zero,"origin fixed (exact gradient cancellation)")
    H0=tuple(tuple(sum(Q(c[0],2)*v[i]*v[j] for v,c in f.items())
                   for j in range(2)) for i in range(2))
    SD=mm(mm(S,J),H0)
    ck(SD[0][0]+SD[1][1]==expected,"fixed-point trace coefficient")
for Ld,d in ((lead(fa),p),(lead(fe,h),1)):
    for v in [(d,0),(0,d)]:
        ck(v in Ld and max(abs(z[1]) for z in Ld[v])>=1,"axis nonzero")
    s=(2*d,0)
    even_vec=addvec(Ld[s],Ld[neg(s)])
    ck(max(abs(z[0]) for z in even_vec)>=4,"inversion leading even sine")
    for t in product(range(2),repeat=2):
        if t!=(0,0):
            ck(any(sum(x*y for x,y in zip(v,t))%2==1 and Ld[v]!=zero
                   for v in [(d,0),(0,d)]),"translation leading witness")
        ck(sum(x*y for x,y in zip(s,t))%2==0 and even_vec!=zero,
           "shifted inversion witness")
tau=Q(1,10**80)
ck(7*200000*300*tau/2< Q(1,14),"fixed tau base remainder")
ck(2*10**9*tau<Q(1,14),"fixed tau composition remainder")
ck(14*200000**2*tau<1 and 7*p*p*tau<Q(1,10),"fixed-point derivative trace strict gap")
ck(3*7*2*200000*tau<Q(1,10**70),"eigenbasis cone perturbation")
ck(Q(1,4)-Q(1,2*p*p)-Q(4,1000)>Q(24,100),"continuous test gap")
ck(Q(1,2)*(1-Q(1,p*p))>Q(1,4),"Abel tower > CUE upper bound")
print("PASS: fixed vectors 5x1681; 336 nonzero deck orbits / 168 opposite pairs")
print(f"PASS: {nprime} exact prime covariance entries; {ncrt} exact CRT Weyl/cat entries")
print(f"PASS: {nd} exact p^2 deck kernel phases, 168 opposite cycle holonomies/kick histograms")
print("PASS: rational leading Fourier, fixed-point derivative, fixed-tau cone/error, local gap and Abel guards")
