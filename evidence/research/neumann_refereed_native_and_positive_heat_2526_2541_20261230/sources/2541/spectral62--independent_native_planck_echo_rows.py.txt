"""Independent finite tests for common-baseline cancellation and per-row spectral readout."""
import json, math
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
C=Counter();E=Counter()
def ok(k,v):
    if not v:raise RuntimeError(k)
    C[k]+=1
def near(k,A,B):
    e=float(np.max(np.abs(A-B)))
    E[k]=max(E[k],e);ok(k,e<4e-11)
def power(A,n):return np.linalg.matrix_power(A,n)
def lamV(M):
    from scipy.linalg import schur
    W,Z=schur(M,output='complex')
    return np.diag(W),Z
rng=np.random.default_rng(815994)
for n in [3,5,7,9]:
  Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(Z)[0]
  H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2
  for t,h in [(0,.13),(.67,.19),(-.49,-.23)]:
    A=expm(1j*(t+h)*H)@U;B=expm(1j*t*H)@U
    la,va=lamV(A);lb,vb=lamV(B);over=abs(vb.conj().T@va)**2
    for m in [1,2,4,5]:
      L=4;D=power(A,m)@power(B,-m);schedules=[];Ws=[];neutral=np.eye(n,dtype=complex)
      for j in range(m+L):
        V=power(U,j);Hj=V@H@V.conj().T;neutral=neutral@expm(1j*t*Hj)
      for d in range(L):
        T=np.eye(n,dtype=complex)
        for j in range(m+L):
          V=power(U,j);T=T@expm(1j*(t+h*(d<=j<d+m))*(V@H@V.conj().T))
        W=power(B,d)@D@power(B,-d);schedules.append(T);Ws.append(W)
        near('full_ordered_schedule',W,T@neutral.conj().T)
        near('fixed_row_any_slide',np.diag(vb.conj().T@W@vb),np.sum(over*(la[None,:]/lb[:,None])**m,axis=1))
      for d in range(L):
        for e in range(L):
          near('common_factor_before_integral',Ws[d]@Ws[e].conj().T,schedules[d]@schedules[e].conj().T)
          near('cyclic_reverse_trace',np.trace(Ws[d].conj().T@Ws[e]),np.trace(schedules[e]@schedules[d].conj().T))
      for k in [-3,-1,0,2]:
        near('joint_signed_moments',np.trace(power(B,k)@power(A,m)),np.sum(over*lb[:,None]**k*la[None,:]**m))
      Z=sum(Ws)/L-.73**m*np.eye(n);diag=np.diag(vb.conj().T@Z@vb)
      for j in range(n):
        arcs=np.cos(np.angle(lb)-j)>-.351
        ok('arbitrary_arc_row_Bessel',np.sum(abs(diag[arcs])**2)<=np.linalg.norm(Z@vb[:,arcs],'fro')**2+1e-12)
# Exact combinatorics in the geometric covariance estimate.
for L in range(2,22):
  for m in range(1,L+1):
    for rr in [F(1,2),F(4,5),F(12,13)]:
      exact=sum(rr**(2*min(m,abs(d-e)))-rr**(2*m) for d in range(L) for e in range(L))
      st=L*(1-rr**(2*m))+2*sum((L-k)*(rr**(2*k)-rr**(2*m)) for k in range(1,m))
      ok('exact_sliding_difference_counts',exact==st and 0<=exact<=2*L/(1-rr*rr))
# Fejer group diagonal for unmerged repeated levels; dropping true grouping would fail maximal evidence.
for L in [3,5,9,13]:
  for n in [5,7,10,14]:
    pos=rng.integers(0,4,n);w=rng.random(n);w/=sum(w)
    dif=(pos[:,None]-pos[None,:])*2*math.pi/7
    f=abs(sum(np.exp(1j*k*dif) for k in range(L))/L)**2
    actual=sum(sum(w[pos==q])**2 for q in set(pos))
    ok('grouped_Fejer_positive',actual<=w@f@w+1e-12 and actual+1e-12>=sum(w*w))
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(sorted(E.items()))},sort_keys=True,indent=2))
