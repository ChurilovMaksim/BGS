"""Finite author checks, not a proof of the limiting native or comparison claims.
Exact integer/rational/cyclotomic-reduction controls + a separate floating cubature replay.
Usage: python verify_pressure_balanced_scar.py [--mutate {pair,alias,lock,repair,prefix}]
No optimization-dependent assert statements.
"""
from fractions import Fraction as F
import itertools, math, sys, json, argparse
import numpy as np
from collections import Counter
T=Counter()
parser=argparse.ArgumentParser()
parser.add_argument('--mutate',choices=('pair','alias','lock','repair','prefix'))
mut=parser.parse_args().mutate
def check(cond,label):
    if not cond:
        raise ValueError(f'FAILED: {label}')
    T[label]+=1

# Exact finite population squared-bias law by exhaustive subset enumeration on
# an integer complex fourth-root data set; repeated labels intentionally included.
seq=[(1,0),(0,1),(-1,0),(0,-1),(1,0),(-1,0),(0,1),(1,0),(-1,0),(0,-1)]
for n in range(3,len(seq)+1):
    for k in range(1,n):
        for j in (1,2,3):
            loc=[((int(round(complex(x,y).__pow__(j).real))),int(round(complex(x,y).__pow__(j).imag))) for x,y in seq[:n]]
            sx,sy=map(sum,zip(*loc))
            E=0
            for A in itertools.combinations(range(n),k):
                u=sum(loc[i][0] for i in A);v=sum(loc[i][1] for i in A)
                E+=(n*u-k*sx)**2+(n*v-k*sy)**2
            E=F(E, math.comb(n,k)*(n*k)**2)
            check(E==F(n-k,k*(n-1))*(1-F(sx*sx+sy*sy,n*n)),'exact donor variance')

