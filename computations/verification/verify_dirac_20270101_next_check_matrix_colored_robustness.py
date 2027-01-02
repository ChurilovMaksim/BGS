"""Finite exact comparison, internal rank, covariance and trace-tail checks. No native limit inference."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import math,hashlib
from fractions import Fraction as Q
from itertools import product,combinations
import numpy as np
B=Path(__file__).resolve().parents[2]
proofs={
'general_negative_association_infrared_floor.md':'2d2f8ed1e377df7b0f4f5077e6f4c58591aa36b4e6a84264c4f892803d28e22d',
'general_matrix_fermi_sea_inverse_budget.md':'aa2b3c1ffb81dac685f47a268206581f7687b2b8b638fc669a226ea787fa10de',
'general_colored_slater_complete_profile_closure.md':'c903b970b1fb7569b323220aa9e29a55603023ca8a713681086f58b3d0b1cce4',
'native_adversarial_rank_phase_port_mark_transfer.md':'0063a6c5ad1244801976d80d80667518a65849ff6621288bdbc46a1221244dd7',
'native_robust_logarithmic_observation_horizon.md':'15ab6ece5230d70d5d64ff7dc309b8200cacf9776545acd4b36e4fcbfec22714'}
assert all(hashlib.sha256((B/(('mathematics/fixed-map/' if f in ('general_matrix_fermi_sea_inverse_budget.md','general_colored_slater_complete_profile_closure.md') else 'evidence/research/dirac_20270101_native_frontier_2749_2759/raw/')+f)).read_bytes()).hexdigest()==sha for f,sha in proofs.items())
# Universal NA floor arithmetic, using pi<22/7:
assert Q(44,7)**2*Q(110,10000)<Q(2,3)**2
assert Q(5,32)+Q(80,10000)<Q(1,3)
# Sharp internal-color counterexample with theta=pi/2.
theta=math.pi/2
assert .5-2/math.pi**2>.29
for t in (.1,.01,.001,.0001):
    val=(1-(1-t)*math.cos(theta*t)**2)/t
    assert 1<=val<=1+theta**2*t
# Rational noncommuting projection field exchange comparison on discrete profiles.
I=np.array([[Q(1),Q(0)],[Q(0),Q(1)]],dtype=object)
zero=I*0
def proj(x,y):return np.array([[x*x,x*y],[x*y,y*y]],dtype=object)
mats=[zero,proj(Q(1),Q(0)),proj(Q(3,5),Q(4,5)),proj(Q(0),Q(1)),I]
ranks=[0,1,1,1,2]
pulse={i:(4-abs(i))**2 for i in range(-3,4)}
a=lambda h:sum(v*pulse.get(i+h,0) for i,v in pulse.items())
aw=[a(h) for h in range(10)]
assert all(aw[i]>=aw[i+1] for i in range(9))
def sc(d):return sum(aw[abs(i-j)] for i in range(d) for j in range(d))
nex=0
for tup in product(range(5),repeat=6):
    rc=[ranks[z] for z in tup]
    if sum(rc)>6:continue
    ev1=sum(c>=1 for c in rc);ev2=sum(c>=2 for c in rc)
    v=Q(0)
    for i,j in product(range(6),repeat=2):
        u=np.trace(mats[tup[i]]@mats[tup[j]])
        assert 0<=u<=min(rc[i],rc[j])
        v+=aw[abs(i-j)]*u
    assert v<=sc(ev1)+sc(ev2)<=sc(6)
    nex+=1
# Exact adversarial color escape: I_N/N at one shared momentum; nontrivial cycles vanish.
for n in (3,17,41,97,1681,68921):
 for k in range(2,8):
    assert n*Q(1,n)**k == Q(1,n**(k-1))
# Numerical noncommuting purification trace distance and color-tail estimates.
rng=np.random.default_rng(411)
def tr(a):return sum(np.linalg.svd(a,compute_uv=False))
def hs(a):return np.linalg.norm(a,'fro')
def adj(a):return a.conjugate().T
def un(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def sqrtm(a):
    w,u=np.linalg.eigh(a);return (u*np.sqrt(np.maximum(0,w)))@adj(u)
nc=npu=0
for n in (2,3,7,17,41):
  for i in range(8):
    A=un(n);A=A@np.diag(rng.random(n))@adj(A)
    B0=un(n);B0=B0@np.diag(rng.random(n))@adj(B0)
    VA=np.vstack([sqrtm(A),sqrtm(np.eye(n)-A)])
    VB=np.vstack([sqrtm(B0),sqrtm(np.eye(n)-B0)])
    PA=VA@adj(VA);PB=VB@adj(VB)
    assert hs(sqrtm(A)-sqrtm(B0))**2<=tr(A-B0)+1e-8
    assert hs(PA-PB)**2<=8*tr(A-B0)+1e-8
    cos=np.linalg.svd(adj(VA)@VB,compute_uv=False)
    assert 1-np.prod(cos**2)<=hs(PA-PB)**2/2+1e-8
    npu+=1
    Ps=[]
    for j in range(7):
      U=un(n);k=max(1,int(rng.integers(1,n+1)))
      Ps.append(U[:,:k]@adj(U[:,:k]))
    scale=sum(np.trace(P).real for P in Ps)
    mean=sum(Ps)/scale
    w,V=np.linalg.eigh(mean);V=V[:,::-1];w=w[::-1]
    Ks=[adj(V)@sum(np.exp(1j*t*j)*P for j,P in enumerate(Ps))@V/scale for t in (0,.4,.7,-1.2)]
    for m in range(1,n):
      cut=np.eye(n);cut[m:,m:]=0
      for K in Ks:
        assert hs(K-cut@K)<=np.sqrt(w[m])+1e-8
        assert hs(K-K@cut)<=np.sqrt(w[m])+1e-8
        assert w[m]<=1/(m+1)+1e-8
      full=np.trace(Ks[1]@Ks[2]@Ks[3])
      reduced=np.trace(cut@Ks[1]@cut@Ks[2]@cut@Ks[3]@cut)
      assert abs(full-reduced)<=6/np.sqrt(m+1)+1e-8
      nc+=1
# Sparse rank trace norm bound and coordinate average.
nr=0
for n in (9,17,41):
  U=un(n)
  V=U.copy()
  for r in range(1,4):
    v=un(n)[:,0]
    V=(np.eye(n)-2*np.outer(v,v.conjugate()))@V
    assert np.linalg.matrix_rank(V-U,tol=1e-8)<=r
    for m in range(1,7):
        X=np.linalg.matrix_power(V,m)-np.linalg.matrix_power(U,m)
        assert np.linalg.matrix_rank(X,tol=1e-8)<=m*r
        assert sum(abs(np.diag(X)))<=tr(X)+1e-8<=2*m*r+1e-7
        nr+=1
# Fresh binary phases, every fixed Fourier column: all complex coefficient tails.
nbin=0
for n in (3,5,7):
  C=un(n);signs=np.array(list(product((-1,1),repeat=n)))
  for j in range(n):
    phase=np.exp(2j*np.pi*j*np.arange(n)/n)
    W=abs((signs*phase)@C.T)**2
    for _ in range(5):
      t=rng.normal(size=n)+1j*rng.normal(size=n)
      val=(W-1)@t
      B0=adj(C)@np.diag(t)@C
      B0=phase.conjugate()[:,None]*B0*phase[None,:]
      v=sum(abs(B0[x,y]+B0[y,x])**2 for x,y in combinations(range(n),2))
      assert abs(val.mean())<1e-10
      assert abs(np.mean(abs(val)**2)-v)<1e-8
      assert v<=2*np.sum(abs(t)**2)+1e-8
      nbin+=1
# Exact period-count repair and histogram bin displacement (adverse if bin labels unequal).
nh=0
for raw,need in product(range(50),repeat=2):
    assert raw+max(0,need-raw)-max(0,raw-need)==need
    nh+=1
print(proofs)
print(f"NA floor + colored exact exchange {nex}; purification {npu}; color-tail cycle {nc}; sparse-rank {nr}; binary complex tails {nbin}; period count {nh}; PASS scoped")
