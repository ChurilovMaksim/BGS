"""Finite author gate: independent absolutely controlled Bessel/Fresnel unfolding of entire nonlinear odd torus (no curved integration), independent raw vs rectified Wick contractions, extensive product test at Heisenberg samples, bad-set determinants and exact complex Wick shift."""
import numpy as np,math,itertools,collections,json,functools
from scipy.special import jv,gammaln
from numpy.linalg import inv,det,norm
C=collections.Counter();neg=collections.Counter();mx={};rng=np.random.default_rng(550682);kk=2*math.pi;lam=3+math.sqrt(8)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
def moment(M,ids):
 @functools.lru_cache(None)
 def wick(ix):
  if not ix:return 1.
  if len(ix)%2:return 0.
  x=ix[0];return sum(M[x,ix[k]]*wick(ix[1:k]+ix[k+1:]) for k in range(1,len(ix)))
 return wick(tuple(sorted(ids)))
def pull(B,ds,ts,vs,a1=0):
 # ds rows = local edge linear forms. For the potential phases below they are coordinate rows. Compute the correction directly from sparse T,V (old, unrectified stationary phase).
 cov=-1j*inv(B)/kk;E=ds@cov@ds.T
 r=a1+1j*kk*np.sum(vs*3*np.diag(E)**2)/24
 for i in range(len(ts)):
  for j in range(len(ts)):
   r+=(1j*kk)**2*ts[i]*ts[j]*(9*E[i,i]*E[j,j]*E[i,j]+6*E[i,j]**3)/72
 return r
def new_formula(B,phi3,phi4,pieces,logg,Hlog,am1,keep_jac=True):
 # Evaluate (2) using tensor Gauss-Hermite integration, not the preceding unrectified contraction or a one-point normalized-degree argument.
 d=len(B);x0,w0=np.polynomial.hermite.hermgauss(5);axes=np.array(list(itertools.product(range(5),repeat=d))).T;X=x0[axes].T;w=w0[axes].prod(axis=0)/np.pi**(d/2);G=X@np.linalg.cholesky(inv(B)/(2*np.pi)).T;Z=(1-1j)*G;Bi=inv(B);zz=Z@pieces.T
 Q=(zz**2*phi3)@pieces@Bi/6;D=np.einsum('il,zl,lk->zik',Bi@pieces.T,zz*phi3,pieces)/3
 l=Z@logg+keep_jac*np.trace(D,axis1=-2,axis2=-1);b=Q@logg+.5*np.sum((Z@Hlog)*Z,axis=1)-.5*keep_jac*np.einsum('zij,zji->z',D,D);v4=2.5*np.sum((Q@B)*Q,axis=1)+np.sum(zz**4*phi4,axis=1)/24
 return am1+w@(b+1j*kk*v4+.5*l*l)
def raw_formula(B,phi3,phi4,pieces,logg,Hlog,am1):
 cov=-1j*inv(B)/kk;E=pieces@cov@pieces.T;corr=pull(B,pieces,phi3,phi4,am1)
 corr+=.5*(np.trace(Hlog@cov)+logg@cov@logg)
 corr+=1j*kk/6*(3*(pieces@cov@logg)*np.diag(E)*phi3).sum()
 return corr
for d in range(1,6):
 for k in range(12):
  g=rng.normal(size=(d,d));B=2*np.eye(d)+g.T@g/(2*d);p=np.eye(d)+np.diag(rng.normal(size=d)*.3)@np.roll(np.eye(d),1,axis=0);p=np.vstack([p,np.eye(d)]);ts=rng.normal(size=2*d);vs=rng.normal(size=2*d);l=rng.normal(size=d);h=rng.normal(size=(d,d));h=(h+h.T)/2;am=1j*rng.normal()
  a=new_formula(B,ts,vs,p,l,h,am);b=raw_formula(B,ts,vs,p,l,h,am)
  eq('rectified true determinant-Wick coefficient versus unrectified cubic-square Gaussian expansion',a,b,3e-13)
  ck('level-independent gamma is imaginary for real symbol and physical half-shifts',abs(a.real)<4e-14)
  no('discarding the Jacobian and its linear Gaussian cumulant alters actual phase coefficient',abs(a-new_formula(B,ts,vs,p,l,h,am,False))>.005)
