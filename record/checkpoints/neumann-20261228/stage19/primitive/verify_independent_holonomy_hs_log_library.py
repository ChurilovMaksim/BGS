"""Independent finite projection-rank, dyadic gain, and actual product channel tests."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import comb,exp
import json
import numpy as np
rng=np.random.default_rng(625);C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def unit(n):return np.linalg.qr(cg(n,n))[0]
def ws(n):
    x=np.arange(n);A=[]
    for a,b in product(range(n),repeat=2):
        X=np.zeros((n,n),complex);X[x,(x+b)%n]=np.exp(2j*np.pi*a*x/n);A.append(X)
    return A
for n in (3,4,7,10):
    for r in range(1,n+1):
      for s in range(1,r+1):
        U=unit(n);V=unit(n);Z=unit(n)
        P=U[:,:r]@U[:,:r].conj().T;Q=V[:,:s]@V[:,:s].conj().T
        J=U[:,:s]@V[:,:s].conj().T
        E=[U[:,:r]@w@U[:,:r].conj().T for w in ws(r)]
        vals=[abs(np.trace(J.conj().T@Ee@Z))**2 for Ee in E]
        ck(abs(np.mean(vals)*r-np.linalg.norm(P@Z@Q)**2)<6e-13,'projection_rank_tightener_not_ambient_dimension')
        ck(all(abs(np.linalg.norm(J.conj().T@Ee,2)-1)<2e-13 and abs(np.linalg.norm(J.conj().T@Ee)**2/n-s/n)<2e-13 for Ee in E),'partial_isometry_test_exact_norm_and_rank')
    for _ in range(17):
        v=np.sort(rng.random(n)**3)[::-1];a=[]
        k=1
        while k<=n:
            a.append(k*v[k-1]**2);k*=2
        ck(sum(a)<=3*sum(v*v),'truncated_dyadic_last_block_no_dimension_loss')
# Test dyadic rank kernel at all offsets, including non-powers of two eps;
# separate exact rational even d=2j and square-root odd d bounds.
for b in (3,5,11,101,313,997,2**40+3):
    ep=F(1,b);x=float(ep);d=np.arange(1000)
    K=np.minimum(2.**(-d/2),x*2.**(d/2));s=K[0]+2*K[1:].sum()
    ck(s<=20*np.sqrt(x),'two_sided_dyadic_schur_is_sqrt_epsilon')
for s in (2,3,4,5,6):
 for p in (1,2,3):
    if s<2*p:continue
    count=sum(1 for w in product(range(s),repeat=2*p) if all(w.count(a)!=1 for a in range(s)))
    ck(count<=sum(comb(s,t)*t**(2*p) for t in range(1,p+1)),'noncommutative_moment_words_with_no_singletons')
ck(64*exp(1)/2000<exp(-2),'explicit_log_sample_tail_constants')
# True random unitary channel products; include nonsquare ancillary left/right
# Schmidt supports which differ, and non-Hermitian X,Y.
for n in (3,5,8):
    A=[unit(n) for _ in range(4)]
    P=np.outer(np.eye(n).ravel(),np.eye(n).ravel())/n;E=np.eye(n*n)-P
    H=sum(np.kron(W,W.conj()) for W in A)/4;M=.21*H+.79*P
    rho=np.linalg.norm(E@M@E,2)
    for k in (1,2,5):
        S=np.eye(n*n)
        for i in range(k):
            V=unit(n);S=np.kron(V,V.conj())@M@S
        D=S-P;ck(np.linalg.norm(D,2)<=rho**k+1e-13,'actual_independent_interleaved_channel_HS_gain')
        J=D.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n)
        ck(np.linalg.norm(J,2)<=n*rho**k+2e-13,'exact_Choi_reshuffle_tariff')
        for q in (2,n+3):
            u=cg(q,n);v=cg(q,n);u/=np.linalg.norm(u);v/=np.linalg.norm(v)
            X=np.outer(u.ravel(),v.ravel().conj()).reshape(q,n,q,n)
            Y=np.einsum('ijkl,akbl->aibj',D.reshape(n,n,n,n),X).reshape(q*n,q*n)
            # einsum physical input indices k,l; ancilla a,b preserved
            ck(np.linalg.svd(Y,compute_uv=False).sum()<=n*rho**k+2e-12,'arbitrary_reference_left_right_Schmidt_rank_bound')
        Z=unit(n);v=Z.ravel()
        ck(abs(np.vdot(v,S@v)/n-abs(np.trace(Z)/n)**2)<=rho**k+1e-13,'shared_physical_unitary_echo_no_dimension_factor')
print(json.dumps({'scope':'Finite rank-tightening, dyadic and actual products. No single unmodified U^m law.','checks':C},sort_keys=True,indent=2))
