#!/usr/bin/env python3
"""Finite mixed-tensor intertwiners: overlapping Bell insertion ranges,
exact polar reduction and harmonic Casimir/gap arithmetic. No native large-N
trajectory, weighted cover, or full proof formalization is claimed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools
from fractions import Fraction as F
import numpy as np
from scipy.linalg import block_diag

rng=np.random.default_rng(20261227)
tol=3e-10

def nrm(a):
    return np.linalg.norm(a,2) if min(a.shape,default=0)>0 else 0.

def kron_all(xs):
    z=np.ones((1,1),complex)
    for x in xs: z=np.kron(z,x)
    return z

def rho(u,d): return kron_all([u]*d+[u.conj()]*d)

def lie(a,d):
    N=a.shape[0]; I=np.eye(N)
    ret=np.zeros((N**(2*d),N**(2*d)),complex)
    for j in range(2*d):
        ret+=kron_all([((a if j<d else -a.T) if k==j else I) for k in range(2*d)])
    return ret

def insert(N,d,i,j):
    E=np.zeros((N**(2*d),N**(2*d-2)))
    for q,remaining in enumerate(itertools.product(range(N),repeat=2*d-2)):
        left=list(remaining[:d-1]); right=list(remaining[d-1:])
        for a in range(N):
            v=left.copy(); w=right.copy(); v.insert(i,a); w.insert(j,a)
            row=np.ravel_multi_index(tuple(v+w),(N,)*(2*d))
            E[row,q]=1/np.sqrt(N)
    return E

def inv_projector(N,d):
    if d==0: return np.ones((1,1))
    v=[]
    for p in itertools.permutations(range(d)):
        z=np.zeros(N**(2*d))
        for a in itertools.product(range(N),repeat=d):
            b=tuple(a[p[j]] for j in range(d)); idx=np.ravel_multi_index(a+b,(N,)*(2*d))
            z[idx]=N**(-d/2)
        v.append(z)
    q,s,_=np.linalg.svd(np.column_stack(v),full_matrices=False)
    q=q[:,s>1e-10]
    return q@q.T

def rand_unitary(N):
    z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,r=np.linalg.qr(z)
    return q*np.exp(-1j*np.angle(np.diag(r)))


def weyl(N,a,b):
    # Any modular Weyl scalar convention gives the same squared Lie average.
    return np.diag(np.exp(2j*np.pi*b*np.arange(N)/N))@np.roll(np.eye(N),a,axis=0)


def verify_case(N,d,us,ws):
    I=np.eye(N**(2*d)); L=N**(2*d-2)
    Es=[insert(N,d,i,j) for i in range(d) for j in range(d)]
    for E in Es: assert nrm(E.T@E-np.eye(L))<tol
    R=np.column_stack(Es)
    Q,s,Vh=np.linalg.svd(R,full_matrices=True)
    rk=np.count_nonzero(s>1e-10); Ql=Q[:,:rk]; Qh=Q[:,rk:]
    Pl=Ql@Ql.conj().T; Ph=Qh@Qh.conj().T
    # Partial polar isometry J=E*(EE*)^-1/2 on L, extended by zero on H.
    J=Vh[:rk,:].conj().T@Ql.conj().T
    assert nrm(J.conj().T@J-Pl)<tol
    assert nrm(R.conj().T@Qh)<tol
    assert nrm(Pl+Ph-I)<tol
    # Overlap MUST be handled, not assumed disjoint; report nonzero Gram overlap.
    max_overlap=max((nrm(a.T@b) for i,a in enumerate(Es) for b in Es[i+1:]),default=0.)
    group_error=0.; lie_error=0.
    for u in us:
        U=rho(u,d); Ul=rho(u,d-1)
        for E in Es: assert nrm(U@E-E@Ul)<tol
        block=block_diag(*([Ul]*d**2))
        group_error=max(group_error,nrm(J@U-block@J),nrm(Ph@U-U@Ph))
    for a,b in [(0,1),(1,0),(1,1)]:
        A=lie(weyl(N,a,b),d)
        lie_error=max(lie_error,nrm(Ph@A-A@Ph),nrm(Ph@A.conj().T-A.conj().T@Ph))
    assert max(group_error,lie_error)<tol
    # Exact Haar invariant permutation span for these small tensor examples.
    P=inv_projector(N,d); Plo=inv_projector(N,d-1)
    assert nrm(P@Qh)<tol
    M=sum(w*rho(u,d) for w,u in zip(ws,us))-P
    Mlo=sum(w*rho(u,d-1) for w,u in zip(ws,us))-Plo
    assert nrm(J@M-block_diag(*([Mlo]*d**2))@J)<tol
    hnorm=nrm(Qh.conj().T@M@Qh); lnorm=nrm(Ql.conj().T@M@Ql)
    assert lnorm<=nrm(Mlo)+tol
    assert abs(nrm(M)-max(hnorm,lnorm))<tol
    # Uniform full Weyl Casimir on H, an auxiliary finite test; the sparse
    # actual orbit potential bound is proved analytically in the manuscript.
    if Qh.shape[1]:
        G=np.zeros_like(M)
        for a,b in itertools.product(range(N),repeat=2):
            A=lie(weyl(N,a,b),d)
            G+=A.conj().T@A/N**2
        lam=np.linalg.eigvalsh(Qh.conj().T@G@Qh)[0]
        assert lam>=2*d-2*d*(d-1)/N-1e-8
    else: lam=float('nan')
    print(f'N={N},d={d}, dimH={Qh.shape[1]}, polar rank={rk}, overlap={max_overlap:.6g}, '
          f'group={group_error:.2g}, Lie={lie_error:.2g}, lower≤{nrm(Mlo):.6g}, harmonic auxiliary gap={lam:.6g}')

for N,degs in [(2,[1,2,3]),(3,[1,2]),(5,[1,2])]:
    us=[rand_unitary(N) for _ in range(3)]
    for d in degs: verify_case(N,d,us,[.2,.3,.5])

# Exact rational exponent margins in the harmonic corridor.
g,u=F(1,11),F(1,10)
assert 0<g<u and u+4*g==F(51,110)<F(1,2)
assert u+3*g<F(1,2)
assert F(3,5)*F(1,8)-F(1,10)==-F(1,40)
assert F(1,8)<F(1,6)
assert 2*F(1,8)<F(1,2)
assert 5*F(1,10)==F(1,2)
print('PASS: harmonic reduction, dimension-free recursive moment norm, auxiliary Weyl gap, rational kinetic margins.')
