#!/usr/bin/env python3
"""Independent complex conditional-bridge identities, normalization, and phase contrasts on finite true unitary models.
This checks finite equations, not literal asymptotic operator estimates. All checks work under -OO."""
from itertools import product
from collections import Counter,defaultdict
import numpy as np,json
R=np.random.default_rng(202612281311);C=Counter();worst=0.
def ck(x,s):
 if not x:raise ArithmeticError(s)
 C[s]+=1
def model(n,kind):
 if kind==0:
  X=R.normal(size=(n,n))+1j*R.normal(size=(n,n));return np.linalg.qr(X)[0]
 j=np.arange(n);v=np.exp(2j*np.pi*np.outer(j,j)/n)/np.sqrt(n)
 return np.diag(np.exp(.27j*j*j))@v@np.diag(np.exp(.61j*j))
def pm(P,g):return np.linalg.matrix_power(P,g)
def norm(A):return float(np.max(np.abs(A)))
for n in [3,4,5,7]:
 for kind in [0,1,0]:
  U=model(n,kind);P=abs(U)**2;g=2
  while n*norm(pm(P,g)-1/n)>=.48:g+=1
  X=pm(P,g);eps=norm(n*X-1);Q=eps/(1-eps);m={};AA={};FL={}
  for a,b in product(range(n),repeat=2):
   col=U[:,a]*U[:,b].conj();row=U[a,:]*U[b,:].conj()
   m[a,b]=np.outer(X@col,row@X);AA[a,b]=np.outer(X@abs(col),abs(row)@X);FL[a,b]=sum(abs(col))*sum(abs(row))/n**2
   ck(norm(m[a,b])<2 or a==b,'bounded_local_entries')
   if a!=b:ck(np.max(abs(m[a,b])-Q**2*AA[a,b])<2e-15,'fixed_every_exterior_two_sided_dark_ratio')
   if a==b:ck(norm(m[a,b]-AA[a,b])<4e-15,'unchanged_center_gets_no_strict_gain')
  for l,k in ((0,0),(0,2),(1,3),(4,1)):
   L=pm(P,l);J=pm(P,k);tot=0;fl=0;identity=0
   # Cyclic two-center interchange. A zero-length exterior exactly identifies its endpoints.
   for a,b in product(range(n),repeat=2):
    if a!=b:
     mass=np.trace(AA[a,b]@L@AA[b,a]@J).real;sig=np.trace(m[a,b]@L@m[b,a]@J)
     ck(abs(sig)<=Q**4*mass+3e-15,'two_changed_centers_with_touching_fixed_boundary')
     tot+=mass;fl+=n*n*FL[a,b]*FL[b,a]
    identity+=np.trace(AA[a,a]@L@AA[b,b]@J).real
   ck(tot<=(1+eps)**4*fl+2e-14 and fl<=1+2e-14,'exact_one_N_reallocation_per_center')
   ck(identity+tot<=2*(1+eps)**4+1e-13,'true_absolute_identity_plus_swap_block')
   ck(abs(identity-np.trace(pm(P,4*(g+1)+l+k)))<2e-13,'seam_identity_total_true_stochastic_cycle')
  # Explicit sums over free microscopic paths, not just over precomputed signed matrices.
  if n==3 and g<=4:
   rr=[];RG=range(n)
   for a in RG:
    b=(a+1)%n
    for p,q in product(RG,repeat=2):
     left=[];right=[]
     for u in product(RG,repeat=g):
      st=(p,)+u;pr=np.prod([P[v,w] for v,w in zip(st,st[1:])]);left.append(pr*U[u[-1],a]*U[u[-1],b].conj())
      ed=u+(q,);pr=np.prod([P[v,w] for v,w in zip(ed,ed[1:])]);right.append(U[a,u[0]]*U[b,u[0]].conj()*pr)
     vals=np.outer(left,right).ravel();z=vals.sum();plus=vals[(vals*np.exp(.73j*(p+1))).real>0].sum();minus=z-plus
     ck(abs(z-m[a,b][p,q])<5e-14 and abs(abs(vals).sum()-AA[a,b][p,q])<5e-14,'brute_all_shared_halo_raw_paths')
     rr.append((a,b,p,q,plus,minus,z));worst=max(worst,float(abs(plus.imag)))
   for key in [lambda r:r[:4],lambda r:(r[0]-r[1],),lambda r:(r[2]%2,),lambda r:()]:
    dd=defaultdict(lambda:np.zeros(3,complex))
    for r in rr:dd[key(r)]+=r[4:]
    tv=sum(abs(z) for _,_,z in dd.values());totp=abs(sum(p for p,_,_ in dd.values()));mm=sum(min(abs(p),abs(q)) for p,q,_ in dd.values())
    ck(mm+tv+1e-13>=totp,'microscopic_complex_min_vs_TV_after_coarsening')
ck(worst>1e-4,'strictly_complex_projected_positive_sector_negative_control')
print(json.dumps(dict(checks=dict(C),max_exposed_imaginary_plus=worst,scope='independent finite conditional mathematical checks, not a numerically inferred asymptotic'),sort_keys=True))