# Full original odd deck group and physical repeated periods small. Numerically visible analytic one-coordinate kick is an independent exactly quantized stress, not labelled FM001.
amp=.0028;shift=.31
def fv(x):return amp*np.cos(kk*x+shift)
def f1(x):return -amp*kk*np.sin(kk*x+shift)
def f2(x):return -amp*kk**2*np.cos(kk*x+shift)
def f3(x):return amp*kk**3*np.sin(kk*x+shift)
def f4(x):return amp*kk**4*np.cos(kk*x+shift)
def rms(d):
 B=1.5*np.eye(d)-.25*(np.roll(np.eye(d),1,axis=0)+np.roll(np.eye(d),-1,axis=0));out=[]
 for r0 in itertools.product(range(4),repeat=d):
  r=np.array(r0);b=(-3*r+np.roll(r,1))/4
  for nu0 in itertools.product(range(-5,3),repeat=d):
   nu=np.array(nu0);x=np.linalg.solve(B,b-nu)
   if np.all(x>=-1e-10) and np.all(x<1-1e-10):out.append([r,nu,x.copy()])
 ck('native odd branch and dual class multiplicities, including d=2 duplicated edge',len(out)==round(lam**d+lam**(-d)-2));return B,out
def bareS(x,r,nu):
 y=np.roll(x,-1);q=x+r;return -np.sum(3*y*y-2*y*q+3*q*q)/8-nu@x
def btail(t,q):
 # Absolute bound on BOTH Bessel tails from factorial power series uniformly for m>=q+1.
 if q+2<=abs(t)/2:return 1e5
 return 2*math.exp((q+1)*math.log(abs(t)/2)-gammaln(q+2)+t*t/(4*(q+2)))/(1-abs(t)/(2*(q+2)))
samples=[];product=[]
for d,Ns in [(1,[21,41,97,181,383,769,1451,3079]),(2,[21,41,87,193,385]),(3,[15,29])]:
 B0,R=rms(d);Bi=inv(B0);w0=.5**d/np.sqrt(det(B0))
 for n in Ns:
  arg=kk*n*amp;M=max(4,math.ceil(arg/2));one=btail(arg,M)
  while one*d*(2*M+4)**(d-1)>2e-14:M+=1;one=btail(arg,M)
  rngm=np.arange(-M,M+1);m=np.array(list(itertools.product(rngm,repeat=d)));ff=np.prod(jv(m,arg)*(1j**(m%4))*np.exp(1j*m*shift),axis=1)
  ff*=np.exp(1j*np.pi*np.sum((m@Bi)*m,axis=1)/n)
  ck('absolutely certified multiway Fourier/Fresnel unrolling tail',one*d*(np.sum(abs(jv(rngm,arg)))+one)**(d-1)<2e-14)
  anchor=[];un=co=0;direct_series=0j
  for r,nu,x0 in R:
   x=x0.copy()
   for _ in range(12):x+=np.linalg.solve(B0-np.diag(f2(x)),-B0@(x-x0)+f1(x))
   hess=B0-np.diag(f2(x));a1=0;ga=pull(hess,np.eye(d),f3(x),f4(x),a1)
   phase=np.exp(1j*kk*(n*bareS(x0,r,nu)+(3*n*d%8)/8)-1j*np.pi*d/4)
   exact=w0*phase*np.sum(ff*np.exp(1j*kk*((m@x0)%1)))
   principal=(.5**d/np.sqrt(det(hess)))*np.exp(1j*kk*(n*(bareS(x,r,nu)+fv(x).sum())+(3*n*d%8)/8)-1j*np.pi*d/4)
   relative=exact/principal;corr=np.exp(ga/n);eu=abs(relative-1);ec=abs(relative-corr);un=max(un,eu);co=max(co,ec);direct_series+=exact
   ck('explicit gamma predicts per-root complex phase to second semiclassical order on actual complete comparison torus',ec<2.1*d/n**2)
   ck('genuine root absolute normalization loses only quadratic order after resummed phase',abs(abs(relative)-1)<2.1*d/n**2)
   if n>80:no('order 1/N real/imag phase is actually visible in the exact torus saddle',eu>10*ec and eu>1e-6)
   if d==1 and max(abs(x0))<1e-14 and r[0]==0 and n>=41:
    length=int(1.51*n);unc=relative**length;pred=np.exp(ga*length/n)
    ck('true extensive independent product stress at an actual Heisenberg-size d, resummed relative error O(d/N²)',abs(unc-pred)<2.1*length/n**2)
    no('linearizing even the correct extensive first phase produces a constant error',abs(unc-(1+ga*length/n))>3e-4)
    product.append([n,length,round(ga.imag,11),round(abs(unc-1),12),round(abs(unc-pred),12)])
  ar=np.arange(n);v=np.exp(1j*kk*n*fv(ar/n))
  if d==1:exactQuantum=np.sum(v*np.exp(1j*kk*((-pow(8,-1,n)*4*ar**2)%n)/n))/np.sqrt(n)
  else:
   i=ar[:,None];U=v[:,None]*np.exp(1j*kk*((-pow(8,-1,n)*(3*i*i-2*i*ar+3*ar*ar))%n)/n)/np.sqrt(n);exactQuantum=np.trace(np.linalg.matrix_power(U,d))
  eq('entire independent nonlinear unitary trace equals absolutely controlled all-class Fourier-Fresnel sum',direct_series,exactQuantum,1.3e-10)
  samples.append([d,n,len(R),M,round(un,12),round(co,12),round(n*n*co/d,8)])
