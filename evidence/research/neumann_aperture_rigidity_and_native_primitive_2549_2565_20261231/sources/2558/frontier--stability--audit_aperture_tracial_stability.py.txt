"""Finite HS-only perturbations, actual positive Weyl heat spectral measure and translated majorants."""
import numpy as np,json,itertools
from collections import Counter
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
c=Counter();e={};rng=np.random.default_rng(9987);tw=2*np.pi
def ck(k,t):
 if not t:raise AssertionError(k)
 c[k]+=1
def err(k,x,t):
 z=float(np.max(abs(x)));e[k]=max(e.get(k,0),z);ck(k,z<t)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 return q*(np.diag(r)/abs(np.diag(r))).conj()
def data(n):
 j=np.arange(n);v=sum(np.exp(-np.pi*(j+n*l)**2/(2*n)) for l in range(-3,4))
 W=[]
 for a,b in itertools.product(range(n),repeat=2):
  w=np.zeros((n,n),complex);w[(j+a)%n,j]=np.exp(1j*tw*(j+a/2)*b/n);W.append(w)
 return np.array(W),np.outer(v,v).ravel()
for n in [5,7,9,13,21]:
 W,p=data(n)
 def rootS(M):
  a=M@W@M.conj().T
  C=(W.reshape(n*n,-1).conj()@a.reshape(n*n,-1).T)/n
  return np.sqrt((p@abs(C)**2)@p/n)
 for trial in range(3):
  B=haar(n);u=haar(n);Wq=B@np.diag([np.exp(1j*(.9+trial))]+[1]*(n-1))@B.conj().T@u
  Wq*=np.exp(1j*.23)
  dmin=np.sqrt(max(0,2-2*abs(np.trace(u.conj().T@Wq)/n)))
  opnorm=np.linalg.norm(np.exp(-1j*.23)*Wq-u,2)
  ck('rank_one_far_in_op_small_in_normalized_HS',dmin<opnorm/np.sqrt(n)*1.01)
  for m in [-4,-1,0,1,3,7]:
   X=np.linalg.matrix_power(u,m);Y=np.linalg.matrix_power(Wq,m)
   su=rootS(X);sv=rootS(Y)
   ck('explicit_sandwich_bound_central_scalar_gauge',
     abs(su-sv)<=2*abs(m)*dmin*np.sqrt(max(p)*p.sum()/n)+2e-12)
   err('exact_common_scalar_insensitivity',rootS(np.exp(1j*.31)*Y)-sv,1e-12)
# Projector + short Dirichlet atom extraction, independent explicit positive definite coefficients with
# other atoms and finite dense frequencies; translation triangle < mass near zero + arc-tail.
for n in [7,15,37,71]:
 x=tw*(np.arange(n)+.1)/n
 for tt in [1,3,7,11,45]:
  for A in [-87,0,13,143,1120]:
   # spectral measure of squared finite exponential sums; coefficients automatically nonnegative
   rho=rng.random(n);rho/=rho.sum();f=(x[:,None]-x[None,:]).ravel();mass=(rho[:,None]*rho[None,:]).ravel()
   m=np.arange(A+1,A+tt+1);sm=np.mean(abs(np.exp(1j*m[:,None]*x)@rho)**2)
   for rad in [.07,.22,.46]:
    wrap=abs(np.angle(np.exp(1j*f)));q=mass[wrap<=rad].sum()
    ck('true_shifted_positive_origin_arc_bound',sm<=q+1/(tt*np.sin(rad/2))+1e-13)
  # Fejer at a nonzero test angle via Fourier side and actual positivity lower in its short arc.
  for a in [-2.7,.1,1.3]:
   u=np.exp(1j*np.arange(tt+1)[:,None]*x)@rho;S=abs(u)**2
   Fe=(S[0]+2*np.sum((1-np.arange(1,tt+1)/(tt+1))*S[1:]*np.cos(np.arange(1,tt+1)*a)))/(tt+1)
   ctr=abs(np.angle(np.exp(1j*(f-a))));ck('positive_Fejer_extracts_shifted_arc_near_any_center',Fe>=(2/np.pi)**2*mass[ctr<=1/(tt+1)].sum()-2e-12)
# Sorted physical matching with ties; exact occupancy lower at all bin offsets of sublinear teeth,
# microscopic vacuum bound by union, independent of weights at teeth.
for n in [37,99,199,601]:
 k=int(np.ceil(n**.65));a=tw*(np.arange(n)+.37)/n;b=np.rint(a*k/tw)*tw/k;b%=tw
 for rr in [-.13,.37,1.01]:
  which=np.histogram(((b/tw*n+rr)%n),bins=np.arange(n+1))[0]
  ck('true_rounded_collision_floor_all_offsets',sum(which**2)/n>=n/(2*k))
 err('sorted_angular_transport_under_real_ties',np.max(abs(np.sort(b)-np.sort(a))),2*tw/k)
print(json.dumps(dict(total=sum(c.values()),counts=c,max_errors=e,scope='independent actual finite open/closed group and positive arc samples: no long-time norm approximation'),indent=2,sort_keys=True))
