#!/usr/bin/env python3
"""Finite diagnostics: alternating Bell graph normalization/cancellation,
character multiplicity in small stable tensors, Laguerre polynomial and
finite positive-law small-ball checks. Not native spectral asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools, math
from fractions import Fraction as F
import numpy as np
from scipy.special import eval_laguerre, roots_laguerre
rng=np.random.default_rng(20261227)

def matchings(r,d):
    return [tuple(zip(L,R)) for L in itertools.combinations(range(r),r-d) for T in itertools.combinations(range(r),r-d) for R in itertools.permutations(T)]

def free(r,P):
    V={i for i,j in P}|{r+j for i,j in P}
    return [v for v in range(2*r) if v not in V]

def graph(r,P,Q):
    adj=[[] for _ in range(2*r)]
    for c,M in enumerate((P,Q)):
        for i,j in M:
            adj[i].append((r+j,c)); adj[r+j].append((i,c))
    seen=set();cycles=0;pairs=[];kill=False
    for v in range(2*r):
        if v in seen:continue
        todo=[v];seen.add(v);vs=[]
        while todo:
            a=todo.pop();vs.append(a)
            for b,c in adj[a]:
                if b not in seen:seen.add(b);todo.append(b)
        if len(vs)==1:
            pairs.append((v,v)); continue
        endpoints=[a for a in vs if len(adj[a])==1]
        if not endpoints:
            cycles+=1;continue
        assert len(endpoints)==2
        a,b=endpoints; missing_a=1-adj[a][0][1];missing_b=1-adj[b][0][1]
        if missing_a==missing_b:
            kill=True; assert (a<r)!=(b<r)
        else:
            if missing_a==1:a,b=b,a
            assert (a<r)==(b<r)
            pairs.append((a,b)) # P-free output, Q-free input
    d=r-len(P);e=r-len(Q)
    if d!=e: assert kill
    if kill:return None
    assert d==e and len(pairs)==2*d
    ell=r-d-cycles
    assert ell>=0
    assert (ell==0)==(P==Q)
    assert len(set(P)-set(Q))<=2*ell
    return ell,pairs

def insert(N,r,d,P):
    E=np.zeros((N**(2*r),N**(2*d)))
    f=free(r,P)
    for j,a in enumerate(itertools.product(range(N),repeat=2*d)):
        X=[None]*(2*r)
        for i,b in zip(f,a):X[i]=b
        for w in itertools.product(range(N),repeat=r-d):
            for (i,u),b in zip(P,w):X[i]=X[r+u]=b
            E[np.ravel_multi_index(tuple(X),(N,)*(2*r)),j]=N**(-(r-d)/2)
    return E

def hbasis(N,d):
    if d==0:return np.ones((1,1))
    R=np.column_stack([insert(N,d,d-1,P) for P in matchings(d,d-1)])
    u,s,_=np.linalg.svd(R,full_matrices=True)
    return u[:,np.count_nonzero(s>1e-10):]

def pred_perm(N,r,P,Q,info):
    d=r-len(P);ell,pairs=info
    fp=free(r,P);fq=free(r,Q);pmap=dict(pairs)
    U=np.zeros((N**(2*d),N**(2*d)))
    for i,a in enumerate(itertools.product(range(N),repeat=2*d)):
        b=tuple(a[fq.index(pmap[v])] for v in fp)
        row=0 if not b else np.ravel_multi_index(b,(N,)*(2*d))
        U[row,i]=N**(-ell)
    return U

# Exact diagram connectivity and crude multiplicity upper count.
gchecks=0
for r in range(1,5):
    allp=[P for d in range(r+1) for P in matchings(r,d)]
    for P in allp:
        counts={}
        for Q in allp:
            p=graph(r,P,Q);gchecks+=1
            if p is not None and p[0]>0: counts[p[0]]=counts.get(p[0],0)+1
        assert all(n<=(4*r**6)**ell for ell,n in counts.items())
print('exact diagram graph/counter checks',gchecks)

# Compare explicitly normalized matrix cross maps, including killing and
# cross-degree cases, at deliberately tiny possibly non-stable tensor sizes.
err=0.;kills=0;ok=0;cross=0
for N,r in [(2,3),(3,2)]:
    Bs=[hbasis(N,d) for d in range(r+1)]
    Ps=[P for d in range(r+1) for P in matchings(r,d)]
    PsD={P:r-len(P) for P in Ps}
    Es={P:insert(N,r,PsD[P],P)@Bs[PsD[P]] for P in Ps}
    for P in Ps:
        for Q in Ps:
            d,e=PsD[P],PsD[Q]; z=Es[P].conj().T@Es[Q]; info=graph(r,P,Q)
            if info is None:
                zz=np.zeros_like(z);kills+=1;cross+=d!=e
            else:
                zz=Bs[d].conj().T@pred_perm(N,r,P,Q,info)@Bs[d];ok+=1
            err=max(err,float(np.max(abs(z-zz),initial=0)))
assert err<2e-12
print(f'normalized matrix graph: nonkilling={ok}, killing={kills}, cross-degree={cross}, max error={err:.3g}')

# Exact stable character inversion with explicit full harmonic bases for
# small stable examples. Above proof gives the growing stable range.
def rho(U,d):
    X=np.ones((1,1),complex)
    for u in [U]*d+[U.conj()]*d:X=np.kron(X,u)
    return X
for N,r in [(2,1),(3,2),(4,2),(5,2)]:
    B=[hbasis(N,d) for d in range(r+1)]
    E=np.column_stack([insert(N,r,d,P)@B[d] for d in range(r+1) for P in matchings(r,d)])
    assert E.shape==(N**(2*r),N**(2*r)) and np.linalg.matrix_rank(E)==E.shape[0]
    for _ in range(3):
        z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,rr=np.linalg.qr(z)
        U=q*np.exp(-1j*np.angle(np.diag(rr)))
        Z=abs(np.trace(U))**2
        for d in range(r+1):
            character=np.trace(B[d].conj().T@rho(U,d)@B[d])
            assert abs(character/math.factorial(d)-(-1)**d*eval_laguerre(d,Z))<2e-11
    print(f'stable matrix characters N={N}, r={r}, row={E.shape}')

# Exact binomial inversion, triangular weights and norms.
checks=0
for k in range(1,121):
    A=[F(k+1-j,k+1) for j in range(k+1)]+[F(0)]
    S=sum(A); norm=sum(a*a for a in A)/S**2
    weighted=sum((j+1)*(A[j]-A[j+1])**2 for j in range(k+1))/S**2
    assert S==F(k+2,2)
    assert norm==F(2*(2*k+3),3*(k+1)*(k+2))
    assert F(1,k+1)<=norm<=F(4,3*(k+1))
    assert weighted==F(2,(k+1)*(k+2))
    for j in range(k+1):
        assert sum((-1)**(k-d)*math.comb(k,d)*math.comb(d,j) for d in range(j,k+1))==int(j==k)
        checks+=1
print('exact binomial inversion checks',checks,'triangular norm checks',120)

# Finite positive law with exact polynomial moments in exact arithmetic;
# verifies the numerical small-ball polynomial mechanism, not native data.
x,w=roots_laguerre(96)
for k in [4,12,24,40]:
    L=np.array([eval_laguerre(j,x) for j in range(k+1)])
    G=(L*w)@L.T;assert np.max(abs(G-np.eye(k+1)))<1e-10
    p=L.mean(axis=0);u=np.sum(((k+1-np.arange(k+1))/(k+1))[:,None]*L,axis=0)/((k+2)/2)
    assert abs(np.sum(w*p*p)-1/(k+1))<1e-10
    assert abs(np.sum(w*x*u*u)-2/((k+1)*(k+2)))<1e-9
    assert np.sum(w[x<=1/(4*k)])<=4.1/(k+1)
    assert np.sum(w[x<=12/(k+2)])>=.5*np.exp(-24)/(k+1)
    print(f'finite positive law k={k}: Gram residual={np.max(abs(G-np.eye(k+1))):.2g}, lower-window mass={np.sum(w[x<=12/(k+2)]):.6g}')
print('PASS: graph, stable character identities, Laguerre arithmetic, finite Gram/small-ball mechanism.')
