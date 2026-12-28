"""Finite local-product, adjoint marking, coarse AW pair, and exact discounted kernel checks."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as F
import math,json
from collections import Counter
import numpy as np
rng=np.random.default_rng(202612283)
C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def op(A):return np.linalg.norm(A,2)
def herm(A):return (A+A.conj().T)/2
def unit(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    d=np.diag(r);return q*np.where(abs(d)>0,d/abs(d),1)
# Exact physical state-date mask accounting for an arbitrary chronological
# unitary permutation/phase word. Permutation fixtures, not a native
# semiclassical numerical solution. Damping occurs at arrival on forward,
# departing on inverse-adjoint; wrong-order negative test.
wrong=0
for n in (5,9,13,41):
  for L in (3,5,8,11):
    for trial in range(10):
        Ps=[rng.permutation(n) for _ in range(2*L)]
        ds=[(rng.random(n)>.25).astype(int) for _ in range(2*L)]
        phase=[np.exp(2j*np.pi*rng.integers(0,11,n)/11) for _ in range(2*L)]
        U=[]
        for p,a in zip(Ps,phase):
            W=np.zeros((n,n),complex);W[p,np.arange(n)]=a;U.append(W)
        M=[D[:,None]*W for D,W in zip(ds,U)]
        plus=np.eye(n,dtype=complex);minus=np.eye(n,dtype=complex)
        for t in range(L,2*L):plus=M[t]@plus
        for t in range(L):minus=M[t]@minus
        wrongadj=np.eye(n,dtype=complex)
        for t in range(L-1,-1,-1):wrongadj=(ds[t][:,None]*U[t].conj().T)@wrongadj
        for x in range(n):
            pos=x;alive=True
            for t in range(L,2*L):
                pos=Ps[t][pos];alive=alive and bool(ds[t][pos])
            ck(abs(np.linalg.norm(plus[:,x])-int(alive))<1e-12,'forward_arrival_mark_exact_column')
            pos=x;alive=True
            for t in range(L-1,-1,-1):
                alive=alive and bool(ds[t][pos]);pos=np.where(Ps[t]==pos)[0][0]
            ck(abs(np.linalg.norm(minus.conj().T[:,x])-int(alive))<1e-12,'backward_departure_adjoint_mark_exact_column')
            if abs(np.linalg.norm(wrongadj[:,x])-int(alive))>1e-5:wrong+=1
        x=unit(n)[:,0];y=unit(n)[:,1]
        ck(abs(np.vdot(plus.conj().T@x,minus@y)-np.vdot(x,plus@minus@y))<1e-12,'two_distinct_half_images_exact_scalar')
ck(wrong>100,'wrong_backward_mark_order_detected')
C['wrong_backward_order_witnesses']=wrong
# Exact actual finite ordinary Gaussian coherent POVM and arbitrary coarse
# products, including genuine noncommuting A_C: pair expansion uses sum A_C=I,
# not sum A_C²=I. Coarse grid finite fixture verifies the algebra.
squarefail=0
for n in (5,11,19,41):
    x=np.arange(n);g=np.exp(-np.pi*np.minimum(x,n-x)**2/n).astype(complex);g/=np.linalg.norm(g)
    A=[np.zeros((n,n),complex) for _ in range(9)]
    for p in range(n):
      for q in range(n):
        v=np.roll(g,q)*np.exp(2j*np.pi*p*x/n)
        # actual rank-one effect with partition into 3x3 nonoverlapping cells
        j=(3*p//n)*3+(3*q//n)
        A[j]+=np.outer(v,v.conj())/n
    ck(op(sum(A)-np.eye(n))<1e-11,'actual_finite_coherent_positive_partition_resolution')
    if op(sum(H@H for H in A)-np.eye(n))>.01:squarefail+=1
    for _ in range(12):
        v=unit(n)[:,0];w=unit(n)[:,1]
        l=[H@v for H in A];r=[H@w for H in A]
        ck(sum(np.linalg.norm(z)**2 for z in l)<=1+1e-12,'positive_aw_squared_profile_sum_bound')
        ck(abs(sum(np.vdot(z,t) for z in l for t in r)-np.vdot(v,w))<1e-11,'exact_all_coarse_pair_scalar_not_square_tight')
        # Bounded-degree adjacent path estimates: use a finite periodic neighbor stencil.
        pairs=[(i,j) for i in range(9) for j in range(9) if (i-j)%9 in (0,1,8)]
        lhs=sum(np.linalg.norm(l[i])*np.linalg.norm(r[j]) for i,j in pairs)
        ck(lhs<=3*math.sqrt(sum(np.linalg.norm(z)**2 for z in l)*sum(np.linalg.norm(z)**2 for z in r))+1e-12,'adjacent_pair_uniform_degree_cauchy')
ck(squarefail==4,'counterexample_square_tight_partition_false')
# Exact finite discounted complete/incomplete kernel. q is the rational
# discount inverse and contraction per complete block r, no use of floating asymptotics.
for J in range(2,12):
  for q in (F(101,100),F(21,20),F(11,10)):
    for r in (F(1,8),F(1,16),F(1,64)):
        ratio=r*q**J
        if ratio>=1:continue
        one=sum(q**i for i in range(J));bound=2*one/(1-ratio)
        for n in range(1,7*J+1):
            partial=sum(2*q**i*r**(i//J) for i in range(n))
            ck(partial<=bound,'discounted_incomplete_block_kernel_exact')
        ck(sum(2*q**i*r**(i//J) for i in range(5*J))==bound*(1-ratio**5),'discounted_exact_complete_block_geometric')
        ck(all(2*q**i*r**(i//J)<=2*q**J for i in range(6*J)),'discounted_sup_incomplete_prefix_price')
# Exact tail-transfer fixtures with a one-body vacuum and arbitrary signs
# in the two dimensional inner block. Leading and first-order returns vanish,
# and the true O(h) return product permits decay with incomplete prefactor.
for N in (10**4,10**6,10**8):
    J=math.ceil(2*math.log(N));rho=.3;eps=N**-.5;beta=.2;xi=.04;nu=xi/(2.2);chi=math.exp(-nu)
    for trial in range(12):
        T=np.eye(3,dtype=complex);M=[]
        for j in range(8*J):
            a=N**(-beta) if (j+1)%J==0 else 1.
            B=np.zeros((3,3),complex);B[0,0]=a;B[1:,1:]=rho*unit(2)
            v=unit(2)[:,0];w=unit(2)[:,1]
            B[0,1:]=eps*v;B[1:,0]=eps*w
            M.append(B);T=B@T
            ck(op(T)<=4*N**xi*chi**(j+1)+1e-12,'finite_actual_vacuum_inner_product_discount_bound')
        for d in (2,3,7,10):
            B=M[d-1][0:1,1:]
            for j in range(d-2,0,-1):B=B@M[j][1:,1:]
            B=B@M[0][1:,0:1]
            ck(op(B)<=2./N*rho**(d-2)+1e-15,'finite_connected_return_quadratic_smallness')
print(json.dumps({'proof_sha256':'f794facbcee48ec289876c7bca7c912302fab1017624b89b15c06a972ab2e708','scope':'exact date ordering, genuine finite Gaussian AW partition, discounted rational kernels and finite damped vacuum fixtures; no asymptotic inference','checks':dict(C)},sort_keys=True))
