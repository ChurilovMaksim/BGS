"""Finite tangent controls; no random surrogate is called native Heisenberg evidence."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError('Assertions required; -O and -OO are rejected')
import json
from collections import Counter
import numpy as np
rng=np.random.default_rng(413021)
ct=Counter()
def matbasis(n):
 out=[]
 for i in range(n):
  for j in range(n):
   if i!=j:
    r=np.zeros((n,n),dtype=complex); r[i,j]=np.sqrt(n); out.append(r)
 for i in range(1,n):
  a=np.zeros(n); a[:i]=1; a[i]=-i; out.append(np.diag(a)*np.sqrt(n/(i*(i+1))))
 return np.stack(out)
def gram(b,z):
 A=b@z; T=A-np.outer(A@z.conj(),z); return T.conj()@T.T
def project(n):
 r=[np.eye(n,dtype=complex)[i] for i in range(n)]
 if n==2:
  return r+[np.array([1,t],complex)/np.sqrt(2) for t in (1,-1,1j,-1j)]
 for h in range(n):
  for k in range(n):
   j=np.arange(n); r.append(np.exp((2j*np.pi/n)*(h*j*j+k*j))/np.sqrt(n))
 return r
def randU(n): return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for n in (2,3,5,7):
 b=matbasis(n); d=len(b); assert np.allclose(b.reshape(d,-1).conj()@b.reshape(d,-1).T/n,np.eye(d))
 r=project(n); gs=np.stack([gram(b,z) for z in r]); G=gs.mean(axis=0)
 assert np.allclose(G,np.eye(d)*n/(n+1),atol=2e-13); ct['full_complex_projective_2design_gram']+=1
 # Hilbert metric op bound N and exact rank N−1 for each tangent sample.
 for g in gs:
  ev=np.linalg.eigvalsh(g); assert np.all(ev[:-(n-1)]<1e-11) and np.allclose(ev[-(n-1):],n); ct['single_port_tangent_singular_profiles']+=1
 diag=gs[:n].mean(axis=0); assert sum(np.linalg.eigvalsh(diag)<1e-10)==n-1; ct['weyl_diagonal_kernel_counterexamples']+=1
 # A prescribed basis plus a single all-nonzero superposition witnesses exact optimal count at this comparison frame.
 total=gs[:n+1].sum(axis=0); assert np.linalg.eigvalsh(total).min()>1e-5; ct['minimal_N_plus_one_exact_word_comparisons']+=1
 # Deliberately nonoptimal chain requires up to 2N−1 rather than assuming one global full-support input.
 chain=list(np.eye(n,dtype=complex)); chain += [(np.eye(n)[i]+1j*np.eye(n)[i+1])/np.sqrt(2) for i in range(n-1)]; true=[gram(b,z) for z in chain]; assert np.linalg.eigvalsh(sum(true)).min()>1e-6
 for k in range(n,2*n-1):
  ss=sum(g for j,g in enumerate(true) if j!=k); assert np.linalg.eigvalsh(ss).min()<1e-10; ct['missing_chain_connector_controls']+=1
 for trial in range(24):
  C=rng.normal(size=d)+1j*rng.normal(size=d); A=np.tensordot(C,b,axes=1); z=C.conj()@G@C
  rhs=np.mean([np.vdot(A@v,A@v).real-abs(np.vdot(v,A@v))**2 for v in r]); assert np.isclose(z,rhs)
  X=(A+A.conj().T)/2; Y=(A-A.conj().T)/(2j); v=r[trial%len(r)]
  def variance(q): return np.vdot(q@v,q@v).real-abs(np.vdot(v,q@v))**2
  assert np.isclose(variance(A)-variance(X)-variance(Y),np.vdot(v,1j*(X@Y-Y@X)@v).real); ct['complex_commutator_sign_and_variance']+=1
  # Arbitrarily rotated orthogonal coordinate flags taken in groups, no phase-resolved joint readout assumed.
  u=randU(n); blocks=np.array_split(u.T,1+trial%(n-1)+1); probs=np.stack([[np.linalg.norm(bb.conj()@v)**2 for bb in blocks] for v in r]); W=probs.T@probs/len(r); p=np.array([len(c)/n for c in blocks]); assert np.allclose(W.sum(axis=1),p)
  v0=rng.normal(size=len(p))+1j*rng.normal(size=len(p)); gap=.5*(W*(abs(v0[:,None]-v0[None,:])**2)).sum(); assert np.isclose(gap,n/(n+1)*(p@(abs(v0)**2)-abs(p@v0)**2)); ct['flag_covariance_and_gap']+=1
  inds=rng.choice(len(r),size=10*n*int(np.ceil(np.log(n+1)))); sample=gs[inds].mean(axis=0); assert np.linalg.eigvalsh(sample).min()>1e-4; ct['stable_iid_sample_comparisons']+=1
print(json.dumps(dict(sorted(ct.items())),indent=2,sort_keys=True))
