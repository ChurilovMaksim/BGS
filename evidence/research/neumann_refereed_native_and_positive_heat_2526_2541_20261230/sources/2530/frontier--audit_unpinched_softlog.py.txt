"""Independent soft cotangent, physical covariance and finite-difference generator controls."""
from fractions import Fraction as F
from collections import Counter
import numpy as np,json
rng=np.random.default_rng(744937)
def unit(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
cnt=Counter();err=Counter()
for xx in range(-19,20):
 for yy in range(-19,20):
  x=F(xx,5);y=F(yy,7)
  if not x+y:continue
  z=(1-x*y)/(x+y)
  assert x*y+y*z+z*x==1
  for a in [F(1,10**9),F(1,100),F(1,8),F(2,3),F(99,100)]:
   v=1-a;X=-v*(x*(y+z)/(1+a*x*x)+y*(x+z)/(1+a*y*y)+z*(x+y)/(1+a*z*z))
   assert X>=-3;cnt['exact_rational_cyclic_triples']+=1
def field(n,alpha):
 # By exact Poisson the common proportionality cancels in the normalized p_s.
 # Handle very broad width by Fourier dual on the finite ring; this is true periodization.
 d=np.arange(n); b=sum(np.exp(-np.pi*(d+l*n)**2/(alpha*n)) for l in range(-9,10))
 bw=np.outer(b,b);bf=np.fft.fft2(bw).real; p=bf/bf.sum()
 x=np.arange(n);w=[]
 for a in range(n):
  for b1 in range(n):
   w.append(np.roll(np.eye(n,dtype=complex),a,axis=0)*np.exp(2j*np.pi*((b1*x+a*b1*pow(2,-1,n))%n)/n))
 return p.ravel(),np.array(w)
def herm(n):
 hb=[np.diag(np.arange(n)==i).astype(complex) for i in range(n)]
 for i in range(n):
  for j in range(i):
   a=np.zeros((n,n),dtype=complex);a[i,j]=1/np.sqrt(2);hb.append(a+a.conj().T);hb.append(1j*(a-a.conj().T))
 return np.array(hb)
def Ffun(X,r):
 ev=np.linalg.eigvals(X);ev=ev/abs(ev)
 return sum(np.log(abs(1-r*ev[i]*np.conj(ev[j]))) for i in range(len(ev)) for j in range(i))
def prep(p,W,R):
 V=R.conj().T@W@R;d=np.diagonal(V,axis1=-2,axis2=-1); K=np.einsum('s,sij->ij',p,abs(V)**2); C=np.einsum('s,si,sj->ij',p,d,d.conj()).real
 return K,C
for n in [5,7,9,13,41]:
 for alpha in [1/4096,.33,1.3]:
  p,W=field(n,alpha);e=n*p[0]; R=unit(n);K,C=prep(p,W,R)
  assert C.min()>-4e-13 and np.max(C)<=e+2e-13 and max(abs(C.sum(axis=0)-e))<3e-13 and max(abs(K.sum(axis=0)-1))<3e-13
  assert abs(K-C).diagonal().max()<1e-13 and K.max()<e+3e-13;cnt['native_Weyl_covariance_rows']+=n
  if n>7 or (n==7 and alpha==.33):continue
  hb=herm(n)
  cov=np.empty((n*n,n*n))
  for j,H in enumerate(hb):
   BH=np.einsum('a,aij->ij',p,W@H@W.conj().transpose(0,2,1))
   cov[:,j]=np.einsum('aij,ij->a',hb.conj(),(H-BH)/n).real
  ev,V=np.linalg.eigh(cov);B=np.einsum('al,aij->lij',V*np.sqrt(np.maximum(0,ev)),hb)
  Brot=R.conj().T@B@R; diag=np.diagonal(Brot,axis1=-2,axis2=-1).real; DD=diag.T@diag
  expD=(np.eye(n)-K)/n;le=np.max(abs(expD-DD));err['covariance']=max(err['covariance'],le);assert le<5e-14
  off=np.einsum('aij->ij',abs(Brot)**2);np.fill_diagonal(off,0); fd=(1-C)/n;np.fill_diagonal(fd,0)
  assert abs(off-fd).max()<2e-13;cnt['full_real_direction_D_and_offdiagonal']+=n*n
  EB=[]
  for H in B:
   la,T=np.linalg.eigh(H);EB.append((la,T))
  for r in [.6,.86,.984]:
   for spec in ['ordinary','cluster','exact_collision']:
    theta=np.sort(rng.uniform(-np.pi,np.pi,n))
    if spec=='cluster': theta[1]=theta[0]+2.e-4
    if spec=='exact_collision':theta[1]=theta[0]
    D=theta[:,None]-theta;den=1+r*r-2*r*np.cos(D);g=(1+r)**2/den; aa=((1-r)/(1+r))**2;ff1=r*np.sin(D)/den
    f2=r*np.cos(D)/den-2*r*r*np.sin(D)**2/den**2
    delta=.000025 if r>.95 else .0001;U=(R*np.exp(1j*theta))@R.conj().T;f0=Ffun(U,r)
    gen=0.
    for la,T in EB:
     pos=(T*np.exp(1j*delta*la))@T.conj().T
     gen+=(Ffun(pos@U,r)+Ffun(pos.conj().T@U,r)-2*f0)/delta**2/2
    lb=(1-4*e)*np.triu(g,1).sum()/(4*n)-n*(n-1)/8
    assert gen>lb-5e-3*(1+abs(gen));cnt['smooth_entire_matrix_generator_inequality']+=1
    if spec=='exact_collision':cnt['exact_collision_extension']+=1;continue
    ix=~np.eye(n,dtype=bool);cot=np.zeros_like(D); cot[ix]=1/np.tan(D[ix]/2)
    grad=ff1.sum(axis=1); hess=-f2.copy();np.fill_diagonal(hess,0);np.fill_diagonal(hess,-hess.sum(axis=1))
    L=(DD*hess).sum()/2+np.dot(((1-C)*cot).sum(axis=1),grad)/(2*n)
    er=abs(L-gen)/(1+abs(L));err['group_generator_relative']=max(err['group_generator_relative'],er);assert er<8e-4;cnt['group_finite_difference_vs_true_angular_generator']+=1
    d3=0.
    for i in range(n):
     for j in range(i):
      for k in range(n):
       if k not in (i,j):
        lhs=abs(cot[i,j]*2*(ff1[i,k]-ff1[j,k])); rhs=(g[i,k]+g[j,k])/2
        assert lhs<=rhs+6e-9;d3+=C[i,j]*lhs;cnt['subtracted_cotangent_rate']+=1
        cnt['unsubtracted_local_pole_negative']+=int(abs(cot[i,j]*2*(ff1[i,k]+ff1[j,k]))>rhs+1)
    assert d3<=e*np.triu(g,1).sum()+2e-7
for n in range(1,26):
 N=41**n; T=5*N//41
 E_over_N=-np.log(-np.expm1(-.0001/N))/N+sum(336*41.**(i-1)/N*(-np.log(-np.expm1(-.0001*5*41.**(i-1)/N))) for i in range(1,n+1))
 assert E_over_N<22+8.5*np.log(10000);cnt['native_exact_bare_energy']+=1
print(json.dumps({'status':'PASS','checks':dict(cnt),'worst':dict(err),'scope':'independent real matrix-direction and finite source arithmetic; no inference that the endpoint equals time average'},indent=2))