# Exact modular specializations of circle-character identities: p-1=65520 is
# divisible by 2,3,4,5,7,9,13,16. Conjugation of each root is its inverse.
p=65521; gen=17
check(all(pow(gen,(p-1)//q,p)!=1 for q in (2,3,5,7,13)) and pow(gen,p-1,p)==1,'primitive coefficient-field root')
def root(n): return pow(gen,(p-1)//n,p)
def inv(x): return pow(int(x)%p,-1,p)
for H in (8,13):
    Hroot=root(H); Rroot=root(16)
    for D in (3,4,5,7,9):
        xi=root(D);row=[pow(xi,t,p) for t in range(D)]
        for L in (2,3):
            base=[pow(Rroot,j+1,p) for j in range(L)]
            one=[[[] for a in range(H)] for j in range(L)]
            for j in range(L):
                for a in range(H):
                    u=pow(Hroot,a,p)*base[j]%p
                    one[j][a]=[(v*u)%p for v in row]+[(v*(u if mut=='pair' else inv(u)))%p for v in row]
                    check(math.prod(one[j][a])%p==1,'rotated pair exact determinant')
                    for m in range(1,D):
                        check(sum(pow(z,m,p) for z in one[j][a])%p==0,'exact vanishing low moments')
            for m in range(1,53):
                # if 2m=0 mod H one must keep the second character. Intentionally
                # also test those alias rows rather than dropping the exceptional case.
                q1=(m%H==0);q2=((2*m)%H==0)
                spec=np.array([[sum(pow(z,m,p) for z in one[j][a])%p for a in range(H)] for j in range(L)],dtype=object)
                fixed=(103+29*m)%p;fixedbar=(778+41*m)%p
                vals_locked=[int(v)%p for v in spec.sum(axis=0)]
                vals_un=[sum(int(spec[j,a[j]]) for j in range(L))%p for a in itertools.product(range(H),repeat=L)]
                mean=lambda arr: sum(arr)*inv(len(arr))%p
                check(mean(vals_locked)==mean(vals_un),'identical high means plus background')
                diff=(mean([((fixed+v)*(fixedbar+v))%p for v in vals_locked])-mean([((fixed+v)*(fixedbar+v))%p for v in vals_un]))%p
                a=[pow(z,m,p) for z in base];c=[inv(z) for z in a]
                # Ordered off-diagonal terms: common rotation vs independent rotations.
                exact=D*D*sum((a[u]*c[v]+c[u]*a[v])*(1-q1)+(a[u]*a[v]+c[u]*c[v])*(q2-q1) for u in range(L) for v in range(L) if u!=v) if m%D==0 else 0
                if mut=='alias' and q1 and m%D==0: exact=2*D*D*(sum(a)*sum(c)-L)
                if mut=='lock' and m%D==0 and not q1: exact=0
                check(diff==exact%p,'full orientation covariance including alias and background')
                if not q2 and m%D==0:
                    check(diff==2*D*D*(sum(a)*sum(c)-L)%p,'nonaliased signed variance formula')
                    T['enumerated independent orientation tuples']+=len(vals_un)
# Exact convexity disk including first-sum saturation, all proper-repeat
# contributions before q frozen.  No assertion when those contributions move.
for I in itertools.product(range(-3,4),repeat=2):
    if sum(x*x for x in I)>9:continue
    for A in itertools.product(range(-3,4),repeat=2):
        if sum(x*x for x in A)>9:continue
        for s in (F(1,8),F(2,7),F(3,5),F(7,8)):
            targ=[(1-s)*(I[i]+A[i])-I[i] for i in (0,1)]
            check(sum(x*x for x in targ)<=9,'convex transition disk')
for q in range(8,50):
    for K in range(1,q+1):
        for d in range(q,q+K):
            check(all(j<q for j in range(1,d) if d%j==0),'transition proper divisors frozen')
# Rational sampled canonical mass on progression. Lipschitz BV Riemann bound
# over the complete bounded band with endpoints, stage m multiples of D only.
for N in (41,101,1681,3001,68921):
    for D in (3,5,7,9,17,31):
        a,b=((5*N+3)//4),(7*N//4)
        num=sum(16*(N-2*abs(2*m-3*N))**2 for m in range((a+D-1)//D*D,b+1,D))
        val=F(D*num,N**3)
        check(abs(val-F(8,3))<=F(32*D,N),'exact weighted clock progression')
# Genuine nonlinear quantile / exact-Fourier slope / determinant correction.
# Binary64 tolerances intentionally stated; exact solvability is analytic.
for Q,h,k in ((4,421,2101),(6,1709,7001),(8,2707,9001)):
    j=np.arange(1,Q);L=9;D=Q;B=2*L*D;M=k-B-h
    moments=np.array([(0.053+0.041j)*np.exp(0.61j*i)/(i+1)**1.26 for i in range(Q-1)])
    weights=k*moments/M
    l=np.arange(M)
    # One interior node per quantile bin, varying fraction inside the bin.
    frac=.5+.24*np.sin(2*np.pi*l/M)+.12*np.cos(4*np.pi*l/M)
    t=2*np.pi*(l+frac)/M
    y=t.copy()
    for _ in range(8):
        ey=np.exp(-1j*np.outer(y,j))
        err=y+2*np.real((ey-1)@(weights/(-1j*j)))-t
        y-=err/(1+2*np.real(ey@weights))
    c=(k*moments-np.exp(1j*np.outer(j,y)).sum(axis=1))/(1j*j)
    check(float(np.max(abs(c)))<2*np.pi and float(np.max(abs(c)))>0.005,'nontrivial quantile error below separately bounded variation')
    x=2*np.pi*np.arange(h)/h
    b0=-1.52
    def shift(b):return (b0+2*np.real(np.exp(-1j*np.outer(x,j))@b))/h
    Ej=np.exp(1j*np.outer(j,x)); b=c.copy()
    for _ in range(14):
        dl=shift(b);v=1j*np.outer(j,dl)
        R=np.sum(Ej*(np.expm1(v)-v),axis=1)/(1j*j)
        b=c if mut=='repair' else c-R
    dl=shift(b);yf=x+dl
    full=np.exp(1j*np.outer(j,y)).sum(axis=1)+np.exp(1j*np.outer(j,yf)).sum(axis=1)
    target=k*moments
    if mut=='prefix':target=target+1
    check(float(np.max(abs(full-target)))<1.e-8,'floating repaired full low prefix')
    check(abs(dl.sum()-b0)<3.e-12,'floating exact determinant angular sum')
    check(np.min(np.diff(np.r_[yf,yf[0]+2*np.pi]))>np.pi/h,'floating corrected strict separation')
# Test donor-independent Fejer inequality on signed Fourier F rather than on
# a fake raw absolute sum. Dirichlet window is deliberately not substituted.
for n in (17,23,41):
    pts=2*np.pi*np.arange(n)/n
    for q in (3,5,7,9):
        r=np.arange(1-q,q);f=(1-abs(r)/q)
        E=np.exp(1j*np.outer(np.arange(n),pts))
        for seed in range(24):
            wt=np.array([1+((i*i+seed*i+3*seed)%13) for i in range(n)],dtype=float);wt/=wt.sum()
            a=np.abs(E@wt)**2
            peak=f@a[r%n]
            for b in range(n):
                check(f@a[(r+b)%n]<=peak+1.e-12,'floating Fejer block positive dominance')
print(json.dumps(dict(sorted(T.items())),sort_keys=True));print('PASS: bounded exact and floating checks only; W6, analytic existence, and asymptotics not formalized.')
