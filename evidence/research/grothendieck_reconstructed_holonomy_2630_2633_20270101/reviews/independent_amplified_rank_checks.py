"""Small exact-block Weyl controls and rational asymptotic budgets; no unmeasured BGS approximation."""
import itertools as it,json,math
from fractions import Fraction as Q
import numpy as np
if not __debug__: raise RuntimeError("verified replay needs assertions")
rng=np.random.default_rng(550012)
swap=mag=diam=shifts=0;worst=0.;wc=0.
for n in (3,5,7):
 L=list(it.product(range(n),repeat=2));ids={v:i for i,v in enumerate(L)};N=n*n;ph=np.exp(2j*np.pi/n)
 W=[]
 for a,b in L:
  d=np.zeros((n,n),complex)
  for j in range(n):d[j,(j+b)%n]=ph**((a*(j+(b*pow(2,-1,n))%n))%n)
  W.append(d)
 W=np.array(W);adj=W.transpose(0,2,1).conj()
 F=np.array([[ph**((c[1]*a[0]-c[0]*a[1])%n)/n for c in L] for a in L])
 for i in range(N):
  calc=np.trace(adj[i]@W@W[i]@adj,axis1=1,axis2=2)/n**2
  err=np.max(abs(calc-F[i]));worst=max(worst,float(err));assert err<2e-13;swap+=N
 for k in range(3):
  rr=np.random.default_rng(1000+n*8+k);H,R=np.linalg.qr(rr.normal(size=(n,n))+1j*rr.normal(size=(n,n)))
  q=np.einsum('uij,vij->uv',W.conj(),H@W@H.conj().T)/n
  P=abs(q)**2
  assert np.max(abs(F@P-P@F))<2e-12
  E0=np.eye(N)-(P+P.T)/2;eval0=np.linalg.eigvalsh(E0)
  for r in L:
   idx=[ids[((r[0]-a)%n,(r[1]-b)%n)] for a,b in L]
   P1=P[np.ix_(idx,idx)]
   B=q*q[np.ix_(idx,idx)]
   M=abs(B);assert np.max(M-(P+P1)/2)<1e-12
   E=np.eye(N)-(B+B.conj().T)/2;x=rng.normal(size=N)+1j*rng.normal(size=N)
   z=np.where(M>1e-13,B/np.maximum(M,1e-300),1)
   form=np.sum(M*abs(x[:,None]-z*x[None,:])**2)/2+np.sum((1-(M.sum(0)+M.sum(1))/2)*abs(x)**2)
   err=abs(np.vdot(x,E@x).real-form);wc=max(wc,float(err));assert err<2e-11;mag+=1
   ev=np.linalg.eigvalsh(E)
   for t in (0.1,1.,3.,15.):
    assert np.exp(-t*ev).sum()<=np.exp(-t*eval0/2).sum()+2e-12;diam+=1
   for v in L:
    i=ids[v];j=ids[((-v[0])%n,(-v[1])%n)]
    assert abs(q[i,i].conj()-q[j,j])<1e-12;shifts+=1
# Exact circle-strong-directions test. If the third rather than one basic axis is dominant,
# there are still two independent angular directions at a fixed fraction of the largest.
dirs=0
for n in (9,17,29,41,83):
 for x,y in it.product(range(n),repeat=2):
  dist=lambda t:min(t%n,(-t)%n)
  D=[dist(x),dist(y),dist(x+y)]
  if max(D)>0:
   assert 2*sorted(D)[-2]>=max(D);dirs+=1
Nexp=Q(1);eta=Q(11,1000);K=Q(1,5);inner=Q(1,4);outer=Q(76,100)
rat=[K+eta-inner,K+outer-1+2*eta,4*(1-outer)-1,2*K-2]
assert rat==[Q(-39,1000),Q(-18,1000),Q(-4,100),Q(-8,5)]
s=Q(501,1000);a_seq=[s]
for _ in range(7):
 ss=(1+s)/2+Q(5,1000)
 assert 2*Q(2,1000)-s-2*Q(5,1000)<0
 assert 2*Q(1,10**6)*(1-s)-4*Q(5,1000)<0 and -2*s-4*Q(5,1000)<0
 s=s/2+Q(75,10000);a_seq.append(s)
assert s==Q(2406,128000) and s<Q(2,100)
assert Q(76,100)+2*Q(2,100)==Q(80,100)
assert Q(4,10)+Q(2)*Q(98,100)*(-1+Q(1,10**6))< -1
# Exact literal stable projections in floating display with simple lower margin; ordinary masked support.
lam=3+2*math.sqrt(2); L0=np.array([[3.,-4.],[-2.,3.]])
Ps=(lam*np.eye(2)-L0)/(lam-1/lam)
T=np.array([[3,2],[4,3]]);k0=np.array([[3,-4],[-2,3],[1,-1]])
low=[]
for k,gabs in zip(k0,[.05,.005,.0025]):
 nvec=T@k
 assert nvec.tolist() in ([1,0],[0,1],[1,1]) and (T@nvec)[1]>=3
 z=2*math.pi*gabs*np.linalg.norm(Ps.T@k)/(math.sqrt(2)*np.linalg.norm(Ps,2))
 assert z>1e-4;low.append(round(z,8))
print(json.dumps(dict(swap_entries=swap,magnetic_forms=mag,diamagnetic_heat_checks=diam,conjugate_diagonal_checks=shifts,strong_direction_triads=dirs,swap_max_error=round(worst,14),magnetic_max_error=round(wc,12),seven_step_r_power=str(s),power_checks=[str(x) for x in rat],stable_anchor_lower_over_tau=low),sort_keys=True,indent=2))
