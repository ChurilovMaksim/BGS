import itertools as it
import json, math
from fractions import Fraction as F
import numpy as np

def require(c):
    if not c: raise RuntimeError('check failed')

# Exact scalar spectral inequalities using rational c,p,cos(theta).
checks=0
for p in (F(1,100),F(1,5),F(1,2)):
    for i in range(21):
        c=F(i,20)
        for j in range(-20,21):
            t=F(j,20); w2=1-2*c*t+c*c; loss=2*p*(1-c*t)-p*p*w2
            require(loss>=p*(1-c));require(p*p*w2<=p/(1-p)*loss);checks+=2
# Exact histogram Gram by explicit injection enumeration.
hchecks=0
for m in range(2,7):
    for h in it.product(range(m+1),repeat=3):
        if sum(h)!=m:continue
        labels=sum(([i]*h[i] for i in range(3)),[])
        for k in range(min(m,4)+1):
            counts={}
            for ls in it.permutations(range(m),k):
                w=tuple(labels[i] for i in ls);counts[w]=counts.get(w,0)+1
            for w in it.product(range(3),repeat=k):
                n=1
                for i in range(3):
                    for q in range(w.count(i)):n*=h[i]-q
                require(counts.get(w,0)==n);hchecks+=1
# Exact in finite numerical toy standard-basis tight frame: enumerate one-shore words.
maxerr=0.; nchecks=0
for seed in range(4):
    rng=np.random.default_rng(seed); N=3;m=4
    U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    W=rng.uniform(size=(N,4)); W=W/np.linalg.norm(W,axis=1)[:,None]; b=W@W.T
    C=np.diag(b.ravel()); Q=np.kron(U,U.conj())
    words=list(it.product(range(N),repeat=m))
    amps=np.array([np.prod([U[w[(t+1)%m],w[t]] for t in range(m)]) for w in words]);
    require(abs(sum(amps)-np.trace(np.linalg.matrix_power(U,m)))<1e-10)
    for k in range(m+1):
        vs=[]; direct=[]; op=[]
        for dates in it.combinations(range(m),k):
            V=[]
            for feat in it.product(range(4),repeat=k):
                V.append(sum(a*np.prod([W[w[t],f] for t,f in zip(dates,feat)]) for a,w in zip(amps,words)))
            vs.append(np.array(V));direct.append(float(np.vdot(V,V).real))
            P=np.eye(N*N,dtype=complex)
            for t in range(m):P=((C if t in dates else np.eye(N*N))@Q)@P
            op.append(np.trace(P));maxerr=max(maxerr,abs(op[-1]-direct[-1]));nchecks+=1
        require(np.max(np.abs(np.array(op)-direct))<1e-10)
    # check polynomial on complex radii with exact subset expansion
    for z in (0.2+0.7j,-0.5j,0.3):
        Fz=np.trace(np.linalg.matrix_power((np.eye(N*N)+z*C)@Q,m))
        F2=0j
        for k in range(m+1):
            for dates in it.combinations(range(m),k):
                P=np.eye(N*N,dtype=complex)
                for t in range(m):P=((C if t in dates else np.eye(N*N))@Q)@P
                F2+=z**k*np.trace(P)
        maxerr=max(maxerr,abs(Fz-F2));require(abs(Fz-F2)<1e-10);nchecks+=1
print(json.dumps({'scalar_exact_inequality_checks':checks,'hypergeometric_exact_checks':hchecks,'frame_toy_checks':nchecks,'frame_toy_max_error':maxerr,'scope':'finite scalar, histogram and exact-frame polynomial controls; no native spectral inference'},sort_keys=True))
