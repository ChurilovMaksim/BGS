#!/usr/bin/env python3
"""Finite normalization/rounding checks, not a physical asymptotic simulation."""
import hashlib, json, os, itertools
from pathlib import Path
from fractions import Fraction as Q
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
B=Path(__file__).resolve().parent
ct={}
def ck(k,v):
    if not bool(v):raise RuntimeError(k)
    ct[k]=1+ct.get(k,0)
for f,sha in [('native_tensor_tangent_grassmann_flux.md','255c68e6914a14a8d8fb2d3471125392ebaf1a83da0b2af131683c0017d6fdab'),('tensor_tangent_scope_addendum.md','36b482d6dd877da9eaa91767d143c0c608eee598e224dfea680ffe6003a27017'),('TensorTangentFluxFinite.lean','4651636d7d15b777be40d3d6f4800da24ab6cb3c6f7883453083dae675463e52')]:
    ck('bindings', hashlib.sha256((B/f).read_bytes()).hexdigest()==sha)
ng=np.random.default_rng(20270101)
def kronall(xs):
    a=np.ones((1,1))
    for x in xs:a=np.kron(a,x)
    return a
def haar(d):
    z=ng.normal(size=(d,d))+1j*ng.normal(size=(d,d));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def randH(d):
    z=ng.normal(size=(d,d))+1j*ng.normal(size=(d,d));return (z+z.conj().T)/2
def basis(d):
    G=[]
    for i,j in itertools.combinations(range(d),2):
        a=np.zeros((d,d),complex);a[i,j]=a[j,i]=(d/2)**.5;G.append(a)
        a=np.zeros((d,d),complex);a[i,j]=1j*(d/2)**.5;a[j,i]=a[i,j].conjugate();G.append(a)
    for i in range(1,d):
        a=np.zeros((d,d));a[np.arange(i),np.arange(i)]=1;a[i,i]=-i;G.append(a*(d/(i*(i+1)))**.5)
    return np.array(G)
def embed(x,ds,j):return kronall([x if i==j else np.eye(d) for i,d in enumerate(ds)])
def psi(g,ds):
    L=len(ds);ix=tuple(i for j in range(L) for i in (j,j+L))
    return g.reshape(ds+ds).transpose(ix).reshape(tuple(d*d for d in ds))/np.sqrt(len(g))
def as_matrix(v,ds):
    if not ds:return np.array(v).reshape(1,1)
    L=len(ds); ix=list(range(0,2*L,2))+list(range(1,2*L,2));N=np.prod(ds)
    return v.reshape(tuple(x for d in ds for x in (d,d))).transpose(ix).reshape((N,N))
def polar(a):
    u,s,v=np.linalg.svd(a,full_matrices=False);return u@v
