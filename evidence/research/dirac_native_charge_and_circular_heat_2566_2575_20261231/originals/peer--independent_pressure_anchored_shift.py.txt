"""Independent pressure-sampling check: finite shift extension on a column-QR basis, not kernel zero extraction."""
import collections, json, math
import numpy as np
C=collections.Counter(); rng=np.random.default_rng(4136501); mx=0.; dist=lambda a,b:abs(np.angle(np.exp(1j*(a-b))))
def ck(k,b):
 if not b: raise ArithmeticError(k)
 C[k]+=1
def V(t,q):return np.exp(1j*np.asarray(t).reshape(-1,1)*np.arange(q))
for q in (4,7,10,15,28):
 m=9*q+1; theta=2*np.pi*np.arange(m)/m;text=V(theta,q);c=np.array([.20*np.exp(-.881*(q-j))*np.exp(1j*rng.uniform(-3,3)) for j in range(1,q)]); mu=(1+2*np.real(np.conj(text[:,1:])@c))/m
 Q,R=np.linalg.qr(np.sqrt(mu)[:,None]*text); U=Q.conj().T@(np.exp(1j*theta)[:,None]*Q[:,:-1]); inv=np.linalg.inv(R); left,_,_=np.linalg.svd(U,full_matrices=True); vperp=left[:,-1]; a0=V(theta,q)@inv
 for a in (-2.23,-.33,1.17,2.84):
  p=(V([a],q)@inv)[0]; phi=np.exp(1j*a)*p[-1]/(p@vperp); Uext=np.column_stack([U,phi*vperp]); eig,W=np.linalg.eig(Uext); x=np.angle(eig); hist=abs(W[0])**2; j0=np.argmin(dist(x,a)); F=V(x,q)@inv; K=np.einsum('ij,ij->i',F.conj(),F).real
  ck('independent-unitary-shift-anchor',np.linalg.norm(Uext.conj().T@Uext-np.eye(q))<3e-13 and dist(x[j0],a)<2e-13)
  ck('root-weights-from-initial-spectral-vector',abs(hist*K-1).max()<2e-12)
  ck('whole-signed-Laurent-prefix-from-eigenrepresentation',np.max(abs((V(x,2*q-1)*np.exp(-1j*(q-1)*x)[:,None]).T@hist-(V(theta,2*q-1)*np.exp(-1j*(q-1)*theta)[:,None]).T@mu))<3e-12)
  ratios=abs(F[:,-1])/np.sqrt(K);ratios/=ratios[j0]
  for y in np.r_[a+.02/q,a+1.1/q,a+7.13/q,3.,rng.uniform(-np.pi,np.pi,11)]:
   B=(V([y],q)@inv)[0]; pair=abs(F.conj()@B)/np.sqrt(K*np.vdot(B,B).real);dy=abs(eig-np.exp(1j*y)); rad=dy.min()
   ck('positive-orthogonal-image-sum',abs(pair@pair-1)<3e-12)
   ck('exact-all-nodes-ratio-with-phase-wrapped-circle',abs(pair*dy-pair[j0]*dy[j0]*ratios).max()<1e-12)
   ck('inhomogeneous-anchor-lower-not-only-sine-zeros',pair[j0]**2>=(rad**2)/(60*(1+q*dist(y,a))**2)-2e-14)
  for eps in (.00001,.014,.1):
   xall=np.r_[x,theta];vw=np.r_[(1-eps)*hist,eps*mu]; A=V(xall,q)@inv; nrm=(abs(A)**2).sum(1); hh=abs(A@p.conj())**2/(nrm*np.vdot(p,p).real); near=dist(xall,a)<=.001/q;nu=vw*nrm; deficit=max(1-nu[near].sum(),0)+.001**2
   ck('physical-load-no-spurious-q-rank-factor',abs((nu*hh).sum()-1)<2e-12 and sum(nu[~near]*hh[~near])<3*deficit+1e-12)
   for width in (.05,.22,.75):
    far=np.min(dist(xall[:,None],x),axis=1)>width/q;ck('finite-frame-correlated-atom-offgrid',sum(vw[far])<=3*q*deficit/width**2+1e-12)
for q0,Q in ((4,7),(9,14),(12,17),(19,23)):
 for smooth in (0.,.04,.21):
  x=2*np.pi*np.arange(Q)/Q; p=np.arange(1281)*2*np.pi/1281; nodes=np.r_[x,p]; mu=np.r_[np.full(Q,(1-smooth)/Q),np.full(len(p),smooth/len(p))]; gamma=Q/q0
  for r in (.001,.02,.1):
   small=dist(nodes,x[0])<=r/q0; loadq=q0*mu[small].sum();loadQ=Q*mu[small].sum();ck('expanded-frame-excludes-nominal-mass-one',abs(loadQ-gamma*loadq)<2e-12 and loadq<=1/gamma+1.01*r*r)
  for s in (.13,.7,1.5,4.):
   H=lambda A,T: np.sinh(s/q0)/(np.cosh(s/q0)-np.cos(A[:,None]-T[None,:]));p=(np.arange(4096)+.391)*np.pi/2048;dens=H(p,x).mean(1)*(1-smooth)+smooth
   bound=2/np.pi*np.arccos(np.exp(-gamma*s));ck('positive-nominal-clamp-surplus-with-exact-expanded-comb',np.minimum(dens,1).mean()>bound-1e-6 and bound>2/np.pi*np.arccos(np.exp(-s)))
# Exact interval combinatorics (fractions, not sampled origins or tower arguments).
from fractions import Fraction as F
for D in (F(213,1000),F(2169,10000),F(220,1000)):
 xx=[j*D for j in range(5)]; ends={F(0),F(1)}|{(-a)%1 for a in xx}|{(F(1,4)-a)%1 for a in xx}; ends=sorted(ends); probes=set(ends)|{(a+b)/2 for a,b in zip(ends[:-1],ends[1:])}
 for t in probes:ck('exact-syndetic-all-cells-including-boundaries',sum((t+a)%1>=F(1,4) for a in xx)>=3)
print(json.dumps({'counts':C,'total':sum(C.values()),'seed':4136501},sort_keys=True,indent=2))
