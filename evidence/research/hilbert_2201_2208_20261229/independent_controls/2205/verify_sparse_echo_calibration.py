#!/usr/bin/env python3
if not __debug__:raise RuntimeError('run without optimization')
from fractions import Fraction as Q
from math import ceil,log,pi,cos
from cmath import exp
from collections import Counter
import json
ct=Counter()
# Sparse actual high-grid calibration checked using rational bracketing of
# 2*pi*7, and endpoint inequalities valid for every intermediate value.
lo=14*Q(103993,33102);hi=14*Q(104348,33215)
def iceil(x):return -((-x.numerator)//x.denominator)
for p in (3,41):
  for d in (4,7,10,14,20,25):
    J=2*d+10;A=5*(J+1)
    k=ceil(42*J*log(A)/log(p));K=p**k
    assert A**(40*J)<=K
    for b in (lo,hi):
      strength=lambda i:b**i * Q(K)**(d-i-1)
      j=next(i for i in range(2,J+1) if strength(i)<=Q(1,A**(8*J)))
      assert j==d
      lam0=strength(j);m=max(1,iceil(Q(1,A**(16*J))/lam0));lam=m*lam0
      assert Q(1,A**(16*J))<=lam<=Q(2,A**(8*J))
      assert 1<=m<K and Q(m,K)<=Q(1,K)+Q(1,A**(8*J))/b
      R=ceil(30*J*log(A))
      assert (Q(1,lam)+R)*(2**(j+2)+2)<A**(18*J)
      assert A**(4*J)*(Q(1,K)+Q(m,K)+Q(1,(K**d)**2))<Q(1,A**(2*J))
      assert A**(2*J)/Q(K**d)<Q(1,A**(4*J))
      ct['exact_rational_calibrations']+=1
# Exact cyclic filter against *numerically independent* finite Fourier DFT,
# including aliasing, floor/nearest on the genuine integer mesh, and several radii.
for R in (17,23,29,53,71,109):
  for K in (41**2,41**3):
    actual=[(2*l*K+R)//(2*R) for l in range(R)]
    for s in [*range(-19,20), *(v*R+j for v in (-3,-2,-1,1,2,3) for j in (-8,-7,7,8))]:
        phase=[cos(2*pi*7*l/R) for l in range(R)]
        cont=sum(phase[l]*exp(2j*pi*(s*l%R)/R) for l in range(R))/R
        real=sum(phase[l]*exp(2j*pi*(s*actual[l]%K)/K) for l in range(R))/R
        assert abs(cont-.5*(s%R in {7%R,(-7)%R}))<2e-13
        assert abs(cont-real)<=pi*abs(s)/K+1e-13
        ct['true_rounded_mesh_filter_modes']+=1
# Exact noncommutative right generator after unequal shifts. Replace i by 1
# in infinitesimal formal coefficient; the inverse derivative has opposite sign.
def B(*v):return (tuple(map(Q,v[:2])),tuple(map(Q,v[2:])))
def mm(a,b):return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2)) for j in range(2)) for i in range(2))
def inv(a):return tuple(zip(*a))
def sub(a,b):return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
for t in range(1,10):
    c=Q(1-t*t,1+t*t);s=Q(2*t,1+t*t); Q0=B(c,-s,s,c);Qi=inv(Q0)
    for l in range(1,7):
        a=Q(1-l*l,1+l*l);b=Q(2*l,1+l*l); T=B(a,-b,b,a);Ti=inv(T)
        tr=lambda x:mm(mm(T,x),Ti)
        for k in range(1,5):
            H=B(k,2-k,2-k,3*k)
            # d(TQ Q*)=T(QH)Q* -(TQ)H Q*
            F=mm(tr(Q0),Qi);Fp=sub(mm(tr(mm(Q0,H)),Qi),mm(mm(tr(Q0),H),Qi))
            R=mm(inv(F),Fp)
            assert R==mm(mm(Q0,sub(tr(H),H)),Qi)
            ct['independent_noncommuting_right_generators']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
