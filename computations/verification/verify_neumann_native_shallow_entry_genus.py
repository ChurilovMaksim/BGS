"""Independent finite normalized Bell-filtration, Casimir and basis projection fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product,combinations,permutations
from math import comb
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,hstack
rng=np.random.default_rng(20261227)

def matchings(s,k):
    for le in combinations(range(s),k):
        for ri in permutations(range(s),k):yield tuple(zip(le,ri))
def insert(N,s,M):
    k=len(M);d=s-k
    used={i for i,j in M}|{s+j for i,j in M};free=[i for i in range(2*s) if i not in used]
    rr=[];cc=[]
    for column,labels in enumerate(product(range(N),repeat=2*d)):
        for bells in product(range(N),repeat=k):
            target=[0]*(2*s)
            for i,a in zip(free,labels):target[i]=a
            for (i,j),a in zip(M,bells):target[i]=target[s+j]=a
            rr.append(np.ravel_multi_index(target,(N,)*(2*s)));cc.append(column)
    arr=coo_matrix((np.full(len(rr),N**(-k/2)),(rr,cc)),shape=(N**(2*s),N**(2*d))).tocsr()
    return arr

def basis(N,s,d):
    if d==s:return np.eye(N**(2*s))
    E=hstack([insert(N,s,M) for M in matchings(s,s-d)],format='csr')
    if E.shape[0]<=E.shape[1]:
        A=(E@E.T).toarray();v,u=eigh(A);return u[:,v>1e-8]
    G=(E.T@E).toarray();v,u=eigh(G);return E@(u[:,v>1e-8]/np.sqrt(v[v>1e-8]))

def site(a,i,k,N):
    z=np.ones((1,1),complex)
    for j in range(k):z=np.kron(z,a if i==j else np.eye(N))
    return z

def casimir(N,s):
    C=np.zeros((N**(2*s),N**(2*s)),complex)
    for a,b in product(range(N),repeat=2):
        M=np.zeros((N,N),complex)
        for j in range(N):M[(j+a)%N,j]=np.exp(2j*np.pi*b*j/N)
        D=sum(site(M,i,2*s,N)-site(M.T,s+i,2*s,N) for i in range(s))
        C+= D.conj().T@D/N**2
    return C

def swaps(N,s):
    dims=(N,)*(2*s); S=np.zeros((N**(2*s),N**(2*s)))
    for off in [0,s]:
        for i,j in combinations(range(s),2):
            for v,labels in enumerate(product(range(N),repeat=2*s)):
                L=list(labels);L[off+i],L[off+j]=L[off+j],L[off+i]
                S[np.ravel_multi_index(L,dims),v]+=1
    return S

worst=0.; cases=0; basis_cases=0
for N,R in [(2,3),(3,2),(4,2)]:
    Qs={(s,d):basis(N,s,d) for s in range(R+1) for d in range(s+1)}
    Ps={z:q@q.T for z,q in Qs.items()}
    for s in range(1,R+1):
        Es=[insert(N,s,((i,j),)).toarray() for i,j in product(range(s),repeat=2)]
        S=sum(E@E.T for E in Es); C=casimir(N,s)
        err=np.linalg.norm(C-(2*s*np.eye(N**(2*s))+2/N*swaps(N,s)-2*S),ord=2)
        worst=max(worst,float(err));assert err<1e-9
        for d in range(s):
            P=Ps[s,d];low=Ps[s-1,d]
            for E in Es:
                err=np.linalg.norm(P@E-E@low,2);worst=max(worst,float(err));assert err<1e-8;cases+=1
            QV=Qs[s,d];lam=s-d-(s*(s-1)+d*(d-1))/N
            assert np.linalg.eigvalsh(QV.T@S@QV).min()>=lam-1e-8
            assert np.linalg.eigvalsh(QV.T@C@QV).max()<=2*d+2*d*(d-1)/N+1e-8
            # Distinct tuples: if too few matches, projection exactly zero.
            if s<=N:
                tuples=list(permutations(range(N),s))
                for a,b in product(tuples,repeat=2):
                    M=len(set(a)&set(b));k=s-d;idx=np.ravel_multi_index(a+b,(N,)*(2*s));z=P[idx,idx]
                    if M<k:assert abs(z)<1e-8
                    lp=[u-d-(u*(u-1)+d*(d-1))/N for u in range(d+1,s+1)]
                    if M>=k and min(lp)>0:
                        val=np.prod([M-j for j in range(k)])/(N**k*np.prod(lp));assert z<=val+1e-8
                    basis_cases+=1
# Small but genuinely positive global epsilon regime; avoid allocating full square image matrix.
N=9;r=2;eps=Q(2*r*r,N);assert eps<1
for d in [0,1]:
    QV=basis(N,r,d);diag=np.sum(QV**2,axis=1);k=r-d
    for _ in range(400):
        a=tuple(rng.choice(N,r,replace=False));b=tuple(rng.choice(N,r,replace=False));M=len(set(a)&set(b));idx=np.ravel_multi_index(a+b,(N,)*(2*r));z=diag[idx]
        if M<k:assert z<1e-9
        else:
            bound=Q(comb(M,k),N**k)
            for j in range(1,k+1):bound/=1-eps/j
            assert z<=float(bound)+1e-9
        basis_cases+=1
assert Q(1,9)<Q(1,8) and Q(1,40)+4*Q(1,9)<Q(1,2) and Q(1,50)<Q(1,40)
print('PASS: shared/nonorthogonal insertions, exact commutation cases',cases,'Casimir/range residual',worst,'distinct basis cases',basis_cases,'and rational shallow exponents.')
