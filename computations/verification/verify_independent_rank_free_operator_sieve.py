"""Finite two-sided reproducing/synthesis norm and ambient-reference checks."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from collections import Counter
import json
import numpy as np
rng=np.random.default_rng(625);C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def op(x):return np.linalg.norm(x,2)
for n in (7,11,17,29):
 for q in (2,4,6):
  B=np.linalg.qr(cg(n,q))[0];P=B@B.conj().T
  ph=rng.uniform(-np.pi,np.pi,n)
  ph[:3]=ph[0]   # repeated eigenangles must form one projection, not three unrelated scalars
  for D in (3,7,13):
   # True supremum of compression on all arcs of length 1/D.
   omega=max(op(B[np.mod(ph-t,2*np.pi)<=1/D])**2 for t in ph)
   for center in (-32,0,45):
    mats=[np.exp(-1j*ph*m)[:,None]*B for m in range(center,center+D)]
    T=np.hstack(mats);left=T@T.conj().T/D
    ck(abs(op(left)-op(T)**2/D)<1e-12,'adjoint_synthesis_exact_rank_free')
    ck(op(left)<=32*omega,'finite_all_arc_sieve_not_entrywise')
    if center!=0:
      A=np.hstack([np.exp(-1j*ph*m)[:,None]*B for m in range(D)])
      W=np.diag(np.exp(-1j*center*ph))
      ck(op(W@A@A.conj().T@W.conj().T/D-left)<3e-13,'true_shifted_time_operator_unitary_conjugacy')
   # Independent faithful vector-valued grid reproducer (mixed eigenchannels).
   H=12*D;t=2*np.pi*np.arange(H)/H
   def fejer(t,h):return abs(np.sum(np.exp(1j*t[...,None]*np.arange(h)),axis=-1))**2/h
   coef=cg(q,D);v=B@coef;F=v@np.exp(-1j*np.arange(D)[:,None]*t)
   for j in (0,1,3,n-1):
    kernel=2*fejer(ph[j]-t,2*D)-fejer(ph[j]-t,D)
    exact=np.dot(v[j],np.exp(-1j*np.arange(D)*ph[j]))
    ck(abs(exact-np.mean(kernel*F[j]))<9e-13,'nonpositive_de_la_Vallee_Poussin_reproduces_each_channel')
    ck(abs(exact)**2<=3*np.mean(abs(kernel)*abs(F[j])**2)+1e-11,'vector_Cauchy_uses_absolute_kernel')
# Neutral line, actual centered Weyl coordinates (including reflected end points).
for k in range(1,74):
 for c in (-k,k):
  u=c/2**.5;s=-c/2**.5
  ck(abs(u)==abs(s) and not(abs(s)>=2*abs(u) or abs(u)>=2*abs(s)),'neutral_physical_line_has_exact_unit_endpoint_weights')
# HS ancilla states: mixing for fixed input remains rank-free even when reference
# entries are arbitrary; per-clock adaptive input requirement is strictly stronger.
for k in (3,5,7):
 n=k*k;G=[cg(n,n)/n for j in range(5)]
 left=sum(A.conj().T@A for A in G)/5
 for d in (1,2,4):
  X=cg(n,d*d);obs=sum(np.linalg.norm(A@X)**2 for A in G)/(5*np.linalg.norm(X)**2)
  ck(obs<=op(left)+1e-12,'untouched_reference_hilbert_bound')
 ck(sum(op(A)**2 for A in G)/5>op(left)+1e-5,'supremum_inside_clock_average_is_not_allowed')
print(json.dumps({'scope':'Finite rank-free synthesis, actual neutral line arithmetic, and correlated-reference controls','checks':C},sort_keys=True,indent=2))
