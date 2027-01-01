import sys
if sys.flags.optimize: raise RuntimeError("Verification requires assertions")
import json, math,itertools, hashlib
from fractions import Fraction as F
import numpy as np
import scipy.linalg
from scipy.special import roots_legendre
from scipy.optimize import brentq
from pathlib import Path
D=Path(__file__).parent
rgen=np.random.default_rng(7282917)
checks={}; counter={}; errs={};
def rec(n,v):checks[n]=checks.get(n,0)+1;assert v,n
def maxerr(n,v):errs[n]=max(errs.get(n,0),float(v));
# Leading coefficient identity for arbitrary formal polynomial differential coefficients.
for p in range(1,11):
 for _ in range(12):
  cs=list(map(int,rgen.choice(61,p+1,replace=False)-30)); w=[F(1,math.prod(c-v for j,v in enumerate(cs) if i!=j))for i,c in enumerate(cs)];
  coeff=[int(v)for v in rgen.integers(-100,101,p+1)];
  rec('exact_interpolation',sum(y*sum(q*c**k for k,q in enumerate(coeff)) for c,y in zip(cs,w))==coeff[-1]);
  for k in range(p+1):rec('leading_coeff_functional',sum(y*c**k for c,y in zip(cs,w))==int(k==p))
  rec('exact_missing_node_polynomial_ambiguity',all(math.prod(c-t for t in cs[:-1])==0 for c in cs[:-1]) and math.prod(cs[-1]-t for t in cs[:-1])!=0)
  if p>1 and coeff[-2]!=0:rec('wrong_fewer_nodes',sum(y*c**p for c,y in zip(cs[:-1],w[:-1]))!=1 or cs[-1]==0)
# Actual finite rank-one Haar-Jacobi ensembles at dimension N=2,3 (independent direct matrix integration).
def signed_deriv(x, u,v,N,c,den):
 x=np.atleast_2d(x);u=np.array(u);v=np.array(v);a=np.pi/N;p=len(u)
 s=lambda w:np.sin(a*w);k=lambda w:a/np.tan(a*w)
 Q=np.prod(s(x[:,:,None]-u),axis=(1,2))/np.prod(s(x[:,:,None]-v),axis=(1,2))
 J=a**p*np.prod([s(u[i]-u[j])*s(v[i]-v[j])for i in range(p)for j in range(i+1,p)])/np.prod(s(u[:,None]-v[None,:]));H=J*Q
 vv=v if den else u;oo=u if den else v;sign=1 if den else -1
 L=np.sum(k(x[:,:,None]-vv),axis=1)*sign+np.array([sum(k(vv[i]-vv[j]) for j in range(p)if j!=i)-sum(k(vv[i]-oo[j])for j in range(p))for i in range(p)])[None,:]
 coeff=c-sign*L
 if p==1:return H,coeff[:,0]*H
 assert p==2
 return H,(coeff[:,0]*coeff[:,1]+(a/s(vv[0]-vv[1]))**2)*H

def ensemble(N,q,c,x):
 z,w=roots_legendre(q);a=(z+1)/2;w=w/2
 phase=np.pi*(z+1);theta=phase-np.pi;g=N*c/(2*np.pi);pw=w*np.cos(theta/2)**(N-1)*np.exp(g*theta);pw/=pw.sum()
 if N==2:
  pp=np.array([a,1-a]).T; ww=w
 else:
  a0,a1=np.meshgrid(a,a,indexing='ij');a0=a0.ravel();a1=a1.ravel();pp=np.array([a0,(1-a0)*a1,(1-a0)*(1-a1)]).T;ww=(w[:,None]*w[None,:]).ravel()*2*(1-a0)
 v=np.sqrt(pp);P=v[:,:,None]*v[:,None,:];R=np.eye(N)[None,None,:,:]+(np.exp(1j*phase)-1)[:,None,None,None]*P[None,:,:,:];U=R*np.exp(2j*np.pi*np.array(x)/N)[None,None,None,:];ev=np.linalg.eigvals(U); ev=np.angle(ev.reshape(-1,N))*N/(2*np.pi);ww=(pw[:,None]*ww[None,:]).ravel();assert abs(sum(ww)-1)<1e-10; return ev,ww
