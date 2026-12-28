#!/usr/bin/env python3
"""Finite constituent checks for the explicit subpoly growing-echo filter (not a proof of native asymptotic gap)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math
import cmath
import numpy as np
from scipy.linalg import expm

# Exact prime-power orthogonality using polynomial reduction modulo Phi_{p^n};
# no floating summation of exp is needed for these identities.
def reduced_root_sum(p, n, k):
    K=p**n; base=K//p; deg=K-base
    poly=[0]*K
    for l in range(K):
        poly[(l*k)%K]+=1
    for d in range(K-1,deg-1,-1):
        c=poly[d]
        if c:
            for i in range(p):
                poly[d-deg+i*base]-=c
    assert all(v==0 for v in poly[deg:])
    return poly[:deg]

orth=0; filters=0
for p,n in [(3,2),(3,3),(5,2),(5,3),(7,2),(41,1)]:
    K=p**n
    table={}
    for k in range(K):
        val=reduced_root_sum(p,n,k)
        assert val == ([K]+[0]*(len(val)-1) if k==0 else [0]*len(val))
        table[k]=val[0]; orth+=1
    for q in range(1,min(9,K//2+1)):
        assert 0<2*q<K
        for k in range(-2*K,2*K+1):
            value=F(table[(k+q)%K]+table[(k-q)%K],2*K)
            assert value==F(int((k+q)%K==0)+int((k-q)%K==0),2)
            assert value in (0,F(1,2)); filters+=1

# Exact scale/repetition budgets for very large integer tower samples.
# q* enters via rational surrogate a=44 so these are exact arithmetic
# models of the calibration inequalities, not floating claims about 2*pi*7.
cal=0; rec=0
for m in [2000,3000,5000]:
    K=41**m
    for e in [4,7,10,15]:
      for rem in [0,m//3,m-1]:
        n=m*e+rem; N=41**n; J=2*(n//m+1)+10; a=44; A=10_000*(J+1)
        eps=F(1,A**(8*J)); eta=F(1,K); x=2*eta  # conservative exact upper envelope eta+N^-2
        # Cancel tower powers symbolically before forming rational numbers.
        def amplitude(j):
            v=n-m*j
            return F(a**j*41**max(v,0),41**max(-v,0))
        assert amplitude(2)>eps
        assert amplitude(J)<=eps
        j=next(j for j in range(2,J+1) if amplitude(j)<=eps)
        B=amplitude(j); t=F(1,10)
        assert eps*a/K<B<=eps
        Q=(t/B+F(1,2)).numerator//(t/B+F(1,2)).denominator
        assert abs(B*Q-t)<=B/2
        assert Q <= t*K/(eps*a)+1
        assert K*(Q+1)*(2**j) <= 2*K*K*(A**(8*J))*(2**J)
        assert 200*A**(4*J)<K
        # Clear the common factor A^(4(i-1))*x before checking each of the
        # recurrence's terms.  Test the remaining exact rational budget
        # with eta*A<1 and x=2*eta.
        d=F(1,16*J); C=32
        assert A<K
        for i in range(2,J+1):
            assert C*A**(4*(i-1))*(16*J)**2 < K**i
            # Since A>=1 and A/K<1, both powers in this cleared
            # bound are <=1; this exact rational upper envelope suffices.
            lhs=C/d + F(C,2)/(d*d) + F(C,2)/(d**3)
            assert lhs <= A**4
            rec+=1
        cal+=1

# Numeric signed integer-rounded filter; compare with exact orthogonality
# projection of the Fourier coefficients (including high alias labels).
rounded=0
for K in [9,25,41,81,125]:
  q=min(7,(K-1)//2)
  for j in [2,3,6,9,12]:
    Q=K*K*100
    weights=[math.floor(Q*math.cos(2*math.pi*q*l/K)+0.5) for l in range(K)]
    for k in range(-2*K,2*K+1):
      approx=sum(w*cmath.exp(2j*math.pi*k*l/K) for l,w in enumerate(weights))/(K*Q)
      exact=0.5*(int((k+q)%K==0)+int((k-q)%K==0))
      assert abs(approx-exact)<=1/(2*Q)+2e-12
      rounded+=1

# Exact abstract Heisenberg spectator commutator: j=1 central, j>=2 identity.
# Projective all-power scalars cancel even with inverse powers.
def mul(u,v,N):
    x,y,z=u; a,b,c=v
    return ((x+a)%N,(y+b)%N,(z+c+x*b)%N)
def inv(u,N):
    x,y,z=u
    return ((-x)%N,(-y)%N,(-z+x*y)%N)
def comm(u,v,N):
    return mul(mul(mul(u,v,N),inv(u,N),N),inv(v,N),N)
rng=np.random.default_rng(3495); central=0
for N in [9,25,41,81,125]:
    for _ in range(30):
        X=tuple(int(x) for x in rng.integers(0,N,3)); Y=tuple(int(x) for x in rng.integers(0,N,3))
        C1=comm(X,Y,N); assert C1[:2]==(0,0)
        C2=comm(X,C1,N); assert C2==(0,0,0)
        C=C1; letters=4
        for j in range(2,8):
            old=letters; letters=2*letters+2
            assert letters+2==2*(old+2)
            C=comm(X,C,N); assert C==(0,0,0)
            central+=1

# Pairwise Duhamel product-vs-exponential bound, with genuinely noncommuting
# Hermitian finite fixtures, including substantial sums and negative weights.
merges=0; max_ratio=0.0
for dim in [2,3,5,7]:
    for m in [2,3,7]:
      for scale in [0.03,0.2,0.7,2.0]:
        for _ in range(4):
          H=[]
          for l in range(m):
            A=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
            H.append((A+A.conj().T)*scale/(2*dim))
          W=np.eye(dim,dtype=complex)
          for A in H: W=W@expm(1j*A)
          err=np.linalg.norm(W-expm(1j*sum(H)),2)
          bound=0.5*sum(np.linalg.norm(H[i]@H[j]-H[j]@H[i],2) for i in range(m) for j in range(i+1,m))
          assert err<=bound+2e-12
          max_ratio=max(max_ratio,err/max(bound,1e-30)); merges+=1
print(f'Exact cyclotomic orthogonality {orth}; exact two-stripe residue filters {filters}; integer-rounded filters {rounded}.')
print(f'Exact large tower calibration/repeat budgets {cal}; growing analytic-step scalar budgets {rec}; scalar spectator/word-length checks {central}.')
print(f'Noncommuting finite unitary merge bound {merges}, max error/bound {max_ratio:.8f}.')
print('PASS: narrow finite filter, exact word and scale checks; no proof by enumeration of the native analytic gap or fixed unmarked law.')
