#!/usr/bin/env python3
"""Independent rank-isometry, dyadic Schur, trace moment, Choi/diamond and shared-pulse controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import itertools,math,json,random
from collections import Counter
import numpy as np
rng=np.random.default_rng(167115)
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
def rU(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(x);d=np.diag(r);return q*(d/abs(d))
def Pweyl(r,k,j):
 a=np.arange(r);W=np.zeros((r,r),complex);W[a,(a+j)%r]=np.exp(2j*np.pi*k*a/r);return W
def tr(x):return np.trace(x)
def hs(x):return np.linalg.norm(x)
# Partial isometries with P,Q in unrelated bases, non-orthogonality allowed and even r allowed.
for n in (2,3,5,7,9):
 W=rU(n)
 for r in range(1,n+1):
  for s in range(1,r+1):
   U=rU(n)[:,:r];V=rU(n)[:,:s];P=U@U.conj().T;Q=V@V.conj().T;J=U[:,:s]@V.conj().T
   val=0.
   for a,b in itertools.product(range(r),repeat=2):
    E=U@Pweyl(r,a,b)@U.conj().T;M=J.conj().T@E
    ck(abs(np.linalg.norm(M,2)-1)<3e-13 and abs(hs(M)**2-s)<3e-13,'all_rank_partial_isometry_op_and_HS_normalization')
    val+=abs(tr(M@W))**2/r**2
   truth=hs(P@W@Q)**2/r
   ck(abs(val-truth)<5e-13,'rank_r_complete_Weyl_parseval_projection_test')
   ck(abs(r*val-tr(P@W@Q@W.conj().T).real)<8e-13 and -1e-12<=r*val<=min(r,s)+1e-12,'true_projection_trace_and_CP_cap')

# Verify every dyadic rank-weight step, including tiny eps and a very short last block.
maxratio=0.
for n in (1,2,3,5,9,16,17,31,32,33,111,1029,10**5+1):
 for flavor in (0,1,2):
  x=np.arange(1,n+1,dtype=float)
  v=x**(-.35) if flavor==0 else np.exp(-x/.63) if flavor==1 else np.sort(rng.random(n))[::-1]
  L=int(math.floor(math.log2(n)));idx=2**np.arange(L+1);weights=np.sqrt(idx)*v[idx-1]
  ck(np.dot(weights,weights)<=3*np.dot(v,v)+1e-10,'index_dyadic_previous_block_HS_budget')
  for eps in (1.,.6,1e-2,1e-8,1e-40,1e-100):
   d=abs(np.arange(L+1)[:,None]-np.arange(L+1));K=np.minimum(2.**(-d/2),eps*2.**(d/2))
   ratio=K.sum(axis=1).max()/math.sqrt(eps);maxratio=max(maxratio,ratio)
   ck(ratio<10,'dimension_free_min_kernel_Schur_constant')
   ck(weights@K@weights<=10*math.sqrt(eps)*np.dot(weights,weights)+1e-8,'dyadic_scalar_two_shore_contraction')
for r in (1,2,4,8,16,32):
 for s in (1,2,4,8,16):
  for a in range(r+1):
   for b in range(s+1):
    eps=F(1,7)
    cap=lambda i,j:min(min(i,j),eps*max(i,j))
    ck(cap(a,b)<=cap(r,s),'layer_cake_smaller_projection_rank_monotonicity')

# Independent exact enumeration of centered noncommutative matrix words. A_j are
# integer symmetric matrices, scalar multipliers independently take 2 and −1 with
# probabilities 1/3 and 2/3. Their singleton expectation really is zero as a matrix.
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def plus(X,Y):return tuple(a+b for a,b in zip(X,Y))
def mul(a,X):return tuple(a*x for x in X)
I=(1,0,0,1)
rr=random.Random(13790)
for p,s in ((1,2),(1,4),(2,4),(2,5),(3,6)):
 A=[(rr.randrange(-2,3),rr.randrange(-2,3),0,rr.randrange(-2,3)) for _ in range(s)]
 A=[(a,b,b,d) for a,b,_,d in A]
 moments=[(F(2)**k+2*F(-1)**k)/3 for k in range(2*p+1)]
 exact=(F(0),)*4;words=0;single=0
 for word in itertools.product(range(s),repeat=2*p):
  c=Counter(word);P=I;f=F(1)
  for j in word:P=mm(P,A[j])
  for k in c.values():f*=moments[k]
  if 1 in c.values(): 
   ck(f==0,'singleton_expectation_in_noncommutative_order_exact_zero');single+=1
  else:
   words+=1;exact=plus(exact,mul(f,P))
 ck(words<=sum(math.comb(s,t)*t**(2*p) for t in range(1,p+1))<=(p+1)*math.comb(s,p)*p**(2*p),'exact_trace_moment_word_count_upper')
 independent=(F(0),)*4
 for b in itertools.product((2,-1),repeat=s):
  S=(0,)*4
  for x,M in zip(b,A):S=plus(S,mul(x,M))
  P=I
  for _ in range(2*p):P=mm(P,S)
  prob=F(2**b.count(-1),3**s)
  independent=plus(independent,mul(prob,P))
 ck(independent==exact,'direct_independent_matrix_sum_power_equals_surviving_words')
ck(64*math.e/2000<math.exp(-2),'explicit_logarithmic_sample_exponent_margin')

# Actual finite Weyl distributions with uniformly bounded discrepancy eps satisfy (4)
# directly by Parseval. The following independently builds complete superoperators
# and Choi matrices and tests their ranks/normalizations on arbitrary large ancillary size.
def vec(M):return M.reshape(-1,order='F')
def Super(W):return np.kron(W.conj(),W)
def ch(W):v=vec(W);return np.outer(v,v.conj())
def op(M):return np.linalg.norm(M,2)
for n in (2,3,5,7):
 V=[Pweyl(n,a,b) for a,b in itertools.product(range(n),repeat=2)]
 for eps in (.07,.4,.7):
  p=rng.random(n*n);p-=p.mean();p/=np.max(abs(p));p=(1+eps*p)/n**2
  ck(abs(p.sum()-1)<1e-13 and np.max(abs(p*n*n-1))<=eps+1e-13,'literal_finite_covariance_tolerance_by_complete_Weyl_distribution')
  Phi=sum(w*Super(W) for w,W in zip(p,V));Ch=sum(w*ch(W) for w,W in zip(p,V))
  I=np.eye(n);iv=vec(I);Pi=np.outer(iv,iv.conj())/n;E=Phi-Pi;C=Ch-np.eye(n*n)/n
  rho=op(E)
  ck(abs(hs(E)-hs(C))<1e-12 and op(C)<=n*rho+1e-12,'Choi_superoperator_realignment_Frobenius_and_norm')
  # Large ref spaces with different left and right Schmidt supports, and non-Hermitian rank-one input.
  a=n+3;V1=rU(a)[:,:n];V2=rU(a)[:,:n];alpha=rng.random(n);alpha/=np.linalg.norm(alpha);beta=rng.random(n);beta/=np.linalg.norm(beta)
  u=sum(alpha[k]*np.kron(np.eye(n)[:,k],V1[:,k]) for k in range(n));v=sum(beta[k]*np.kron(np.eye(n)[:,k],V2[:,k]) for k in range(n));x=np.outer(u,v.conj());J=np.eye(a)
  out=sum(w*np.kron(W,J)@x@np.kron(W.conj().T,J) for w,W in zip(p,V))
  reduced=np.trace(x.reshape(n,a,n,a),axis1=0,axis2=2)
  out-=np.kron(I/n,reduced)
  sing=np.linalg.svd(out,compute_uv=False)
  ck((sing>1e-11).sum()<=n*n and sing.sum()<=n*rho+1e-11,'two_sided_Schmidt_support_diamond_rank_and_trace_norm')

# Exactly enumerate all products from a two-point finite ensemble; interleave independently
# chosen fixed matrices, then compare same-pulse echo with composition of the actual channels.
for n in (2,3,5):
 Vs=[rU(n) for _ in range(3)];p=np.array([.2,.3,.5]);F0=sum(w*Super(W) for w,W in zip(p,Vs));U=rU(n);I=np.eye(n)
 Pi=np.outer(vec(I),vec(I).conj())/n;rho=op(F0-Pi)
 for k in (1,2,3,4):
  fixed=[rU(n) for _ in range(k)]
  prods=[]
  for word in itertools.product(range(3),repeat=k):
   W=I.copy();q=1.
   for j,l in enumerate(word):W=fixed[j]@Vs[l]@W;q*=p[l]
   prods.append((q,W))
  S=sum(q*Super(W) for q,W in prods);Z=np.eye(n*n,dtype=complex)
  for G in fixed:Z=Super(G)@F0@Z
  ck(op(S-Z)<2e-12 and op(S-Pi)<=rho**k+2e-12,'all_independent_interleaved_products_channel_contraction')
  for m in (-3,-1,0,1,2,7):
   z=np.linalg.matrix_power(U,m)
   left=sum(q*tr(W.conj().T@z@W@z.conj().T)/n for q,W in prods)
   right=np.vdot(vec(z.conj().T),S@vec(z.conj().T))/n
   ck(abs(left-right)<2e-12 and abs(left-abs(tr(z)/n)**2)<=rho**k+2e-12,'complete_same_pulse_signed_echo_for_both_clock_directions')
print(json.dumps({'source_sha256':'d77a9a9c1063892580ca8617be4d5bf9a48b6b7a910a22d60e172acd16b2e921','checks':dict(sorted(counts.items())),'max_finite_dyadic_kernel_over_sqrt_eps':maxratio,'scope':'Independent exact and numerical finite checks of universal algebraic lifting, true finite Weyl controls and actual same-pulse product identities; no numeric extrapolation for the literal fixed pin.'},sort_keys=True))
