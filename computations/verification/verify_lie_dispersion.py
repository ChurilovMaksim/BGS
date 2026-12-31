"""Finite controls for random signs/source and ratio of covariance; not physical asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError('Assertions required; -O and -OO are rejected')
import itertools
import json
from collections import Counter
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(411711)
ct=Counter()
def adj(a): return a.conj().T
def sq(a): return np.vdot(a,a).real/len(a)
def op(a): return float(np.max(np.abs(np.linalg.eigvalsh(a))))
def herm(a): return (a+adj(a))/2
def haar(n): return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def tr(a): return np.trace(a).real/len(a)
def comm(a,b): return a@b-b@a
def weyl(n):
 return [np.roll(np.diag(np.exp(2j*np.pi*p*np.arange(n)/n)),q,axis=0) for p,q in itertools.product(range(n),repeat=2)]
for d in range(2,9):
 g=weyl(d)
 specs=[np.arange(d)-(d-1)/2, np.r_[d-1,np.full(d-1,-1)], np.r_[1.,-1.,np.zeros(d-2)],rng.normal(size=d)]
 for mode,a in enumerate(specs):
  a=a-a.mean(); u=haar(d); A=(u*a)@adj(u); t=sq(A); L=np.abs(a).mean(); M=max(abs(a)); n=int(np.ceil(M*M/t-1.e-10))
  assert 1<=n<=d
  hs=np.stack([h@A@adj(h) for h in g]); B=sum(x@x for x in hs)/len(g); assert np.allclose(B,np.eye(d)*t)
  Gram=(hs.reshape(len(g),-1).conj()@hs.reshape(len(g),-1).T/d).real
  purity=(Gram**2).mean(); eff=t*t/purity; covmax=np.linalg.eigvalsh(Gram).max()/len(g)
  assert eff>=t/L**2-1.e-10 and covmax<=L*L+1.e-10; ct['exact_discrete_design_covariances']+=1
  # Analytically averaged fourth moment for all n,d; independent alternating trace can be signed.
  alt=sum(tr(i@j@i@j) for i in hs for j in hs)/len(g)**2
  fourth=(n*tr(A@A@A@A)+n*(n-1)*(2*tr(B@B)+alt))/(n*n*t*t)
  assert 1.-1.e-10<=fourth<=4+1.e-10 and abs(alt)<=tr(B@B)+1.e-10; ct['fourth_moments_full_broad_law']+=1
  # Exhaust signs fixed exact draws; compare quartic trace to one all-same plus three pairings.
  for trial in range(3):
   X=hs[rng.integers(len(hs),size=n)]; uu,vv=haar(d),haar(d)
   left=[adj(uu)@z@uu for z in X]; right=[adj(vv)@z@vv for z in X]
   V=np.array([[comm(z,f) for f in right] for z in left])
   direct=0.; com0=0.; counted=0
   for signs in itertools.product((-1,1),repeat=n):
    zz=np.array(signs); S=np.tensordot(zz,X,axes=1)/np.sqrt(n*t)
    rhs=np.einsum('i,j,ijab->ab',zz,zz,V)/(n*t)
    assert np.allclose(rhs,comm(adj(uu)@S@uu,adj(vv)@S@vv),atol=2e-12)
    direct+=tr(S@S@S@S)/(2**n); com0+=sq(rhs)/(2**n); counted+=1
    ct['explicit_sign_realizations']+=1
   fourth0=sum(tr(z@z@z@z) for z in X)
   for i in range(n):
    for j in range(n):
     if i!=j:
      z,f=X[i],X[j]; fourth0+=2*tr(z@z@f@f)+tr(z@f@z@f)
   assert abs(direct-fourth0/(n*n*t*t))<2e-11
   # 3 non-disjoint pairings minus two all-equal copies, exact conditional sign expectation.
   paired=sum(np.vdot(V[i,i],V[j,j]).real/d +np.vdot(V[i,j],V[i,j]).real/d +np.vdot(V[i,j],V[j,i]).real/d for i,j in itertools.product(range(n),repeat=2))-2*sum(sq(V[i,i]) for i in range(n))
   assert abs(com0-paired/(n*n*t*t))<2e-11; ct['double_paired_commutator_equalities']+=1
  # One-center laws and the explicitly mixed coupler. With n=2 enumerate every broad draw pair.
  if d<=5:
   uu,vv=haar(d),haar(d); q0=[adj(uu)@z@uu for z in hs]; q1=[adj(vv)@z@vv for z in hs]
   K=np.stack([[comm(x,y) for y in q1] for x in q0]); c0=np.mean([sq(K[i,i]) for i in range(len(hs))]); c1=np.mean([sq(z) for row in K for z in row]); total=0
   for i,j in itertools.product(range(len(hs)),repeat=2):
    total+=np.mean([sq(K[i,i]+K[j,j]+sign*(K[i,j]+K[j,i])) for sign in (-1,1)])/(4*t*t*len(hs)**2)
   assert total<=6*(c0+c1)/(2*t*t)+1e-10; ct['fully_enumerated_true_half_mixture_bounds']+=1
# Exact rational trace-ratio sharpness for N=qk: centered block indicators, n_{τ}=q−1.
for q in range(2,75):
 x=[Fraction(1,1)-Fraction(1,q)]+[-Fraction(1,q)]*(q-1)
 t=sum(y*y for y in x)/q; L=sum(abs(y) for y in x)/q
 c0=Fraction(q-1,q*q); c1=-Fraction(1,q*q); rank=t*t/(c0*c0/q+(q-1)*c1*c1/q)
 assert rank==q-1 and t/L**2==Fraction(q*q,4*(q-1)); ct['exact_rational_trace_ratio_sharpness']+=1
# A Weyl one-design alone is not the native universal Lie theorem.
for d in range(2,9):
 A=np.diag(np.arange(d)-(d-1)/2); t=sq(A)
 assert max(sq(comm(A,h@A@adj(h))) for h in weyl(d))<1e-22 and t>0
 ct['one_design_only_counterexamples']+=1
print(json.dumps(dict(sorted(ct.items())),indent=2,sort_keys=True))
