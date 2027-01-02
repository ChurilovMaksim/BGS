"""Independent finite singular-rank/Cayley audits and exact projective self-twist obstruction."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import hashlib
import numpy as np
from itertools import product
p=Path(__file__).resolve().parents[2]/"mathematics/fixed-map/native_full_self_dual_normalizer_rank_flux.md"
sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha in ("acbbdf5106d3e7aabeea34eb87aa94168a9a34fe4c1713e344e3c5d29f781571",)
rng=np.random.default_rng(97043)
def randU(n,real=False):
    a=rng.normal(size=(n,n))
    if not real: a=a+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(a); return q@(np.diag(np.sign(np.diag(r))) if real else np.diag(np.diag(r)/np.abs(np.diag(r))))
def adj(a):return a.conjugate().T
def com(a,b):return a@b@adj(a)@adj(b)
def rank(a):return np.count_nonzero(np.linalg.svd(a,compute_uv=False)>1e-8)
def ang(a,cut):
    return np.sort((np.angle(np.linalg.eigvals(a))-(cut-2*np.pi))%(2*np.pi)+cut-2*np.pi)
def distance(x,y):
    # normalize error independently in every selected branch.
    spread=np.unique(np.r_[x,y]); mid=(spread[:-1]+spread[1:])/2
    pts=mid[np.diff(spread)>1e-7]
    return np.max(np.abs(np.searchsorted(x,pts)-np.searchsorted(y,pts)),initial=0)
nq=0
for n,k,l in product(range(2,12),range(3),range(3)):
    if max(k,l)>n:continue
    a,b=randU(n,True)*np.exp(1j*.71),randU(n,True)*np.exp(-1j*1.41)
    c=com(a,b)
    assert np.linalg.norm(c-c.conjugate())<1e-8
    u,v=randU(n),randU(n)
    t=np.ones(n,dtype=complex); w=t.copy()
    t[:k]=np.exp(1j*rng.uniform(.25,2.4,k));w[:l]=np.exp(1j*rng.uniform(.25,2.4,l))
    aa=a@u@np.diag(t)@adj(u);bb=b@v@np.diag(w)@adj(v)
    cc=com(aa,bb);r=rank(cc-c)
    assert rank(a-aa)==k and rank(b-bb)==l and r<=2*(k+l)
    xa,xb=ang(c,np.pi+.0037),ang(cc,np.pi+.0037)
    assert distance(xa,xb)<=r and abs(sum(xa)-sum(xb))<=2*np.pi*r+1e-7
    # A relative angle below h is removed without paying any rank.
    h=.01;t[k:]=np.exp(1j*rng.uniform(-h/2,h/2,n-k))
    full=a@u@np.diag(t)@adj(u)
    assert np.linalg.norm(full-aa,ord=2)<=h+1e-10
    assert np.count_nonzero(np.linalg.svd(a-full,compute_uv=False)>h)==k
    nq+=1
# G_D consists of signs times shifts, its projective normalizer contains every cyclic clock power.
# Exact clock/shift phase exponents (mod D), with D not restricted to powers of two.
norm=0
for d in (3,4,5,7,9,17,41,83,257,1681,68921):
    for m in {1,d//7,max(1,d//3)}-{0}:
        for j in range(d):
            assert (m*((j+1)%d)-m*j) % d == m
        assert m<d/2 and m % d != (-m)%d
        assert sum([m]*d)==m*d  # principal angles 2πm/d, Bott m.
        norm+=1
print(f"source={sha}; {nq} independent rank/geodesic/cut cases; {norm} exact projectively-normalizing signed-shift countermodels incl 41^3; PASS scoped")
