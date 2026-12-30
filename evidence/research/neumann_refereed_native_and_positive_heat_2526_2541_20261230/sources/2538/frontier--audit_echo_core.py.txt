"""Independent finite tests for chronology/heat-scale probability-core readout, not a proof of long-time propagation."""
from itertools import combinations
from collections import Counter
import math,json
import numpy as np
rng=np.random.default_rng(744103)
cnt=Counter(); scores=Counter()
for m in range(1,9):
 sched=list(range(m))+list(range(m-1,-1,-1))
 for keep in range(1,1<<len(sched)):
  path=[a for j,a in enumerate(sched) if keep>>j&1]
  path=[v for j,u in enumerate(path) for v in [u]*(1+(j%3))]
  var=sum(abs(u-v) for u,v in zip(path,path[1:]+path[:1]));assert var<=2*(m-1)
  cnt['date_chronology_after_arbitrary_deletion_and_repeat']+=1
# Exact star expansion/replacement for a linear cat and frozen trace-free Gaussian field at degree two.
def frame(n):
 x=np.arange(n);g=sum(np.exp(-np.pi*(x+j*n)**2/n) for j in range(-7,8));g/=np.linalg.norm(g);w=[];q=[]
 for a in range(n):
  for b in range(n):
   z=np.roll(np.eye(n,dtype=complex),a,axis=0)*np.exp(2j*np.pi*((b*x+a*b*pow(2,-1,n))%n)/n);w.append(z);q.append(abs(np.vdot(g,z@g))**4 if a or b else 0.)
 return np.array(w),np.array(q)
for n in [5,7,9,13,17,41]:
 W,q=frame(n); grid=np.arange(n*n);z=grid//n;p=grid%n
 x=np.arange(n);S=np.exp(2j*np.pi*(((3*x[:,None]**2-2*x[:,None]*x+3*x**2)*pow(8,-1,n))%n)/n)/np.sqrt(n)
 V=S.copy();d=np.zeros(2,dtype=int)
 for k in range(1,11):
  # direct full matrix Gaussian expectation tr(H V H V*) via deterministic physical covariances
  op=V@W@V.conj().T
  true=np.einsum('a,aij,aij->',q,W.conj(),op)/(n*n)
  # Weyl transform for this metaplectic: find its symplectic matrix by the two actual columns of S.
  G=[]
  for j in [n,1]:
   cc=abs(np.einsum('aij,ij->a',W.conj(),S@W[j]@S.conj().T)/n);u=np.argmax(cc);assert cc[u]>1-1e-12;G.append([u//n,u%n])
  G=np.linalg.matrix_power(np.array(G).T,k)%n
  y=(G[0,0]*z+G[0,1]*p)%n;w=(G[1,0]*z+G[1,1]*p)%n
  close=(y==z)&(w==p)
  exact=q[close].sum()/n
  assert abs(true-exact)<2e-13;cnt['exact_centered_same_field_cat_pairings']+=1
  if k==5 and n==41: scores['n41_fifth_recurrence']=round(float(exact),10);assert exact>.44
  # all finite grid nearmisses versus determinant multiplicity times translated square size
  dx=np.minimum((y-z)%n,(z-y)%n);dp=np.minimum((w-p)%n,(p-w)%n)
  for rad in [0,1,2,4,8]:
   charge=np.sum(dx*dx+dp*dp<=rad*rad); assert charge <= close.sum()*(2*rad+1)**2;cnt['periodic_grid_covering_thickenings']+=1
  V=V@S
# Genuine finite static two-spectra measure, rounded principal-angle characteristic error vs exact chord.
from scipy.linalg import schur
for n in [3,5,9]:
 X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(X);U=q@np.diag(np.diag(r)/np.abs(np.diag(r)))
 Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(Z+Z.conj().T)/(2*np.sqrt(n));la,C=np.linalg.eigh(H); rms=np.sqrt(np.mean(la**2))
 for t in [-.28,.0,.57]:
  for h in [.007,.053,.36]:
   ev=[]
   for s in [t+h,t]:
    V=((C*np.exp(1j*s*la))@C.conj().T)@U; d,P=schur(V,output='complex');ev.append((np.diag(d),P))
   (a,P),(b,Q)=ev;ph=np.angle(a[:,None]*b[None,:].conj());wg=abs(P.conj().T@Q)**2/n
   for x in [-.099,-.0031,.013,.29]:
    qf=x/h**2; m=math.floor(qf)
    ratio=abs(np.sum(wg*(np.exp(1j*ph*qf)-np.exp(1j*ph*m))))
    assert ratio<=np.pi/2*abs(h)*rms+2e-12;cnt['arbitrary_fractional_clock_chord_rounding']+=1
print(json.dumps({'status':'PASS','checks':dict(cnt),'scope':'independent finite controls on chain, true two-field trace at bare cat, and phase-lift rounding; no extra assertion at microscopic h','negative_controls':dict(scores)},indent=2))
