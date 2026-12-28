#!/usr/bin/env python3
"""Finite diagnostics: all partial Bell matchings, polar trace norm, factorial
ratios, and moment tilting for a finite Laguerre quadrature law. No native
large-N trace or the asymptotic moderate-deviation theorem is simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math, itertools
from fractions import Fraction
import numpy as np
from scipy.linalg import block_diag
from scipy.special import roots_laguerre, gammaln, logsumexp

rng=np.random.default_rng(20261227)
tol=2e-9

def kron_all(xs):
    z=np.ones((1,1),complex)
    for x in xs: z=np.kron(z,x)
    return z

def rho(u,d): return kron_all([u]*d+[u.conj()]*d)

def matchings(r,d):
    for left in itertools.combinations(range(r),r-d):
        for right in itertools.combinations(range(r),r-d):
            for b in itertools.permutations(right): yield tuple(zip(left,b))

def E_matrix(N,r,d,P):
    left_used={i for i,j in P}; right_used={j for i,j in P}
    fl=[i for i in range(r) if i not in left_used]; fr=[j for j in range(r) if j not in right_used]
    E=np.zeros((N**(2*r),N**(2*d)))
    for q,a in enumerate(itertools.product(range(N),repeat=2*d)):
        left=[None]*r; right=[None]*r
        for i,v in zip(fl,a[:d]): left[i]=v
        for j,v in zip(fr,a[d:]): right[j]=v
        for b in itertools.product(range(N),repeat=r-d):
            for (i,j),v in zip(P,b): left[i]=right[j]=v
            idx=np.ravel_multi_index(tuple(left+right),(N,)*(2*r))
            E[idx,q]=N**(-(r-d)/2)
    return E

def harmonic_basis(N,d):
    if d==0: return np.ones((1,1))
    Es=[E_matrix(N,d,d-1,P) for P in matchings(d,d-1)]
    u,s,_=np.linalg.svd(np.column_stack(Es),full_matrices=True)
    return u[:,np.count_nonzero(s>1e-10):]

def polar_and_trace(N,r):
    Qs=[harmonic_basis(N,d) for d in range(r+1)]
    blocks=[]; copies=[]; allzero=[]
    for d in range(r+1):
        Ps=list(matchings(r,d)); M=math.comb(r,d)**2*math.factorial(r-d)
        assert len(Ps)==M and len(set(Ps))==M
        for P in Ps:
            E=E_matrix(N,r,d,P)
            if d<r:
                # Disjoint insertion order has no effect on the exact product.
                assert np.array_equal(E,E_matrix(N,r,d,P[::-1]))
            if d==0: allzero.append(E)
            blocks.append(E@Qs[d]); copies.append(d)
    R=np.column_stack(blocks)
    u,s,vh=np.linalg.svd(R,full_matrices=False)
    assert len(s)==N**(2*r) and min(s)>1e-10
    J=vh.conj().T@u.conj().T
    assert np.linalg.norm(J.conj().T@J-np.eye(N**(2*r)),2)<tol
    u0,s0,_=np.linalg.svd(np.column_stack(allzero),full_matrices=False)
    u0=u0[:,s0>1e-10]; P0=u0@u0.conj().T
    if r<=N: assert round(np.trace(P0).real)==math.factorial(r)
    us=[]
    for _ in range(3):
        a=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,rr=np.linalg.qr(a)
        us.append(q*np.exp(-1j*np.angle(np.diag(rr))))
    ws=[.2,.3,.5]
    Mr=sum(w*rho(a,r) for w,a in zip(ws,us))
    assert abs(np.trace(Mr)-sum(w*abs(np.trace(a))**(2*r) for w,a in zip(ws,us)))<tol
    HMs=[np.zeros((1,1),complex)]+[Qs[d].conj().T@sum(w*rho(a,d) for w,a in zip(ws,us))@Qs[d] for d in range(1,r+1)]
    BB=block_diag(*[HMs[d] for d in copies])
    diff=Mr-P0
    assert np.linalg.norm(diff-J.conj().T@BB@J,2)<tol
    tn=np.sum(np.linalg.svd(diff,compute_uv=False))
    upper=sum(math.comb(r,d)**2*math.factorial(r-d)*np.sum(np.linalg.svd(HMs[d],compute_uv=False)) for d in range(1,r+1))
    assert tn<=upper+tol
    print(f'N={N}, r={r}, polar row {R.shape}, min singular={min(s):.6g}, Haar rank={len(s0[s0>1e-10])}, trace norm {tn:.6g}≤{upper:.6g}')

for N,r in [(2,1),(2,2),(2,3),(3,2),(3,3)]: polar_and_trace(N,r)

cnt=0
for k in range(1,60):
    for d in range(1,k+1):
        a=Fraction(math.comb(k,d)**2*math.factorial(k-d),math.factorial(k))
        b=Fraction(math.prod(range(k-d+1,k+1)),math.factorial(d)**2)
        assert a==b<=Fraction(k**d,math.factorial(d)**2)
        cnt+=1
print(f'exact factorial ratio {cnt} checks')

# Finite positive law, 64-point Gaussian-Laguerre quadrature, whose first
# 127 moments integrate the Exp(1) distribution exactly in exact arithmetic.
x,w=roots_laguerre(64); lx=np.log(x); lw=np.log(w)
logM=np.array([logsumexp(lw+k*lx) for k in range(128)])
assert np.max(abs(logM-gammaln(np.arange(128)+1)))<1e-10
for target in [20.,50.,80.]:
    k=math.ceil(1.15*target); delta=.15
    tilted=np.exp(lw+k*lx-logM[k]); mu=np.sum(tilted*x); sec=np.sum(tilted*x*x)
    assert abs(mu-(k+1))<1e-8 and abs(sec-(k+1)*(k+2))<1e-5
    event=(x>=k*(1-delta/2))&(x<=k*(1+delta/2))
    assert np.all(x[event]>=target)
    assert tilted[event].sum()>0
    loglower=logM[k]-k*np.log(k*(1+delta/2))+np.log(tilted[event].sum())
    logtrue=logsumexp(lw[x>=target]); floor=math.floor(target)
    assert loglower<=logtrue+1e-10<=logM[floor]-floor*np.log(target)+2e-10
    print(f'finite positive law x={target:g}, tilt k={k}, relative spread={math.sqrt(sec-mu*mu)/k:.5g}, loglower={loglower:.5g}, logtail={logtrue:.5g}')
print('PASS: all matchings, polar trace norm, factorial weights, finite-law moment tilt.')
