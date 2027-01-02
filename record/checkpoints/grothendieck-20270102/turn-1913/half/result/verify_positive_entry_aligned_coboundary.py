import numpy as np, math, json
from pathlib import Path
r=np.random.default_rng(2436)
counts={'entry_telescope':0,'lag_alignment':0,'gap_weight':0,'exact_cubic_spectral':0,'radial_shift':0}
for n in (3,5,7,9):
 for z in range(10):
  theta=r.uniform(-math.pi,math.pi,n); U=np.diag(np.exp(1j*theta)); V,_=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n))); Q=V@np.diag(r.uniform(.1,.95,n))@V.conj().T; D=Q@U; L=r.integers(2,7); I=np.eye(n)
  Ds=[np.linalg.matrix_power(D,int(a)) for a in range(L+1)]; E=[Ds[a].conj().T@Ds[a]-Ds[a+1].conj().T@Ds[a+1] for a in range(L)]; F=[np.linalg.matrix_power(U,a)@Ds[a].conj().T@Ds[a]@np.linalg.matrix_power(U,-a) for a in range(L+1)]; S=sum(F[1:L]); C=S-U.conj().T@S@U; H=U.conj().T@F[L]@U; Et=[np.linalg.matrix_power(U,a)@E[a]@np.linalg.matrix_power(U,-a) for a in range(L)];
  assert np.linalg.norm(sum(E)-(I-Ds[-1].conj().T@Ds[-1]))<1e-10
  assert np.linalg.norm(sum(Et)-(I+C-H))<1e-10
  assert np.linalg.norm(C-(1-np.exp(1j*(theta[None,:]-theta[:,None])))*S)<1e-10
  counts['entry_telescope']+=3
  for m,k in ((1,2),(4,7),(8,3)):
   lhs=sum(np.trace(E[a]@np.linalg.matrix_power(U,int(m+b-a))@E[b]@np.linalg.matrix_power(U,int(k+a-b))) for a in range(L) for b in range(L))
   rhs=np.trace(sum(Et)@np.linalg.matrix_power(U,m)@sum(Et)@np.linalg.matrix_power(U,k))
   assert abs(lhs-rhs)<1e-9
   assert abs(np.trace(C@np.linalg.matrix_power(U,m+k)))<1e-9
   counts['lag_alignment']+=2
  s=.7; t=1.1; rr=np.exp(-s/n); z1=rr*np.exp(1j*t); den=np.abs(1-z1*np.exp(1j*theta)); gap=np.abs(1-np.exp(1j*(theta[None,:]-theta[:,None])))
  assert np.all(gap**2/(den[:,None]*den[None,:])<=16*(1/den[:,None]+1/den[None,:]))
  R=np.diag(z1*np.exp(1j*theta)/(1-z1*np.exp(1j*theta))); bd=16*L**2*np.sum(1/den)
  assert abs(np.trace(C@R@C@R))<=bd
  counts['gap_weight']+=2
  qq=.6; Mi=np.array([sum(qq*np.exp(1j*(theta[k]-theta[j]))/(1-qq*np.exp(1j*(theta[k]-theta[j]))) for k in range(n)) for j in range(n)])
  val=np.sum(np.abs(C)**2*Mi[:,None]*Mi[None,:])/n**3
  # Direct 100×100 clock contraction via vectorized spectral products.
  ms=np.arange(1,101); phase=np.exp(1j*ms[:,None]*theta[None,:]); p=phase.sum(axis=1); tt=phase.conj()@np.abs(C)**2@phase.conj().T; ww=qq**ms*p
  direct=ww@tt@ww/n**3
  assert abs(direct-val)<1e-8
  counts['exact_cubic_spectral']+=1
  for d in (1,3):
   R0=np.linalg.inv(I-z1*U); poly=sum(np.linalg.matrix_power(z1*U,j) for j in range(d)); assert np.linalg.norm(np.linalg.matrix_power(z1*U,d)@R0-R0+poly)<1e-9
   counts['radial_shift']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()))
Path(__file__).with_name('positive_entry_aligned_coboundary_finite.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
