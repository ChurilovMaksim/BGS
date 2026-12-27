#!/usr/bin/env python3
"""Finite structural checks for growing-degree critical and normalized trace law.
No simulation at physical giant N, and no Haar/genus claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import numpy as np
from itertools import product
p=41
for r in range(1,151):
    assert (2*r)*(2*r-1)<=4*r*r
    for u in (1,2,10,10**20):
        N=u*r**16+u # exact large-scale margin
        assert u*r**16<=N
        assert u*r**16<=N**8 and u*r**12<=N*N and u*r**8<=N
for n in range(2,70):
    N=p**n
    assert 2*(n//2)<=n and p**(2*(n//2))*N<=N*N
    assert 2*(n//4)<=n//2
rng=np.random.default_rng(413419)
N=3
def Weyl(a,b):
    W=np.zeros((N,N),complex);om=np.exp(2j*np.pi/N)
    for k in range(N):W[(k+a)%N,k]=om**((b*(k+a*pow(2,-1,N)))%N)
    return W
I=np.eye(N); W=Weyl(1,2)
for r in [1,2,3,4]:
    D=N**r
    def slot(w,k):
        z=np.ones((1,1))
        for i in range(r):z=np.kron(z,w if i==k else I)
        return z
    Ws=[slot(W,i) for i in range(r)]
    J=sum(Ws)
    X=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)); X/=np.linalg.norm(X)
    assert np.linalg.norm(J@J.conj().T-J.conj().T@J)<1e-10
    terms=[M@X for M in Ws]+[-X@M for M in Ws]
    assert len(terms)==2*r
    actual=np.linalg.norm(J@X-X@J)**2
    pairs=sum(2*np.vdot(terms[i],terms[j]).real for i in range(2*r) for j in range(i+1,2*r))
    assert abs(actual-(2*r+pairs))<1e-10
    for i in range(r):
      for j in range(r):
        if i==j: continue
        S=np.eye(D).reshape((N,)*(2*r))
        order=list(range(2*r));order[i],order[j]=order[j],order[i]
        S=S.transpose(order).reshape(D,D)
        assert np.linalg.norm(S@Ws[i]@S-Ws[j])<1e-10
        # The recoupling is a right multiplication; the left Weyl factor
        # passes through it unchanged. No simultaneous basis assumption.
        a=(Ws[i].conj().T@((X@S)@Ws[i]))@S
        b=Ws[i].conj().T@X@Ws[j]
        assert np.linalg.norm(a-b)<1e-10
        lhs=np.linalg.norm(Ws[i].conj().T@Ws[j],ord=2)
        assert abs(lhs-1)<1e-10
    print("General tensor differential / recoupled pairs:",r,D,
          "pair energy identity residual",abs(actual-(2*r+pairs)))

# Exact complex variance identity also for a genuinely nonconstant finite
# complex distribution, with rational arithmetic and arbitrary target.
for m in range(1,35):
    values=[(Q(int(rng.integers(-100,101)),100),Q(int(rng.integers(-100,101)),100)) for _ in range(m)]
    a,b=Q(3,13),Q(-8,23)
    ex=sum(x for x,y in values)/m;ey=sum(y for x,y in values)/m
    v=sum(x*x+y*y for x,y in values)/m
    var=sum((x-a)**2+(y-b)**2 for x,y in values)/m
    assert var==v-2*(a*ex+b*ey)+a*a+b*b
    assert var>=0
# A noncommuting positive-generator block check with fixed norms and all
# commutators retained; cubic rows are mathematical analytic bounds, not
# inferred from these toy matrices.
def pos(m):
    A=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    X=A.conj().T@A;return X/np.linalg.norm(X,ord=2)
def sem(A,t):
    v,K=np.linalg.eigh(A);return (K*np.exp(-t*v))@K.conj().T
for L in (3,7,30):
    H=[pos(5) for _ in range(L)]
    for t in (1/(20*L),1/(100*L),.5/L):
        P=np.eye(5)
        for A in H:P=P@sem(A,t)
        E=sem(sum(H),t)
        err=np.linalg.norm(P-E,ord=2)
        assert err<=3*(t*L)**2+1e-10
print("Growing-degree recoupling, exponent and exact variance controls passed.")