for N in (2,3):
 x=np.arange(N)*.76-.4
 for p in (1,2):
  u=[.21+.53j,-.44-.5j][:p];v=[.1+1.12j,-.31-1.1j][:p]
  cs=[-.91,.24,1.21][:p+1];weights=[1/math.prod(c-k for j,k in enumerate(cs)if j!=i)for i,c in enumerate(cs)]
  inv=[];fix=[]
  for c in cs:
   # Independent direct finite circular arrays, with phase tilt evaluated by real quadrature.
   z,wt=ensemble(N,42,c,x);oi,ov=signed_deriv(z,u,v,N,c,True);H,du=signed_deriv(x,u,v,N,c,False);expect=np.dot(wt,ov);inv.append(expect);maxerr('direct_Jacobi_tilt_intertwiner',abs(expect-du[0]));rec('direct_Jacobi_tilt_intertwiner',abs(expect-du[0])<2e-7)
   z2,wt2=ensemble(N,24,c,x);oi2,ov2=signed_deriv(z2,u,v,N,c,True);err=abs(np.dot(wt2,ov2)-expect);maxerr('independent_quadrature_resolution',err);rec('quadrature_resolution',err<2e-5)
   # Wrong un-tilted fixed phase at the concentration angle is NOT the same finite-N identity.
   ph=2*np.arctan2(np.pi,-c); rng=np.random.default_rng(71910+N+p);d=rng.dirichlet(np.ones(N),5000);v1=np.sqrt(d);R=np.eye(N)[None,:,:]+(np.exp(1j*ph)-1)*v1[:,:,None]*v1[:,None,:];y=np.angle(np.linalg.eigvals(R*np.exp(2j*np.pi*x/N)))*N/(2*np.pi);_,s=signed_deriv(y,u,v,N,c,True);fix.append(np.mean(s))
  error=abs(np.dot(weights,inv)-H[0]);maxerr('direct_finite_poly_inverse',error);rec('direct_finite_poly_inverse',error<2e-7);counter[f'untilted_N{N}_p{p}'] = float(abs(np.dot(weights,fix)-H[0])); rec('wrong_fixed_phase_inverse',counter[f'untilted_N{N}_p{p}']>1e-4)
