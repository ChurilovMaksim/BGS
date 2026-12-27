"""Finite constituent checks of sparse exact phase minorization and mixed moments."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import random, math
import numpy as np


def mul(A,x): return [sum((a*b for a,b in zip(row,x)),F(0)) for row in A]
def dot(x): return sum((a*a for a in x),F(0))

# Exact rational hard/soft losses on a 2-dimensional rotation with arbitrary
# varying minorization and signed contractive background in the complementary line.
rng=random.Random(20261227);rational_cases=0
for _ in range(1200):
    n=rng.randrange(1,10);m=rng.randrange(1,10);u=F(n*n-m*m,n*n+m*m);v=F(2*n*m,n*n+m*m)
    W=[[u,-v],[v,u]]
    k=rng.randrange(1,10);l=rng.randrange(1,10);x=[F(k*k-l*l,k*k+l*l),F(2*k*l,k*k+l*l)]
    assert dot(x)==1
    eps=[F(rng.randrange(0,21),20) for j in range(3)]
    nus=[F(rng.randrange(-10,11),10) for j in range(3)]
    z=x[:];y=x[:];ds=[];es=[];sloss=F(0);hloss=F(0)
    for e,c in zip(eps,nus):
        wz=mul(W,z);wy=mul(W,y);d=abs(wz[1]);h=abs(wy[1]);ds.append(d);es.append(h)
        zz=[wz[0],(1-e)*c*wz[1]];yy=[wy[0],F(0)]
        assert dot(z)-dot(zz)>=e*(2-e)*d*d
        assert dot(y)-dot(yy)==h*h
        assert dot([a-b for a,b in zip(zz,yy)])<=sum(ds,F(0))**2
        assert h<=sum(ds,F(0))
        sloss+=dot(z)-dot(zz);hloss+=dot(y)-dot(yy);z=zz;y=yy
    assert sloss==1-dot(z) and hloss==1-dot(y)
    assert hloss<=6*sum((d*d for d in ds),F(0))
    # exact hard A^2 squared gap on P; |u|^4 is its squared norm
    gap=1-u**4
    assert hloss>=gap
    assert sloss>=min(eps)*gap/6
    rational_cases+=1

# Random rectangular hard monitor native-style finite analogs:
# check actual operator gap under arbitrary phase-law contractions and
# heterogeneous eps, including 0,1 and very small values.
rng=np.random.default_rng(20261227);opcases=0;worst=0.
for dim in range(2,13):
    for _ in range(20):
        rank=int(rng.integers(1,max(2,dim//2+1)));P=np.diag([1]*rank+[0]*(dim-rank));Q=np.eye(dim)-P
        W=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))[0]
        hard=P@W; hnorm=np.linalg.norm(hard@hard@hard,2); gap=max(0.,1-hnorm**2)
        eps=[float(rng.choice([0,1,1e-5,.01,.3,.7])) for _ in range(3)]
        Fprod=np.eye(dim,dtype=complex)
        for e in eps:
            # a valid commuting contraction C averaging arbitrary complementary phase shifts
            vv=rng.uniform(-1,1,size=dim-rank)+1j*rng.uniform(-1,1,size=dim-rank)
            vv/=np.maximum(1,np.abs(vv));C=np.diag(np.r_[np.ones(rank),vv])
            M=P+(1-e)*C@Q
            Fprod=M@W@Fprod
        actual=1-np.linalg.norm(Fprod,2)**2
        rhs=min(eps)*gap/6
        worst=max(worst,rhs-actual)
        assert actual+1e-12>=rhs
        opcases+=1

# Exact chronological representation averaging checked against explicit
# mixed trace moments at small complex unitary dimensions.
moment_cases=0;maxdef=0.
for n in (2,3):
    rng=np.random.default_rng(20261227+n)
    U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n));d=4
    eps=[F(1,5),F(0),F(3,4),F(1)]
    mus=[]
    for t,e in enumerate(eps):
        w=[F((t+i+1),sum(t+j+1 for j in range(n))) for i in range(n)]
        mus.append([(1-e)*wi+e/n for wi in w])
    def rep(Y,a,b):
        R=np.ones((1,1),complex)
        for _ in range(a):R=np.kron(R,Y)
        for _ in range(b):R=np.kron(R,Y.conj())
        return R
    for a,b in ((1,0),(0,1),(1,1),(2,0),(2,1),(1,2),(2,2)):
        dim=n**(a+b);W=rep(U,a,b);Dm=rep(Z,a,b);P=sum(np.linalg.matrix_power(Dm,m) for m in range(n))/n
        avg=np.eye(dim,dtype=complex)
        for t in range(d):
            M=sum(float(mus[t][m])*np.linalg.matrix_power(Dm,m) for m in range(n))
            avg=M@W@avg
        direct=0j
        for marks in product(range(n),repeat=d):
            Y=np.eye(n,dtype=complex);prob=F(1)
            for t,m in enumerate(marks):Y=np.linalg.matrix_power(Z,m)@U@Y;prob*=mus[t][m]
            z=np.trace(Y);direct+=float(prob)*z**a*z.conjugate()**b
        err=abs(np.trace(avg)-direct);maxdef=max(maxdef,err);assert err<1e-10
        assert np.linalg.matrix_rank(P,tol=1e-8)==n**(a+b-1)
        moment_cases+=1

# Exact Poisson-binomial budget law (finite distinction between conditioned
# distribution and independent law), plus numerical exponential Markov upper bound.
count_cases=0
rng=random.Random(20261227)
for _ in range(200):
    d=rng.randrange(2,25);es=[F(rng.randrange(0,11),10) for _ in range(d)];mu=sum(es,F(0));law=[F(1)]
    for e in es:
        z=[F(0)]*(len(law)+1)
        for j,w in enumerate(law):z[j]+=(1-e)*w;z[j+1]+=e*w
        law=z
    assert sum(law)==1 and sum(j*w for j,w in enumerate(law))==mu
    K=math.ceil(3*mu);tail=sum(law[K+1:],F(0))
    assert float(tail)<=math.exp(-(4-math.e)*float(mu))+1e-12
    if tail<1:
        cond=[w/(1-tail) if j<=K else F(0) for j,w in enumerate(law)]
        assert sum(cond)==1 and sum(abs(x-y) for x,y in zip(cond,law))==2*tail
    count_cases+=1
print('Exact rational hard/soft loss triples:',rational_cases,'op-norm analogs:',opcases,'max inequality deficit:',worst)
print('Explicit mixed trace averaging cases:',moment_cases,'max trace residual:',maxdef)
print('Exact varying Bernoulli budget/count laws:',count_cases)
print('PASS: finite constituents only; no native asymptotic or unmarked extrapolation.')
