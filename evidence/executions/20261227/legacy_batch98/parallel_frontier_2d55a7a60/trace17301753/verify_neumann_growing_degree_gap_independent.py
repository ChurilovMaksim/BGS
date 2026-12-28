"""Exact or numerical finite growing-degree Haar and genus controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools
import numpy as np

def kron_all(fs):
    a=np.ones((1,1),complex)
    for f in fs:a=np.kron(a,f)
    return a

def embed_one(A,i,N,r):
    fs=[np.eye(N,dtype=complex) for _ in range(2*r)]
    fs[i]=A
    return kron_all(fs)

def embed_pair(A,i,j,N,r):
    # Every pair projection and swap embedded by explicit index equality.
    D=N**(2*r)
    inds=list(itertools.product(range(N), repeat=2*r))
    out=np.zeros((D,D),complex)
    others=[k for k in range(2*r) if k not in (i,j)]
    for x,b in enumerate(inds):
        for h,c in enumerate(inds):
            if all(b[k]==c[k] for k in others):
                out[x,h]=A[b[i]*N+b[j], c[i]*N+c[j]]
    return out

def weyl(N,a,b):
    e=np.eye(N,dtype=complex)
    return np.roll(e,a,axis=0)@np.diag(np.exp(2j*np.pi*b*np.arange(N)/N))

def case(N,r):
    dim=N**(2*r)
    I=np.eye(dim,dtype=complex)
    ws=[weyl(N,a,b) for a,b in itertools.product(range(N),repeat=2)]
    om=np.eye(N,dtype=complex).reshape(-1)/np.sqrt(N)
    P0=np.outer(om,om.conj())
    E=sum((embed_pair(P0,i,j,N,r) for i in range(r) for j in range(r,2*r)),np.zeros_like(I))
    swap=np.eye(N*N,dtype=complex).reshape(N,N,N,N).transpose(1,0,2,3).reshape(N*N,N*N)
    S=sum((embed_pair(swap,i,j,N,r) for s in (range(r),range(r,2*r)) for i,j in itertools.combinations(s,2)),np.zeros_like(I))
    exact=2*r*I+2*S/N-2*E
    direct=np.zeros_like(I)
    for w in ws:
        L=sum((embed_one(w,i,N,r) for i in range(r)),np.zeros_like(I))
        R=sum((embed_one(w.T,j,N,r) for j in range(r,2*r)),np.zeros_like(I))
        C=L-R
        direct+=C.conj().T@C/N**2
    er=np.linalg.norm(exact-direct,2)
    assert er<1e-10
    eig=np.linalg.eigvalsh(direct)
    gap=min(eig[eig>1e-8])
    assert abs(gap-2)<1e-10
    mons=[]
    for k in sorted(set([1,2,min(3,N*N),N*N])):
        B=sum((np.outer((np.kron(w,np.eye(N))@om),(np.kron(w,np.eye(N))@om).conj()) for w in ws[:k]),np.zeros((N*N,N*N),complex))
        Ps=[embed_pair(B,0,j,N,r) for j in range(r,2*r)]
        overlap=np.linalg.norm(Ps[0]@Ps[1],2) if r>=2 else 0
        sum_norm=np.linalg.norm(sum(Ps),2)
        assert overlap<=k/N+1e-10
        assert sum_norm<=1+(r-1)*k/N+1e-10
        mons.append((k,round(float(overlap),12),round(float(sum_norm),12)))
    print("N,r",N,r,"spectrum",gap,"Haar dimension",sum(abs(eig)<1e-8),"Casimir identity error",er,"Bell checks",mons)

for N,r in ((2,2),(2,3),(3,2)):
    case(N,r)

for N in range(2,7):
    n=0
    mins=10**10
    for v in itertools.combinations_with_replacement(range(-4,5),N):
        if sum(v)==0 and any(v):
            u=v[::-1]
            assert all(sum(u[:k])>=1 for k in range(1,N))
            val=sum(x*x for x in u)+sum(u[i]-u[j] for i in range(N) for j in range(i+1,N))
            mins=min(mins,val)
            n+=1
    assert mins==2*N
    print("exact weight checks",N,n,"Casimir numerator minimum",mins)


