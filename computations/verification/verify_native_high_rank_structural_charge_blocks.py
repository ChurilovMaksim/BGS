"""Finite arbitrary noncommuting PSD POVM rounding and exact charge covariance."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
import json,math
import numpy as np
rng=np.random.default_rng(202612281)
C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def op(x):return np.linalg.norm(x,2)
def herm(x):return (x+x.conj().T)/2
def tnorm(x):return sum(np.linalg.svd(x,compute_uv=False))
def hs(x):return np.linalg.norm(x,'fro')
def tr(x):return np.trace(x).real
def unit(n):
    q,r=np.linalg.qr(cg(n,n));v=np.diag(r);return q*np.where(abs(v)>0,v/abs(v),1)
cases=[]
# Actual exact rank-excess tetra/simplex POVM: d+1 nonorthogonal projection
# effects with eigenvalue d/(d+1). The excess persists even though e≈1/d.
for d in (2,3,7,17,31,53):
    Z=np.eye(d+1)-np.ones((d+1,d+1))/(d+1)
    lam,U=np.linalg.eigh(Z);J=U[:,lam>.5]
    M=[np.outer(row.conj(),row) for row in J]
    cases.append((d,M,True))
# Moving nonorthogonal effects obtained from compressed orthogonal
# ambient block partition with discarded mass and arbitrary widths.
for d in (3,7,13,29,53):
  for eps in (0.,.005,.03,.2,.6):
    for ncase in range(8):
        D=d+8;J=np.eye(D,d,dtype=complex)
        K,_=np.linalg.qr(J+eps*cg(D,d))
        order=rng.permutation(D)
        groups=np.array_split(order,int(rng.integers(3,10)))
        if ncase%3==0:groups=groups[:-1]
        M=[K[jj,:].conj().T@K[jj,:] for jj in groups]
        cases.append((d,M,False))
for d,M,excess_fixture in cases:
    T=sum(M);e=max(0.,1-sum(tr(x@x) for x in M)/d);de=e*d+1e-10
    ck(op(T)<=1+1e-11 and min(np.linalg.eigvalsh(T))>=-1e-11,'positive_subunital_effects')
    ck(tr(np.eye(d)-T)<=de and sum(tr(x-x@x) for x in M)<=de,'near_idempotence_and_missing_mass')
    ck(sum(tr(x@y) for i,x in enumerate(M) for j,y in enumerate(M) if i!=j)<=de,'total_noncommuting_pair_overlap')
    cols=[]
    for A in M:
        l,V=np.linalg.eigh(herm(A));cols.append(V[:,l>=.5])
    Q=[X@X.conj().T for X in cols]
    ranks=[len(X.T) for X in cols];total=sum(ranks)
    ck(abs(total-d)<=3*de and sum(tnorm(A-B) for A,B in zip(M,Q))<=2*de,'rounding_rank_excess_and_trace_cost')
    if excess_fixture:ck(total==d+1,'real_simplex_rank_excess_not_assumed_absent')
    ck(sum(tr(x@y) for i,x in enumerate(Q) for j,y in enumerate(Q) if i!=j)<=4*de,'rounded_pair_overlap')
    drop=max(0,total-d);remain=drop
    C2=[]
    for X in cols:
        remove=min(X.shape[1],remain);remain-=remove;C2.append(X[:,remove:])
    A=np.concatenate(C2,axis=1);D=A.shape[1]
    if D:
        U,s,V=np.linalg.svd(A,full_matrices=False);Z=U@V
        ck(hs(A.conj().T@A-np.eye(D))**2<=4*de,'joint_synthesis_gram_loss')
        ck(hs(Z-A)**2<=4*de and op(Z.conj().T@Z-np.eye(D))<1e-10,'joint_polar_full_isometry_kernel_safe')
        R=[];pos=0
        for X in C2:
            q=X.shape[1];Z0=Z[:,pos:pos+q];R.append(Z0@Z0.conj().T);pos+=q
    else:R=[np.zeros((d,d)) for _ in M]
    ck(D>=d-3*de and hs(sum(R)@sum(R)-sum(R))<1e-9,'orthogonal_common_projector_rank')
    ck(sum(tnorm(x-y) for x,y in zip(R,M))<=d*20*math.sqrt(e+1e-12),'aggregate_trace_norm_rank_independent')
    ck(sum(tr(A@B) for A,B in zip(R,M))>=d*(1-21*math.sqrt(e+1e-12)),'aggregate_charge_localization')
    ck(all(tr(A)<=2*tr(B)+1e-9 for A,B in zip(R,M)),'each_rounded_cell_rank_trace_cap')
# Exact torus shifted-grid pair splitting probability: in one dimension it
# is q*distance for pairs closer than one cell, including wrapping.
for q in range(3,18):
    den=q*140;ell=F(1,q)
    for x in (0,1,den-2,den//2):
      for delta in (0,1,31,79,139):
        y=(x+delta)%den
        def cell(v,s):return ((v-s)%den)//140
        separated=sum(cell(x,s)!=cell(y,s) for s in range(140))
        ck(F(separated,140)==F(delta,140),'exact_shifted_partition_separation')
# Actual bare finite native covariance (not claiming finite nonlinear
# low-label asymptotics): exact integer dual orientation under signed clocks.
L=((3,-4),(-2,3));B=((3,2),(4,3));Li=((3,4),(2,3));Bi=((3,-2),(-4,3))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def power(A,Ai,j,x):
    for _ in range(abs(j)):x=mv(A if j>=0 else Ai,x)
    return x
def e(dot):return np.exp(2j*np.pi*float(dot%1))
for N in (41,1681,68921):
    for j in range(-9,10):
        for k in ((1,0),(0,1),(3,-5),(7,4)):
            kp=power(B,Bi,j,k)
            for x in ((F(1,N),F(2,N)),(F(N-1,N),F(5,N)),(F(7,11),F(3,13))):
                xp=power(L,Li,j,x)
                ck(sum(a*b for a,b in zip(k,x))==sum(a*b for a,b in zip(kp,xp)),'actual_signed_clock_structural_charge_duality')
            # Quadratic eigenproduct invariant is proportional to the
            # exact integral form 2 k1²-k2² for this B.
            ck(2*k[0]**2-k[1]**2==2*kp[0]**2-kp[1]**2,'actual_quadratic_central_phase_invariant')
# Positive frame empirical Fejer phase identity with arbitrary high rank effects,
# using arbitrary unitary conjugate of a diagonal exact POVM.
for d in (7,19,41,73):
    X=unit(d);t=rng.integers(0,200,(d,2))/200;z=rng.integers(0,200,(d,2))/200
    R=[np.outer(X[:,i],X[:,i].conj()) for i in range(d)]
    q=5;weights=[];freq=[]
    for a in range(-q,q+1):
      for b in range(-q,q+1):
        freq.append((a,b));weights.append((q+1-abs(a))*(q+1-abs(b))/(q+1)**4)
    freq=np.array(freq);lhs=0.
    for k,w in zip(freq,weights):
        U=(X*np.exp(2j*np.pi*(t@k))[None,:])@X.conj().T
        lhs+=w*sum(tr(A)-np.real(np.exp(-2j*np.pi*np.dot(k,zz))*np.trace(A@U)) for A,zz in zip(R,z))/d
    delta=t-z;rhs=np.mean(1-np.prod(abs(np.mean(np.exp(2j*np.pi*np.arange(q+1)[:,None,None]*delta[None,:,:]),axis=0))**2,axis=1))
    ck(abs(lhs-rhs)<1e-12,'positive_deficit_fejer_transport_identity')
print(json.dumps({'proof_sha256':'2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24','scope':'PSD POVM rounding rank loss and exact linear charge orientation; finite algebra guards, not asymptotic native nonlinear test','checks':dict(C)},sort_keys=True))
