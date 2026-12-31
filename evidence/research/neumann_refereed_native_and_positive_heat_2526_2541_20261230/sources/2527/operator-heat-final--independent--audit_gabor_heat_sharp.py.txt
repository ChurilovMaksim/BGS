"""Independent finite controls for conditional endpoint Bernoulli compression (no project imports)."""
from itertools import product
from pathlib import Path
import numpy as np
import json
rng=np.random.default_rng(74409047)
def nrm(A): return np.linalg.norm(A,2)
def unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); q,r=np.linalg.qr(z); return q@(np.diag(np.diag(r)/np.abs(np.diag(r))))
cnt=dict(complete_words=0,physical_expectations=0,unconditioned_endpoint_means=0,good_conditioning_wrong=0,
         good_gap_telescopes=0,complete_error_splits=0,defect_orbit_checks=0)
err=dict(physical=0.,endpoint=0.,defect_ratio=0.,good_marginal_gap=0.)
for L,h in [(6,2),(8,2),(9,3),(12,3)]:
 for p in [.13,.42,.71]:
  for n in [3,5]:
   Q=unit(n); V=np.diag(np.r_[rng.uniform(.1,.95,size=n-1),0.]); H=np.diag(np.r_[np.ones(n-1),0.])
   S=H@Q@H; D=(1-p)*np.eye(n)+p*V; M=H@D@Q@H
   I=np.eye(n); Z=np.zeros((n,n),dtype=complex); Qs=[np.linalg.matrix_power(Q,k) for k in range(L+1)]
   Ss=[np.linalg.matrix_power(S,k) for k in range(L+1)]; Ms=[np.linalg.matrix_power(M,k) for k in range(L+1)]
   def word(ix, hard):
    if not ix: return Qs[L]
    v=V@Qs[ix[0]+1]
    for i,j in zip(ix,ix[1:]): v=V@(Ss[j-i] if hard else Qs[j-i])@v
    return Qs[L-1-ix[-1]]@v
   physical=Z.copy(); aux=Z.copy(); aux_good=Z.copy(); calc=Z.copy(); good_mass=0;bad=0; direct_good_max=0.
   for ix in product([0,1],repeat=L):
    idx=[j for j in range(L) if ix[j]]; w=p**len(idx)*(1-p)**(L-len(idx)); cnt['complete_words']+=1
    phys=word(idx,False); physical+=w*phys
    good=all(any(ix[t:t+h]) for t in range(0,L,h))
    included=bool(idx) and idx[0]<h and idx[-1]>=L-h
    if not good: bad+=w
    if not included: continue
    a=word(idx,True); aux+=w*a
    if good:
     assert idx[0]<h and idx[-1]>=L-h and max(np.diff(idx),default=0)<=2*h
     maxcf=sum(nrm((Qs[j-i]-Ss[j-i])@V) for i,j in zip(idx,idx[1:]))
     assert nrm(phys-a) < maxcf+2e-12
     direct_good_max=max(direct_good_max,nrm(phys-a));cnt['good_gap_telescopes']+=1
     aux_good+=w*a;good_mass+=w
   totalend=0
   for i in range(h):
    for j in range(L-h,L):
     wt=p*p*(1-p)**(i+L-1-j); totalend+=wt
     calc+=wt*Qs[L-1-j]@V@S@Ms[j-i-1]@H@V@Qs[i+1]
   err['physical']=max(err['physical'],nrm(physical-np.linalg.matrix_power(D@Q,L)))
   err['endpoint']=max(err['endpoint'],nrm(aux-calc))
   assert err['physical']<3e-12 and err['endpoint']<3e-12
   assert abs(totalend-(1-(1-p)**h)**2)<1e-12 and bad<=L/h*(1-p)**h+2e-12 and nrm(physical-calc)<=direct_good_max+2*bad+3e-12
   wrong=nrm(aux_good/good_mass-calc/totalend)
   err['good_marginal_gap']=max(err['good_marginal_gap'],float(wrong));cnt['good_conditioning_wrong']+=int(wrong>1e-10)
   cnt['unconditioned_endpoint_means']+=1;cnt['physical_expectations']+=1;cnt['complete_error_splits']+=1
for d in [3,4,8]:
 for s in [.000001,.07,.45,.99]:
  Q=unit(d);g=rng.uniform(0.,.61,size=d);D=np.diag(np.exp(-s*g));T=D@Q
  for L in [1,3,7,17,35]:
   v=(rng.normal(size=d)+1j*rng.normal(size=d));v/=np.linalg.norm(v); u=v.copy();x=v.copy(); el=0.; dist_lo=0
   for j in range(L):
    psi=Q@u;x=Q@x;dist_lo=max(dist_lo,np.linalg.norm(psi-x)); el+=np.sum((1-np.diag(D)**2)*abs(psi)**2);u=D@psi;cnt['defect_orbit_checks']+=1
   assert abs(el-(1-np.linalg.norm(u)**2))<2e-13
   rat=dist_lo/np.sqrt(s*L*el)
   err['defect_ratio']=max(err['defect_ratio'],float(rat))
   assert rat<1.
out={'status':'pass','counts':cnt,'max_errors_or_adverse_effect':err,
     'scope':'independent finite tests of proof algebra; no finite control is a fixed-tau limit or proof of native spectral input'}
print(json.dumps(out,indent=2))
