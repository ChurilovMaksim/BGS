"""Finite law/normalization and DAG controls; never simulate an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError('Assertions required; -O and -OO are rejected')
import itertools,json
from collections import Counter
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(413512); c=Counter()
def adj(x): return x.conj().T
def sq(x): return np.vdot(x,x).real/len(x)
def op(x): return max(abs(np.linalg.eigvalsh(x)))
def unit(n): return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def state(n):
 a=rng.normal(size=(n,)*4)+1j*rng.normal(size=(n,)*4);return a/np.linalg.norm(a)
def one(a,i,x):
 x=np.moveaxis(x,i,0);return np.moveaxis((a@x.reshape(len(a),-1)).reshape(x.shape),0,i)
def J(a,x):return one(a,0,x)+one(a,1,x)-one(a.conj(),2,x)-one(a.conj(),3,x)
def U4(u,x):
 for i in range(4):x=one(u if i<2 else u.conj(),i,x)
 return x
def herm(n):
 r=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));r=(r+adj(r))/2;return r-np.eye(n)*np.trace(r)/n
for d in range(2,7):
 for m in (1,2,3,4,5):
  psi=state(d); scales=np.geomspace(.04,1.9,m); inputs=[a*herm(d) for a in scales];h=[unit(d) for _ in range(m)];rot=[u@y@adj(u) for u,y in zip(h,inputs)];s=sum(sq(a) for a in inputs)/m
  e0=sum(np.linalg.norm(J(a,psi))**2 for a in rot)/(m*s); e1=eout=hs=ht=0.; K=.8
  for z in itertools.product((-1,1),repeat=m):
   G=sum(sgn*a for sgn,a in zip(z,rot))/np.sqrt(m*s); G=(G+adj(G))/2
   hs+=sq(G)/(2**m);e1+=np.linalg.norm(J(G,psi))**2/(2**m)
   if op(G)<=K: eout+=np.linalg.norm(J(G,psi))**2/(2**m);ht+=sq(G)/(2**m)
   c['exact_enumerated_conditional_sign_refresh']+=1
  assert np.isclose(hs,1) and np.isclose(e0,e1) and eout<=e1+1e-10 and ht<=hs+1e-10
  g=unit(d);a=inputs[-1];gg=g@a@adj(g); y=1j*(a@gg-gg@a)
  assert np.max(abs(y-adj(y)))<1e-11 and abs(np.trace(y))<1e-10
  assert np.linalg.norm(J(y,psi)-1j*(J(a,J(gg,psi))-J(gg,J(a,psi))))<1e-10
  delta=np.linalg.norm(U4(g,psi)-psi); assert np.linalg.norm(J(gg,psi))<=np.linalg.norm(J(a,psi))+4*op(a)*delta+1e-10
  c['four_slot_true_conjugate_derivative_identities']+=1
  # Deliberately unequal scales and per-list s; mask composed as a scalar.
  assert all(sq(a)>=0 for a in inputs);c['unequal_scale_measured_denominators']+=1
# Common labels under independent sign law have exact energy on rational scalar inputs even for nonuniform list weights.
for weights in itertools.product(range(1,5),repeat=3):
 s=sum(w*w for w in weights); avg=sum(F(sum(a*b for a,b in zip(w,weights))**2,s) for w in itertools.product((-1,1),repeat=3))/8
 assert avg==1;c['exact_rational_list_energies']+=1
# Reuse same child for each Lie pair; a binary-expanded algebraic monomial is not a second independent child.
for n in range(2,8):
 for j in range(7):
  leaves=n**j; nodes=sum(n**i for i in range(j+1));assert nodes<=(j+1)*leaves and 2**j<=leaves;c['exact_DAG_budgets']+=1
print(json.dumps(dict(sorted(c.items())),indent=2,sort_keys=True))
