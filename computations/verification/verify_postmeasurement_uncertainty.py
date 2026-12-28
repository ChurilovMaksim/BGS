"""Finite conditional postmeasurement-information checks. Input traces sum to physical dimension.
Separate exact scalar identities from floating quantum matrix and defect computations."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__: raise SystemExit('ERROR: optimization disables this verification')
from fractions import Fraction as F
import numpy as np, itertools as it, random, json, math
nr=np.random.default_rng(20261230); rr=random.Random(631); C={}
def add(k):C[k]=C.get(k,0)+1
# Exact scalar tableaux with equal row and column marginals built by cycles.
for n in range(2,8):
    for K in range(2,12):
        for trial in range(10):
            z=[[0]*K for i in range(K)]
            for rep in range(1+rr.randrange(10)):
                inds=rr.sample(range(K),rr.randrange(1,K+1));m=rr.randrange(1,10)
                for k,idx in enumerate(inds):z[idx][inds[(k+1)%len(inds)]]+=m
            S=sum(map(sum,z)); p=[[F(v,S) for v in row] for row in z];m=list(map(sum,p))
            c1=sum(v*v/m[i] for i,row in enumerate(p) for v in row if v)
            c2=sum(v*v/m[j] for row in p for j,v in enumerate(row) if v)
            eta=sum(max(F(0),v-F(1,n)) for v in m)
            kl=sum(v*max(F(0),1-n*v) for v in m)
            assert abs(c1-c2)<=kl+6*eta;add('exact_collision_direction_tables')
            if max(m)<=F(1,n):
                assert abs(c1-c2)<=1-sum(n*v*v for v in m);add('exact_subuniform')
# Exact top-eigenvalue discarded-mass arithmetic independent of spectra.
for den in (2,3,7,31):
    for _ in range(250):
        lambdas=[F(rr.randrange(den+1),den) for i in range(rr.randrange(1,21))]
        t=sum(lambdas);tau=t-max(lambdas);k=t-sum(v*v for v in lambdas)
        assert tau<=k+max(0,t-1);add('exact_spectral_tails')
def haar(n):
    v=nr.normal(size=(n,n))+1j*nr.normal(size=(n,n));q,r=np.linalg.qr(v);return q*np.exp(-1j*np.angle(np.diag(r)))
def frame(n,k):
    V=np.linalg.qr(nr.normal(size=(k,n))+1j*nr.normal(size=(k,n)))[0]
    return np.array([np.outer(z.conj(),z) for z in V])
def pov(n,m):
    V=np.linalg.qr(nr.normal(size=(m*n,n))+1j*nr.normal(size=(m*n,n)))[0]
    return np.array([v.conj().T@v for v in np.array_split(V,m)])
def arrJoint(A,F,W):
    return np.einsum('iab,jba->ij',W@A@W.conj().T,F).real/len(W)
def err(p):return 1-np.sum(p.max(axis=0))
def gini(p):
    def c(x):
        m=x.sum(axis=1);return np.sum(np.divide(x*x,m[:,None],out=np.zeros_like(x),where=m[:,None]>1e-14))
    return 1-(c(p)+c(p.T))/2
def sqrtpsd(A):
    v,E=np.linalg.eigh((A+A.conj().T)/2);return (E*np.sqrt(np.maximum(v,0)))@E.conj().T
def trial(A,F,Ws,isPure):
    n=len(Ws[0]);tol=2e-8
    es=np.array([err(arrJoint(A,F,W)) for W in Ws]);e=max(0,es.mean());l0=np.argmin(es);W0=Ws[l0]
    B=W0@A@W0.conj().T;r=np.trace(B,axis1=1,axis2=2).real/n;eta=np.maximum(r-1/n,0).sum()
    assert abs(r.sum()-1)<tol
    dec=np.argmax(arrJoint(A,F,W0),axis=0);kappa=max(0,1-sum(np.linalg.norm(b)**2 for b in B)/n);assert kappa<=2*e+tol
    vals=[];vec=[]
    for b in B:
        s,v=np.linalg.eigh(b);vals.append(max(0,s[-1]));vec.append(v[:,-1])
    top=np.array([np.outer(v,v.conj()) for v in vec]);H=np.array(vals)[:,None,None]*top
    tau=max(0,sum(np.trace(b-h).real for b,h in zip(B,H))/n);assert tau<=kappa+eta+tol
    a=np.einsum('iab,jba->ij',top,F).real;assert np.max(abs(a.sum(axis=1)-1))<tol
    FH=np.einsum('ij,iab->jab',a,B);Fm=np.einsum('ij,iab->jab',a,H);Bm=np.zeros_like(F)
    # Genuine Lüders differs from classical postprocessing in general mixed case.
    for i,b in enumerate(B):
        root=sqrtpsd(b);Bm+=root@F@root
    if isPure:assert np.max(abs(Bm-FH))<tol
    elif np.max(abs(Bm-FH))>1e-3:add('mixed_luders_not_postprocessing_negative')
    bE=0;g=0;em=0;her=0;deltaE=0;sm=0
    for W in Ws:
        p=arrJoint(A,F,W);q=arrJoint(A,B,W);qhat=arrJoint(A,FH,W);qm=arrJoint(A,Fm,W)
        d=np.argmax(p,axis=0);sel=np.ones(p.shape,bool);sel[d,np.arange(len(F))]=False
        # Coarse B's optimal decode must beat any following stochastic readout.
        assert err(q)<=err(qhat)+tol;assert qhat[sel].sum()<=qm[sel].sum()+tau+tol
        dH=np.linalg.norm(np.sqrt(np.maximum(p,0))-np.sqrt(np.maximum(arrJoint(A,Bm,W),0)))**2
        assert dH<=2*e+tol;bE+=err(q)/len(Ws);g+=gini(q)/len(Ws);em+=qm[sel].sum()/len(Ws)
        assert np.max(abs(q.sum(axis=0)-r))+np.max(abs(q.sum(axis=1)-r))<tol
    assert bE<=((1+math.sqrt(2))*math.sqrt(e)+math.sqrt(tau))**2+tau+tol
    assert g<=2*bE+kappa/2+3*eta+tol and g<=(4*(1+math.sqrt(2))**2+13)*e+9*eta+tol
    if isPure:
        assert g<=(2*(1+math.sqrt(2))**2+1)*e+tol;add('tight_pure_ensembles')
    else:add('mixed_ensembles')
    if e<1e-5:add('near_perfect_decoders')
    if len(F)>len(A):add('excess_detector_outputs')
    if eta>1e-4:add('large_prior_mixed')
for n in (2,3,5,8):
    I=np.eye(n);U=haar(n)
    for K in (n,2*n,3*n+1):
        for rep in range(3):
            A=frame(n,K);F=pov(n,2*K+1);Ws=[I,haar(n),haar(n)];trial(A,F,Ws,True)
            Q=pov(n,K-1);trial(Q,F,Ws,False)
        if K==n:
            A=np.array([np.outer(v,v.conj()) for v in U.T])
            F=np.array([x*c for x in A for c in [.1,.2,.3,.4]])
            Ws=[I,I,(I+1e-5*haar(n))];Ws[-1]=np.linalg.qr(Ws[-1])[0]
            # diagonal QR phases in standard basis needn't be small for complex.
            Ws=[I,I,I];trial(A,F,Ws,True)
            for lam in [1e-10,.0005,.11]:
                Q=(1-lam)*A+lam*pov(n,n);trial(Q,F,Ws,False)
assert C['near_perfect_decoders']>0 and C['excess_detector_outputs']>0
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite exact and floating checks of discrimination transfers, not the native inverse-polylog theorem'},sort_keys=True))
