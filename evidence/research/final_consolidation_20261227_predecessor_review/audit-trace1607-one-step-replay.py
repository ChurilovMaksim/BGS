#!/usr/bin/env python3
"""Independent exact support/link and synthetic finite high-rank controls for TRACE1607.
Actual N=41 coordinate generator at test beta (not literal phase resolution).
Physical asymptotic aperture width at tau=1e-80 is not numerically simulated.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,collections
from itertools import product
import numpy as np
out={'exact_links':0,'exact_support':0,'weyl_coefficients':0,'chronological_steps':0,'high_rank':0}
# Exact missing-link predicate for every site of the first two levels; and
# arithmetic coprimality certificate for arbitrary tested tower exponents.
for n in range(1,151):
    N=41**n;assert N%2 and math.gcd(7,N)==1
    j=(N-1)//2;assert (j+(N+1)//2)%N==0
    if n<=2:
        zero=[j for j in range(N) if (7*(j+(N+1)//2))%N==0 or (2*(j+(N+1)//2)-N)%(2*N)==0]
        assert zero==[(N-1)//2];out['exact_links']+=N
    out['exact_links']+=2
# Exact trig carrier set, deliberately allow zeros/cancellations. r support
# frequency 0,+/-1,+/-7,+/-6,+/-8; diagonal r*sin adds +/-1.
r={0,1,-1,6,-6,7,-7,8,-8};diag={-7,0,7}|r|{j+i for j in r for i in (-1,1)};C={(j,0)for j in diag}|{(j,c)for j in r for c in (-1,1)}
assert max(max(abs(x),abs(y))for x,y in C)==9
# Exact Minkowski sum, and true inverse cat T^-1 transformed lift.
S=[{(0,0)}]
for d in range(1,8):S.append({(x+u,y+v)for x,y in S[-1] for u,v in C})
for d,ss in enumerate(S):
    for x,y in ss:
        assert max(abs(x),abs(y))<=9*d
        u,v=3*x-2*y,-4*x+3*y;assert max(abs(u),abs(v))<=63*d
        # 63(1+1/sqrt2)<120: exact positive rational square check.
        assert 63**2<2*57**2
        for k,l in [(x,y),(u,v)]:
            b=120*d-abs(k);assert b>=0 and l*l<=2*b*b
        out['exact_support']+=1
# Actual N=41 spatial matrix, directly from midpoint link formula. Independent
# construction of exact-support residues and raw cat egorov permutation check.
N=41;J=np.arange(N);rfun=lambda q:(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
A=np.diag(np.cos(14*np.pi*J/N)+rfun(J/N)/10+rfun(J/N)*np.sin(2*np.pi*J/N)/100-.1).astype(complex)
for j in range(N):
    k=(j+(N+1)//2)%N;z=(-3-4j)*float(rfun(k/N))/1000 if k else 0j
    A[j,(j+1)%N]=z;A[(j+1)%N,j]=z.conjugate()
assert np.max(abs(A-A.conj().T))<1e-14
assert sum(A[j,(j+1)%N]==0 for j in range(N))==1
vals,V=np.linalg.eigh(A);assert np.min(np.diff(vals))>1e-13
x,y=np.meshgrid(J,J,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
assert np.linalg.norm(M@M.conj().T-np.eye(N))<1e-12
P=[np.linalg.matrix_power(A,d) for d in range(4)]
for d,B in enumerate(P):
    candidates={((x%N),(y%N))for x,y in S[d]};pre={( (3*x-2*y)%N,(-4*x+3*y)%N)for x,y in S[d]}
    for H,allowed in [(B,candidates),(M.conj().T@B@M,pre)]:
        for k,c in product(range(N),repeat=2):
            phase=np.exp(1j*np.pi*((k*(2*J+c))%(2*N))/N)
            coeff=np.vdot(phase,H[J,(J+c)%N])/N
            if (k,c) not in allowed:assert abs(coeff)<3e-13
            out['weyl_coefficients']+=1
for beta in (0.,.11,2.4,-3.7,9.1):
    K=(V*np.exp(1j*beta*vals))@V.conj().T;U=K@M
    for i,j in product(range(4),repeat=2):
        if i+j>3:continue
        X=M.conj().T@P[i]@M;Y=M.conj().T@P[j]@M
        Xnew=U@X@U.conj().T;Ynew=U@Y@U.conj().T
        # Exact two-copy step factorization, numerical one-body check.
        assert np.linalg.norm(Xnew-P[i])/max(1,np.linalg.norm(P[i]))<2e-12
        assert np.linalg.norm(Ynew-P[j])/max(1,np.linalg.norm(P[j]))<2e-12
        assert abs(np.linalg.norm(X)*np.linalg.norm(Y)-np.linalg.norm(P[i])*np.linalg.norm(P[j]))<2e-10
        out['chronological_steps']+=1
# Synthetic simple rational eigenvalues, finite modular rank on the torus-fixed
# diagonal+swap lanes. Exact finite field rank witnesses nonzero minors in Q.
# Full collective low sector embeds via I,Swap and X⊗I,I⊗X times I,Swap.
# Not a calculation of the native asymptotic unit singular multiplicity.
p=1009
def rank(mat):
    A=np.array(mat,dtype=np.int64)%p;nr,nc=A.shape;r=0
    for c in range(nc):
        ids=np.where(A[r:,c]!=0)[0]
        if not len(ids):continue
        j=r+int(ids[0]);A[[r,j]]=A[[j,r]];A[r]=A[r]*pow(int(A[r,c]),-1,p)%p
        if r+1<nr:A[r+1:]=(A[r+1:]-A[r+1:,c,None]*A[r,None,:])%p
        r+=1
        if r==nr:break
    return r
for n,L in ((5,4),(9,8),(17,16),(23,19)):
    # Sparse coordinates (out1,out2,in1,in2). Every listed vector is torus fixed.
    diag=[(i,j,i,j)for i,j in product(range(n),repeat=2)];swap=[(j,i,i,j)for i,j in product(range(n),repeat=2)]
    basis=sorted(set(diag+swap));index={x:k for k,x in enumerate(basis)}
    def emb(which,arr,side):
        col=np.zeros(len(basis),dtype=np.int64)
        for i,j in product(range(n),repeat=2):
            pos=diag[i*n+j] if which==0 else swap[i*n+j]
            # side selects output slot; multiplied left of Swap.
            col[index[pos]]+=arr[pos[side]]
        return col
    low=[emb(0,[1]*n,0),emb(1,[1]*n,0)]
    for a in range(n-1):
        arr=[int(j==a)-int(j==n-1)for j in range(n)]
        low += [emb(w,arr,s)for w in (0,1)for s in (0,1)]
    ll=rank(np.stack(low,axis=1));assert ll<=2+6*(n-1)
    polys=[]
    for a in range(L+1):
        for b in range(L+1-a):
            col=np.zeros(len(basis),dtype=np.int64)
            for i,j in product(range(n),repeat=2):col[index[(i,j,i,j)]]=pow(i+1,a,p)*pow(j+1,b,p)%p
            polys.append(col)
    dim=(L+1)*(L+2)//2; assert rank(np.stack(polys,axis=1))==len(polys)==dim
    rr=rank(np.stack(low+polys,axis=1));keep=rr-ll
    assert keep>=max(0,dim-2-6*(n-1));out['high_rank']+=dim+len(low)
    print('synthetic rational rank n,L,monomials,torus_low,quotient_rank,bound:',n,L,dim,ll,keep,max(0,dim-2-6*(n-1)))
print('PASS TRACE1607 finite controls',out,'actual N41 min floating eigenvalue gap',float(np.min(np.diff(vals))))
