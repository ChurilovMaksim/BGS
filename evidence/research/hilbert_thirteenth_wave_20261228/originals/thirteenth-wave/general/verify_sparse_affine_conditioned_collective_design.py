"""Finite constituent checks: sparse affine loss, exact fibers, weighted code and signs."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as F
import random, math, cmath
import numpy as np

rng=np.random.default_rng(20261227);opcases=0;worst=0.
for N in (3,5,9):
    for _ in range(90):
        dim=8; labels=rng.integers(0,N,size=dim);D=np.diag(np.exp(2j*np.pi*labels/N))
        W=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))[0]
        cs=tuple(int(c) for c in rng.integers(0,N,size=3))
        eps=[float(rng.choice([0,1,.01,.3,.65])) for _ in range(3)]
        hard=np.eye(dim,dtype=complex);soft=hard.copy()
        for c,e in zip(cs,eps):
            P=np.diag(labels==c).astype(complex);nu=rng.random(N);nu/=nu.sum()
            C=sum(nu[m]*np.exp(-2j*np.pi*c*m/N)*np.linalg.matrix_power(D,m)for m in range(N))
            M=sum(((1-e)*nu[m]+e/N)*np.exp(-2j*np.pi*c*m/N)*np.linalg.matrix_power(D,m) for m in range(N))
            assert np.linalg.norm(M-(P+(1-e)*C@(np.eye(dim)-P)))<1e-10
            assert np.linalg.norm(C@P-P)<1e-10
            hard=P@W@hard;soft=M@W@soft
        hardgap=max(0.,1-np.linalg.norm(hard,2)**2);softloss=1-np.linalg.norm(soft,2)**2
        rhs=min(eps)*(2-min(eps))*hardgap/6
        worst=max(worst,rhs-softloss);assert softloss+1e-11>=rhs
        opcases+=1

# Exact rational sparse fibers over composite and prime moduli, and Fourier
# alias/normalization at arbitrary targets. Explicit deterministic-background
# lower bound even for nonsurjective maps.
rng=random.Random(20261227);fiber_cases=weight_cases=bg_cases=0;maxdef=0.
for N in (3,5,9):
    for _ in range(22):
        d=3;k=rng.randrange(1,3)
        Lam=[[rng.randrange(N)for j in range(d)] for i in range(k)]
        h=[rng.randrange(N)for j in range(d)];eps=[F(rng.randrange(0,6),5)for j in range(d)]
        def image(m):return tuple(sum(row[j]*m[j]for j in range(d))%N for row in Lam)
        def dual(xi):return tuple(sum(Lam[i][j]*xi[i]for i in range(k))%N for j in range(d))
        for background in (True,False):
            mus=[]
            for j,e in enumerate(eps):
                if background:nu=[F(m==h[j])for m in range(N)]
                else:
                    w=[rng.randrange(1,6)for m in range(N)];nu=[F(q,sum(w))for q in w]
                mus.append([(1-e)*nu[m]+e/N for m in range(N)])
            probs={t:F(0) for t in product(range(N),repeat=k)}
            for x in product(range(N),repeat=d):
                p=F(1)
                for j,m in enumerate(x):p*=mus[j][m]
                probs[image(x)]+=p
            hats=[[sum(float(mu[m])*cmath.exp(-2j*math.pi*c*m/N)for m in range(N))for c in range(N)]for mu in mus]
            chars=list(product(range(N),repeat=k))
            duals={xi:dual(xi)for xi in chars};surj=len(set(duals.values()))==N**k
            assert surj==(len({image(x)for x in product(range(N),repeat=d)})==N**k)
            if surj:
                hdist=min(sum(eps[j]for j,c in enumerate(dual(xi))if c)for xi in chars if any(xi))
            for t,p in probs.items():
                ff=0j
                for xi,cs in duals.items():
                    z=cmath.exp(2j*math.pi*sum(x*y for x,y in zip(xi,t))/N)
                    for j,c in enumerate(cs):z*=hats[j][c]
                    ff+=z
                ff/=N**k
                err=abs(ff-float(p));maxdef=max(maxdef,err);assert err<1e-10
                fiber_cases+=1
                if surj:
                    assert abs(float(N**k*p)-1)<=(N**k-1)*math.exp(-float(hdist))+1e-10
                    weight_cases+=1
            if background:
                assert probs[image(h)]>=F(1,N**k)
                # shifted Fourier products cancel phases termwise and are nonnegative
                t=image(h)
                for xi,cs in duals.items():
                    z=cmath.exp(2j*math.pi*sum(x*y for x,y in zip(xi,t))/N)
                    for j,c in enumerate(cs):z*=hats[j][c]
                    assert abs(z.imag)<1e-10 and z.real>=-1e-10
                bg_cases+=1

# Conditional mixed moment signs and probability normalization in explicit
# small complex native-style products, including nonuniform and nonsurj fibers.
rng=np.random.default_rng(20261227);moment_cases=0;maxmoment=0.
for N in (3,5):
    n=N;U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Z=np.diag(np.exp(2j*np.pi*np.arange(n)/N));d=3
    for _ in range(6):
        k=1;lam=tuple(int(c) for c in rng.integers(0,N,size=d));target=int(rng.integers(0,N))
        mus=[]
        for j in range(d):
            nu=rng.random(N);nu/=nu.sum();e=float(rng.choice([.1,.4,1.]));mus.append((1-e)*nu+e/N)
        direct={};event=0.
        for a,b in ((1,0),(1,1),(2,0),(2,1)):
            numer=0j;event=0.
            for marks in product(range(N),repeat=d):
                if sum(x*y for x,y in zip(lam,marks))%N!=target:continue
                q=math.prod(mus[j][m] for j,m in enumerate(marks));Y=np.eye(n,dtype=complex)
                for m in marks:Y=np.linalg.matrix_power(Z,m)@U@Y
                tr=np.trace(Y);numer+=q*tr**a*tr.conjugate()**b;event+=q
            if event<1e-12:continue
            def R(y):
                z=np.ones((1,1),complex)
                for _ in range(a):z=np.kron(z,y)
                for _ in range(b):z=np.kron(z,y.conj())
                return z
            W=R(U);D=R(Z);dim=n**(a+b);num=0j;pp=0j
            powers=[np.linalg.matrix_power(D,m)for m in range(N)]
            for xi in range(N):
                phase=cmath.exp(2j*math.pi*xi*target/N);Q=np.eye(dim,dtype=complex);s=phase
                for j,l in enumerate(lam):
                    c=xi*l%N
                    M=sum(mus[j][m]*cmath.exp(-2j*math.pi*c*m/N)*powers[m]for m in range(N))
                    Q=M@W@Q
                    s*=sum(mus[j][m]*cmath.exp(-2j*math.pi*c*m/N)for m in range(N))
                num+=phase*np.trace(Q);pp+=s
            num/=N;pp/=N
            err=abs(num/pp-numer/event);maxmoment=max(maxmoment,err)
            assert abs(pp-event)<1e-10 and err<1e-9
            moment_cases+=1
print('Sparse affine projective operator analogs:',opcases,'max inequality deficit:',worst)
print('Exact rational fibers:',fiber_cases,'weighted-distance controls:',weight_cases,'deterministic-background cases:',bg_cases,'Fourier defect:',maxdef)
print('Conditional mixed representation moments:',moment_cases,'max residual:',maxmoment)
print('PASS: finite constituents only; no native asymptotic or unmarked extrapolation.')