# All physical multiplicities can be handled directly in grouped finite secular fields. Check D/variance and cot grid exactly at tractable n.
for n in (1,2,3):
 N=41**n; T=5*41**(n-1); l=np.arange(T);m=np.full(T,8,dtype=np.int64)
 for j in range(1,n):m[(l % 41**j)==0]+=8
 m[0]+=1;D0=N/T;rec('tooth_counts',int(m.sum())==N and m.min()>=8);rec('normalized_variance',np.var(m/D0)<=1/41)
 for u in (.11,.25,.49,.75,.91):
  f=1/np.tan(np.pi*(l+u)/T); cot=1/math.tan(np.pi*u); V=np.var(m/D0); h=np.fft.fft(f/T)
  rec('cot_sum',abs(f.sum()/T-cot)<2e-10); rec('cot_square_sum',abs((f*f).sum()/T**2-1/math.sin(np.pi*u)**2+1/T)<2e-9)
  e=np.max(abs(abs(h[1:])-1/abs(math.sin(np.pi*u))));maxerr('nonconstant_cot_dft',e);rec('nonconstant_cot_dft',e<2e-10)
  Gmean=np.fft.ifft(np.fft.fft(f)*np.fft.fft(m)).real/N
  rec('mean_variation',abs(np.var(Gmean)-V/math.sin(np.pi*u)**2)<1e-10)
  gamnoise=(m.mean()/N**2)*(f*f).sum();vv=np.var(Gmean)+gamnoise;bound=6/41/math.sin(np.pi*u)**2
  rec('actual_total_variance',vv<=bound+1e-12);maxerr('variance_slack_lower',max(0,vv-bound))
 # Simulate averaged gap displacement with true Gamma groups (no independence assumed between endpoints).
 summ=0;ss=0;sample_num=1000
 for b in range(sample_num//100):
  g=rgen.gamma(m,1,(100,T));k=rgen.integers(0,T,100);indices=(k[:,None]-l[None,:]);left=np.sum(g/np.tan(np.pi*(indices+.25)/T),axis=1);right=np.sum(g/np.tan(np.pi*(indices+.75)/T),axis=1);summ+=int(np.sum((left>=0)&(right<=0)))
 observed=summ/sample_num;rec('Gamma_Cantelli_sanity',observed>29/53-.035);counter[f'native_early_interior_sample_n{n}']=observed
D0=F(41,5); f0=F(29,212)-4*D0/F(10000);rec('exact_early_gap',f0>F(1335,10000));rec('phase_separated_gap',float(f0)-3/16/np.pi>0.073)
# One bounded current transports fixed-height gauge real field; arbitrary repeated labels, near-identity phases and nonuniform clusters.
def roots(x,p,ph,N):
 # Merge numerically exact duplicate poles without sorting away marks; same zero-gap convention.
 xx=np.append(x,x[0]+N);R=[];a=np.pi/N;lev=1/math.tan(ph/2)
 for i in range(len(x)):
  if xx[i+1]==xx[i]:R.append(xx[i]);continue
  left=np.nextafter(xx[i],xx[i+1]);right=np.nextafter(xx[i+1],xx[i]);
  fun=lambda u:np.sum(p/np.tan(a*(u-x)))-lev;
  if math.isclose(ph,0,abs_tol=1e-11):R.append(xx[i]);continue
  R.append(brentq(fun,left,right,xtol=1e-13))
 return np.array(R)
# Avoid numerical endpoint infinities by constructing all roots using monotone bisection on exact circular matrices.
def out(x,p,ph,N):
 v=np.sqrt(p);U=(np.eye(len(x))+(np.exp(1j*ph)-1)*np.outer(v,v))*np.exp(2j*np.pi*x/N); y=np.sort(np.angle(np.linalg.eigvals(U))*N/(2*np.pi)%N);return y

def cw1(x,y,N):
 x=np.sort(x%N);y=np.sort(y%N);e=np.sort(np.r_[0.,x,y,N]);mid=(e[:-1]+e[1:])/2;w=e[1:]-e[:-1];f=np.searchsorted(x,mid)-np.searchsorted(y,mid);return min(np.sum(w*np.abs(f-c))for c in range(int(f.min()),int(f.max())+1))/len(x)
for N in (3,7,17,31):
 for _ in range(20):
  x=np.sort(rgen.uniform(0,N,N));z=np.sort((x+rgen.normal(size=N)*.4)%N);p=rgen.dirichlet(np.ones(N));phi=rgen.uniform(.2,2*math.pi-.2);a=out(x,p,phi,N);b=out(x,p,phi+.01,N);
  rec('phase_motion_W1',cw1(a,b,N)<=.01/(2*math.pi)+2e-11)
  # sorted unwrapped interpolation with nonoptimal alignment is enough for its pathwise L1 contraction.
  zz=out(z,p,phi,N);rec('shared_weight_ordered_contraction',cw1(a,zz,N)<=np.mean(abs(z-x))+2e-10)
  # Exact endpoint distribution geometry under bounded root discrepancy, all signed current steps.
  X=np.sort(x%N);Y=np.sort(a%N);e=np.sort(np.r_[0.,X,Y,N]);mid=(e[:-1]+e[1:])/2;f=np.searchsorted(X,mid)-np.searchsorted(Y,mid);rec('bounded_interlacing_current',f.max()-f.min()<=1)
  centers=(np.r_[X-1.025,X+1.025,Y-1.025,Y+1.025]%N);es=np.sort(np.r_[0.,centers,N]);mid=(es[:-1]+es[1:])/2;w=es[1:]-es[:-1];C=lambda u: np.sum(abs((mid[:,None]-u+N/2)%N-N/2)<1.025,axis=1)
  dx=np.dot(w,(C(X)==1))/N;dy=np.dot(w,(C(Y)==1))/N;rec('one_window_transport_bound',abs(dx-dy)<=2*cw1(X,Y,N)+1e-10)
print(json.dumps({'counts':checks,'max_errors':errs,'adverse_examples':counter,'status':'PASS'},sort_keys=True,indent=2));