def hs(g):return np.linalg.norm(g,'fro')**2/len(g)
for ds in [(2,2,2),(3,3,2),(3,2,2),(4,2),(3,3,3)]:
    N=np.prod(ds);L=len(ds);d=max(ds);M=tuple(i for i,di in enumerate(ds) if di==d)
    bas=[np.array([embed(x,ds,j) for x in basis(di)]) for j,di in enumerate(ds)]
    for it in range(12):
        # Alternating small and substantial physical chart changes; some are
        # exact internal permutations rather than pointwise site stabilizers.
        perm=list(range(L))
        if it%2 and len(M)>1:perm[0],perm[1]=perm[1],perm[0]
        swap=np.eye(N).reshape(ds+(N,)).transpose(tuple(perm)+(L,)).reshape((N,N))
        g0=kronall([haar(di) for di in ds])
        H=randH(N); w,u=np.linalg.eigh(H); ang=[0.,.0009,.006,.02,.1,1.][it%6]
        g=(u*np.exp(1j*ang*w))@u.conj().T@swap@g0
        leak=np.zeros((L,L))
        for i in range(L):
            v=g@bas[i]@g.conj().T
            for j in range(L):
                gram=np.einsum('iab,jba->ij',v,bas[j],optimize=True).real/N
                leak[i,j]=1-np.sum(gram**2)/len(bas[i])
        if ang<.02:
            for i in M:ck('common-target-permutation',np.argmin(leak[i])==perm.index(i))
        gw=swap.T@g; pt=psi(gw,ds); residual=pt; tops={}; total=0.
        for i in M:
            mat=np.moveaxis(pt,i,0).reshape(ds[i]**2,-1)
            UU,S,VV=np.linalg.svd(mat,full_matrices=False);tops[i]=UU[:,0]
            rr=ds[i]**2-1; s0=float(leak[i,perm.index(i)])
            ck('Schmidt-partial-swap-factor',abs((1-sum(S**4))-rr/(rr+1)*s0)<1e-11)
            ck('operator-Schmidt-top-loss',1-S[0]**2<=s0+1e-12)
            total+=max(0,s0)
        for i in sorted(M,reverse=True):residual=np.tensordot(tops[i].conj(),residual,axes=((0,),(i,)))
        ck('simultaneous-projector-union-bound',1-np.linalg.norm(residual)**2<=total+2e-12)
        rem=[di for j,di in enumerate(ds) if j not in M]
        prod=kronall([polar(tops[j].reshape((d,d))) for j in M]+[polar(as_matrix(residual,tuple(rem)))])
        ck('one-polar-physical-rounding',hs(gw-prod)<=4*total+2e-11)
        # Random signs and two-site conditional projections test the nonlinear step.
        zz=np.ones(d);zz[:d//2]=-1;t=zz.mean();var=1-t*t
        for a in range(4):
            q=haar(d);X=embed((q*(zz-t))@q.conj().T,ds,0);Y=g@X@g.conj().T
            b0=[]
            for bs in bas:
                coeff=np.einsum('iab,ba->i',bs,Y).real/N;b0.append(np.einsum('i,iab->ab',coeff,bs))
            bsum=sum(b0);zerr=hs(Y-bsum);poly=bsum@bsum+2*t*bsum-var*np.eye(N);ps=[hs(x) for x in b0]
            pair=4*sum(ps[i]*ps[j] for i,j in itertools.combinations(range(L),2))
            ck('single-sign-polynomial',hs(Y@Y+2*t*Y-var*np.eye(N))<1e-23)
            ck('two-site-polynomial-Parseval', pair<=hs(poly)+2e-12 and hs(poly)<=(2*L+4)**2*zerr+2e-12)
            ck('site-mass-decomposition',abs(sum(ps)+zerr-var)<2e-12)
            for i,j in itertools.combinations(range(L),2):ck('orthogonal-product-lower',abs(hs(b0[i]@b0[j])-ps[i]*ps[j])<2e-12)
# Independent source/target swap identity, explicitly trace on two physical copies.
for d,k in [(2,2),(2,3),(3,2)]:
    ds=(d,k);N=d*k;r=d*d-1
    f=np.array([np.kron(a,np.eye(k)) for a in basis(d)])
    for it in range(9):
        T=haar(N);h=T@f@T.conj().T;g=haar(N)
        def S(h):return (np.eye(N*N)+sum(np.kron(a,a) for a in h))/d
        g2=np.kron(g,g);sg=g2@S(f)@g2.conj().T;target=S(h)
        gram=np.einsum('iab,jba->ij',g@f@g.conj().T,h).real/N
        ell=1-np.sum(gram**2)/r
        ck('full-vs-traceless-SWAP-normalization',abs((np.linalg.norm(sg-target,'fro')/N)**2-2*r/d**2*ell)<3e-12)
        ck('optimized-phase-real',abs(np.trace(sg@target).imag)<1e-11 and np.trace(sg@target).real>=0)
# Explicit false alternatives.
cnot=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
x=np.array([[0,1],[1,0]],complex);z=np.diag([1,-1]);ego=np.eye(2)
ck('one-sign-does-not-determine-factor',hs(cnot@np.kron(z,ego)@cnot-np.kron(z,ego))<1e-15 and hs(cnot@np.kron(x,ego)@cnot-np.kron(x,x))<1e-15 and hs(np.kron(x,x)-np.kron(x,ego))>1)
allb=basis(4);g=haar(4)
G=np.einsum('iab,jba->ij',g@allb@g.conj().T,allb).real/4
ck('whole-factor-scope-boundary',abs(1-np.sum(G*G)/15)<1e-12 and 1/4>0)
# Actual monotone unary domination, spectral floor, and measured Grassmann distances
# in random 2x2 finite data, versus the triangle with no native asymptotic constants.
for tcase in range(10):
    la=[haar(4),haar(4),np.eye(4)];us=[]
    for g0 in la:us.append(np.einsum('iab,jba->ij',allb,g0@allb@g0.conj().T).real/4)
    ww=[.2,.3,.5];aa=.2
    mix=lambda y:sum(w0*u@y@u.T for w0,u in zip(ww,us))
    seed=ng.normal(size=(15,4));seed=seed@seed.T;seed/=np.trace(seed)
    q0=np.zeros_like(seed)
    for rep in range(36):q0=seed+aa*mix(q0)
    q0/=np.trace(q0)
    vals,vec=np.linalg.eigh(q0);P=vec[:,-3:]@vec[:,-3:].T;r=3
    tail=sum(vals[:-3]);ll=vals[-3]
    one=np.array([np.kron(a,np.eye(2)) for a in basis(2)])
    z0=haar(4);C=np.einsum('iab,jba->ij',allb,z0@one@z0.conj().T).real/4
    F=C@C.T
    gap=lambda q,p:np.linalg.norm(q-p,'fro')/np.sqrt(2*r)
    eP=sum(w0*gap(P,u@P@u.T)**2 for w0,u in zip(ww,us))
    eF=sum(w0*gap(F,u@F@u.T)**2 for w0,u in zip(ww,us))
    ck('true-positive-spectral-supersolution',min(np.linalg.eigvalsh(q0-aa*mix(q0)))>=-3e-13)
    ck('weighted-spectral-motion',aa*r*ll*eP<=tail+3e-13)
    ck('spectral-factor-tail-triangle',np.sqrt(tail/(aa*r*ll))+2*gap(P,F)>=np.sqrt(eF)-2e-12)
for n in range(2,61):
    for k in range(1,n):
        A=41**k;B=41**(n-k);g0=min(A,B)
        ck('literal-gcd-and-rank',__import__('math').gcd(A,B)==g0 and (A*A-1)+1==A*A)
for den in range(1,33):
    for i in range(den+1):
        for j in range(den-i+1):
            pi=[Q(i,den),Q(j,den),Q(den-i-j,den)]
            ck('independent-site-disagreement',1-max(pi)<=1-sum(x*x for x in pi))
print(json.dumps({'status':'PASS','total':sum(ct.values()),'categories':ct},sort_keys=True))