# Exact finite Gaussian shift and Wick means / variance for expansive cyclic connected polynomials; direct hermite integration for small matrices, physically correct row-sum, bad-edge vs full determinant for large.
for d in [1,2,3,7,17,26,54,93]:
 edge=-.21-.05*rng.random(d);B=np.diag(1.49+.08*rng.random(d));e_in=[];e_out=[]
 for j in range(d):
  k=(j+1)%d;B[j,k]+=edge[j];B[k,j]+=edge[j]
 cov=inv(B)/(4*np.pi);zz=(1-1j)**2*cov;l=rng.uniform(-1.3,1.4,d);m=zz@l
 ck('Wick shift bounded per vertex, not growing like sqrt d',norm(m,np.inf)<1)
 for ep in (.003,.01,.095):
  sh=ep*m;sig=np.diag(zz)
  delta=sum(6*sh**2*sig+sh**4);odd=sum(15*sh*sig**2+10*sh**3*sig+sh**5)
  ck('centered even mean under complex tilt begins with TWO shifts',abs(delta)<=8*d*ep**2)
  ck('odd fifth starts with one shift even on correlated true B',abs(odd)<=8*d*ep)
  if d<=3:
   y,w=np.polynomial.hermite.hermgauss(12);a=np.array(list(itertools.product(range(12),repeat=d))).T;z=(1-1j)*y[a].T@np.linalg.cholesky(2*cov).T;w=w[a].prod(axis=0)/np.pi**(d/2);h=np.exp(ep*(z@l));normmg=np.exp(.5*ep**2*l@zz@l)
   eq('complex Cameron-Martin formula only for uncut Gaussian polynomials (even)',(w*h)@(np.sum(z**4,axis=1)-3*np.sum(sig**2)),normmg*delta,6e-13)
   eq('complex Cameron-Martin formula only for uncut Gaussian polynomials (odd)',(w*h)@np.sum(z**5,axis=1),normmg*odd,6e-13)
  adj=zz.real**2+zz.imag**2
  # even quartic covariance under REAL gaussian, exactly 72*s_i*s_j*cij²+24*cij⁴
  vt=72*np.diag(cov)@((cov**2)@np.diag(cov))+24*np.sum(cov**4)
  ck('true fourth-cumulant variance O(d), not O(d²)',vt<d)
 for k in range(40):
  mask=rng.random(d)<rng.uniform(.01,1);idx=np.flatnonzero(~mask);K=mask.sum()
  if not K:continue
  # Distinct half diagonal contributions, two endpoints counted with multiplicity at periods 1 and 2.
  BB=B[np.ix_(idx,idx)].copy();bmap={p:i for i,p in enumerate(idx)}
  for i in range(d):
   j=(i+1)%d
   if mask[i]!=mask[j]:
    y=j if mask[i] else i;BB[bmap[y],bmap[y]]+=.25-.75
  if len(idx):
   ck('boundary-rank in actual good Gaussian no more than 2|K|',np.linalg.matrix_rank(BB-B[np.ix_(idx,idx)],tol=1e-13)<=2*K)
   ck('all remaining good-only precision matrices condition uniformly even with one-sided boundary',np.linalg.eigvalsh(BB)[0]>.4)
  logratio=np.linalg.slogdet(B)[1]-(np.linalg.slogdet(BB)[1] if len(idx) else 0)
  ck('good Gaussian determinant costs only C^bad near the lattice boundary',logratio<=math.log(20)*K)
  no('isotropic dominating Gaussian would charge even infinitely many unmodified good vertices',len(idx)>20 and K<d/3 and det(B[np.ix_(idx,idx)])>20)
for s in ('discarding the Jacobian and its linear Gaussian cumulant alters actual phase coefficient','order 1/N real/imag phase is actually visible in the exact torus saddle','linearizing even the correct extensive first phase produces a constant error','isotropic dominating Gaussian would charge even infinitely many unmodified good vertices'):ck('required adverse '+s,neg[s]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,nonlinear_torus_per_root_phase_ordinary_trace=[['d','N','root count','absolute Bessel cutoff','max before phase','max after phase','normalized N² error/d']]+samples,heisenberg_size_product_system=[['N','number of copies','Gamma per true saddle/i','uncorrected complex error','phase-corrected error']]+product,scope='nonlinear explicitly quantified odd comparison maps and controlled Fourier-Fresnel decompositions, not a direct measurement of the full signed FM001 long trace; genuine fixed Hamiltonian/odd-label antecedents in 054e and d823'),sort_keys=True,indent=2))
