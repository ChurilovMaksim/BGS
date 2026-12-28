#!/usr/bin/env python3
"""Exact Gaussian-integer moment pencils and random noisy block-Krylov fixtures.
Does not prove native universality or evaluate the literal asymptotic data.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations
from fractions import Fraction as Q
from random import Random
import numpy as np

Z=(0,0); ONE=(1,0); PH=(ONE,(0,1),(-1,0),(0,-1))
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def cj(a): return a[0],-a[1]
def sums(xs):
    z=Z
    for x in xs: z=add(z,x)
    return z

def div_exact(a,b):
    v=mul(a,cj(b)); k=b[0]**2+b[1]**2
    assert k>0 and v[0]%k==v[1]%k==0
    return v[0]//k,v[1]//k

def det(mat):
    a=[row[:] for row in mat]; n=len(a); den=ONE; inv=0
    for k in range(n-1):
        p=next((i for i in range(k,n) if a[i][k]!=Z),None)
        if p is None: return Z
        if p!=k: a[k],a[p]=a[p],a[k]; inv^=1
        v=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j]=div_exact(sub(mul(a[i][j],v),mul(a[i][k],a[k][j])),den)
        den=v
    return mul(PH[inv*2],a[-1][-1])

def mm(a,b): return [[sums(mul(x,y) for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def adj(a): return [[cj(x) for x in row] for row in zip(*a)]
def eye(n): return [[ONE if i==j else Z for j in range(n)] for i in range(n)]
def pencil(B,A,z): return [[sub(b,mul(z,a)) for b,a in zip(br,ar)] for br,ar in zip(B,A)]

def exact_fixture(blocks,r,degree,rng):
    n=sum(d for d,_ in blocks); U=[[Z for j in range(n)] for i in range(n)]; j=0
    for d,phase in blocks:
        for s in range(d): U[j+(s+1)%d][j+s]=phase if s+1==d else ONE
        j+=d
    I=eye(n); assert mm(adj(U),U)==I
    V=[[rng.choice(PH) for _ in range(r)] for _ in range(n)] # omit common physical normalization
    p=[I]
    for _ in range(degree+1): p.append(mm(p[-1],U))
    G=[mm(adj(V),mm(t,V)) for t in p]
    S=[sum((row for row in rows),[]) for rows in zip(*(mm(adj(p[t]),V) for t in range(degree+1)))]
    A0=mm(adj(S),S); A1=mm(adj(S),mm(U,S)); h=r*(degree+1)
    for i in range(h):
        t,a=divmod(i,r)
        for j in range(h):
            s,b=divmod(j,r)
            for off,mat in ((0,A0),(1,A1)):
                k=t+off-s; val=G[k][a][b] if k>=0 else cj(G[-k][b][a])
                assert val==mat[i][j]
    for jj in combinations(range(h),n):
        T=[[row[j] for j in jj] for row in S]
        if det(T)!=Z: break
    else: raise AssertionError('fixture lacked a full-rank Krylov matrix')
    A=[[A0[i][j] for j in jj] for i in jj]; B=[[A1[i][j] for j in jj] for i in jj]
    C=det(A); assert C[1]==0 and C[0]>0
    # n+1 distinct complex evaluations identify the entire degree n polynomial.
    for t in range(n+1):
        z=(t-2,(t+1)%3); assert det(pencil(B,A,z))==mul(C,det(pencil(U,I,z)))
    assert B!=A
    return 2*h*h,n+1


def toep(gs,d,off):
    def block(k): return gs[k] if k>=0 else gs[-k].conj().T
    return np.block([[block(t+off-s) for s in range(d+1)] for t in range(d+1)])


def angle_match(U,V):
    x=np.sort(np.angle(np.linalg.eigvals(U))); y=np.sort(np.angle(np.linalg.eigvals(V)))
    return min(np.max(np.abs(np.angle(np.exp(1j*(x-np.roll(y,k)))))) for k in range(len(x)))


def noise_fixture(n,r,d,rng):
    V=rng.choice(np.array([1.,1j,-1.,-1j]),(n,r))/np.sqrt(n)
    fixed,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    theta=np.arange(n)*2*np.pi/n; theta[1:3]=theta[0]; theta[3]=1.e-9
    U=(fixed*np.exp(1j*theta))@fixed.conj().T; W=np.sqrt(n/r)*V
    S=np.concatenate([np.linalg.matrix_power(U.conj().T,t)@W for t in range(d+1)],axis=1)
    gs=[V.conj().T@np.linalg.matrix_power(U,k)@V for k in range(d+2)]
    gram=(n/r)*toep(gs,d,0); shift=(n/r)*toep(gs,d,1)
    assert np.linalg.norm(gram-S.conj().T@S,2)<1.e-10
    assert np.linalg.norm(shift-S.conj().T@U@S,2)<1.e-10
    floor=np.linalg.eigvalsh(S@S.conj().T)[0]; assert floor>1.e-7
    noise_errs=[]
    for eps in (0.,1.e-9,1.e-6):
        ng=[]
        for k,g in enumerate(gs):
            E=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)); E*=eps/np.linalg.norm(E,2)
            if k==0: E=(E+E.conj().T)/2
            ng.append(g+E)
        A=(n/r)*toep(ng,d,0);B=(n/r)*toep(ng,d,1)
        ev,e=np.linalg.eigh((A+A.conj().T)/2); R=e[:,-n:]/np.sqrt(ev[-n:]); K=R.conj().T@B@R
        X,_,Y=np.linalg.svd(K); Uhat=X@Y; err=angle_match(U,Uhat)
        noise_errs.append(err)
        assert err<=3.e-12+30*np.sqrt(n)*(d+1)*(n/r)*eps/floor
    # A conjugation fixing the columns cannot be distinguished and can change the physical matrix.
    q,_=np.linalg.qr(V); reflection=2*q@q.conj().T-np.eye(n)
    alt=reflection@U@reflection; assert np.linalg.norm(alt-U,2)>1.e-4
    assert np.linalg.norm(V.conj().T@alt@V-gs[1],2)<1.e-12
    assert np.linalg.matrix_rank(np.concatenate([np.linalg.matrix_power(U.conj().T,t)@np.tile(W[:,0:1],(1,r)) for t in range(d+1)],axis=1),tol=1.e-8)<n
    return noise_errs


def main():
    rng=Random(2035); ct=pc=0
    for blocks,r,d in (([(2,(0,1)),(2,(0,1)),(1,ONE)],3,2), ([(3,ONE),(3,ONE),(1,(-1,0))],3,2), ([(3,(0,-1))]*3,3,3)):
        a,b=exact_fixture(blocks,r,d,rng);ct+=a;pc+=b
    for m in range(2,31):
        counts=[sum(a+b==t for a in range(m) for b in range(m)) for t in range(2*m-1)]
        assert sum(counts)==m*m and max(counts)==m
        energy=[Q(rng.randrange(1,99),13) for _ in counts]
        assert sum(Q(b*b,m**4)*e for b,e in zip(counts,energy)) <= sum(energy)/m**2
    nr=np.random.default_rng(2035)
    try_cases=[noise_fixture(n,r,d,nr) for n,r,d in ((13,5,7),(19,7,8),(29,10,9))]
    print('PASS %d exact Gaussian-integer block entries and %d characteristic-pencil tests, including nonreal and repeated eigenvalues.'%(ct,pc))
    print('PASS 29 exact compact-filter Fourier coefficient bounds; 3 clustered noisy spectra; max matched errors:',np.max(try_cases,axis=0).tolist())
    print('PASS identical-state rank collapse and conjugacy/physical-eigenbasis negative controls; no BGS evaluation.')


if __name__=='__main__':
    main()
