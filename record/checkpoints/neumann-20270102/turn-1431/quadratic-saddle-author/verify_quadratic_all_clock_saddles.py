"""Finite author gate of the quadratic normal form and its correlated Gaussian cost. Genuine FM001 quadratic/cubic equilibrium jets at fixed tau; exact nonlinear 1D/2D all-root odd unitary controls separated."""
import numpy as np,math,itertools,collections,json
from numpy.linalg import inv,det,norm
import mpmath as mp
C=collections.Counter();neg=collections.Counter();mx={};rng=np.random.default_rng(108759)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
# Exact third-order scalar coefficient on all four fixed equilibrium branches to literal O(tau), derived from actual HJ transport at zero: S_tau = S0 + tau g(q',p')/(2pi)+O(tau²). Along the diagonal p'=q'/(-2)+r/4 at q'=q.
mp.mp.dps=145;tau=mp.mpf('1e-80');mp2=2*mp.pi
def g(q,p):
 R=lambda q:(1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
 return mp.cos(14*mp.pi*q)+R(q)/10+R(q)*mp.sin(2*mp.pi*q)/100-mp.mpf('.1')+R(q+mp.mpf('.5'))*(-3*mp.cos(2*mp.pi*p)+4*mp.sin(2*mp.pi*p))/500
pp=[]
for q,r in [(0,0),(0,2),(mp.mpf('.5'),1),(mp.mpf('.5'),3)]:
 p=-q/2+mp.mpf(r)/4
 A=lambda t:g(q+t,p-t/2)/mp2
 hess=mp.diff(A,0,2);third=mp.diff(A,0,3)
 T=lambda t:-(q+t)**2/2-(mp.mpf(r)/2)*(q+t)-3*mp.mpf(r)**2/8+tau*A(t)
 ck('literal equilibrium third direction of genuine physical HJ first jet remains finite and nonzero',abs(third)>1 and mp.fabs(mp.diff(T,0,3)-tau*third)<mp.mpf('1e-137'))
 # for small finite shift direct difference at high precision is independent of the formal q normal form
 eps=mp.mpf('1e-10');B=1-tau*hess;cc=tau*third/(6*B);t=mp.mpc(eps,-eps);t0=mp.mpf(q)-q;S1=mp.diff(T,0);base=T(0);Cphi=lambda v:T(v)-base-S1*v
 err=Cphi(t+cc*t*t)+B*t*t/2
 ck('true native first-response phase has its full cubic removed to quartic accuracy',abs(err)<mp.mpf('1e7')*tau*abs(t)**4)
 pp.append([str(q),r,mp.nstr(third,15),mp.nstr(abs(err)/(tau*abs(t)**4),10)])
# Random uniform-clock exact cyclic tridiagonal Hessians and sparse third jets. Define W_j=t_j (y_j+k_j y_{j+1})^3 with bounded slopes, as separate valid local analytic controls.
for d in list(range(1,24))+[29,43,59,71,97]:
 v=rng.uniform(-.3,.3,d);A=np.eye(d)+np.diag(v)@np.roll(np.eye(d),-1,axis=0);w=rng.uniform(-.13,.13,d);edge=-(.22+.04*rng.random(d));B=np.diag(1.46+.04*rng.random(d))
 for j in range(d):
  k=(j+1)%d;B[j,k]+=edge[j];B[k,j]+=edge[j]
 Bi=inv(B);ck('inverse row and column budgets uniform without norm-equivalence dimension loss',max(norm(Bi,1),norm(Bi,np.inf))<1.17)
 H=lambda z:A.T@(w*(A@z)**2)
 q=lambda z:Bi@H(z)/6
 dq=lambda z:Bi@A.T@np.diag(w*(A@z))@A/3
 cubic=lambda z:np.dot(w,(A@z)**3)/6
 for s in [.001,.006,.02,.08,.17]:
  z=(1-1j)*s*rng.uniform(-1,1,d);qq=q(z);D=dq(z);eq('full genuine-structure cubic killed by 1/6 with off-diagonal Hessian',np.dot(z,B@qq),cubic(z),7e-17)
  dz=(rng.normal(size=d)+1j*rng.normal(size=d))*1e-5;eq('analytic quadratic chart derivative, both source and outgoing entries',(q(z+dz)-q(z-dz))/2,D@dz,2e-15)
  rho=np.max(abs(z));ck('uniform row of Jacobian and its Hilbert-Schmidt vs total coordinate square',norm(D,np.inf)<rho and norm(D,'fro')**2<sum(abs(z)**2),d)
  ld=np.log(det(np.eye(d)+D));ck('dimension-safe logdet minus extensive LINEAR trace',abs(ld-np.trace(D))<=1.2*norm(D,'fro')**2+1e-14)
  bad0=-np.dot(z,B@z)/2+cubic(z);good=-np.dot(z+qq,B@(z+qq))/2+cubic(z+qq);quad=-np.dot(z,B@z)/2
  ck('full nonlinear chart quartic bound is entrywise fourth moment not d sup^4',abs(good-quad)<1.5*np.sum(abs(z)**4)+2e-13)
  no('without Hessian inverse the cubic survives',abs(cubic(z)-np.dot(z,B@H(z)/6))>1e-7)
  no('discarding the Jacobian linear term gives order epsilon not epsilon squared',abs(ld)>10*norm(D,'fro')**2)
 # Correlated Gaussian associated with the genuine Hessian. Gaussian BL for REAL mixed quadratics has closed det(I-2Sigma A); dummy coordinate r=1 independence is a deliberate adversary.
 cov=Bi/(4*np.pi*71);sig=np.diag(cov);z=rng.uniform(-.08,.12,d);loglhs=-.5*np.linalg.slogdet(np.eye(d)-2*cov@np.diag(z))[1];P=np.linalg.eigvalsh(cov/np.sqrt(np.outer(sig,sig)))[-1]+1e-9;logrhs=-.5/P*np.sum(np.log(1-2*P*sig*z));ck('exact correlated finite Gaussian quadratic Hölder cutoff',loglhs<=logrhs+1e-14,d)
 if d>=3:
  positive=np.eye(d)*.15;ll=-.5*np.linalg.slogdet(np.eye(d)-2*cov@positive)[1];rr=-.5*np.sum(np.log(1-2*sig*.15));no('product estimate with independence denominator fails on the actual coupled Hessian',ll>rr+1e-8)
 # The heat flow identity itself with arbitrary log derivative v and true covariance; sharp Gram matrix not trace.
 for j in range(21):
  v=rng.normal(size=d);u=v*((-1.)**np.arange(d));ck('dimension-free OU interpolation derivative is nonnegative',np.dot(v,(P*np.diag(sig)-cov)@v)>=-1e-15,d)
  v/=math.sqrt(d);non=abs(np.dot(v,cov@u)) if d else 0
# True nonlinear potential-kicked quantizations as complete controls: compare independently summing every CURVED contour integral to ordinary direct U^d, including cutoff derivative of a nonconstant q.
lf=3+math.sqrt(8)
def pot(x):return .0026*np.sin(x*2*np.pi+.23)+.00031*np.cos(4*np.pi*x-.13)
def pot1(x):return .0026*2*np.pi*np.cos(x*2*np.pi+.23)-.00031*4*np.pi*np.sin(4*np.pi*x-.13)
def pot2(x):return -.0026*(2*np.pi)**2*np.sin(x*2*np.pi+.23)-.00031*(4*np.pi)**2*np.cos(4*np.pi*x-.13)
def pot3(x):return -.0026*(2*np.pi)**3*np.cos(x*2*np.pi+.23)+.00031*(4*np.pi)**3*np.sin(4*np.pi*x-.13)
def true(d,n):
 grid=np.arange(n);i=grid[:,None];M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*i*i-2*i*grid+3*grid*grid))%n)/n)/np.sqrt(n);U=np.exp(2j*np.pi*n*pot(grid/n))[:,None]*M
 Y=np.trace(np.linalg.matrix_power(U,d));B0=1.5*np.eye(d)-.25*(np.roll(np.eye(d),1,axis=0)+np.roll(np.eye(d),-1,axis=0));allI=0;allA=0;wrong=0;cnt=0
 # small d: all residue words and representative critical points with bare positions in [0,1)^d. Never choose by the already perturbed positions, which may change the represented gauge.
 reps=[]
 for r in itertools.product(range(4),repeat=d):
  r=np.array(r);b=(-3*r+np.roll(r,1))/4
  for nu in itertools.product(range(-5,3),repeat=d):
   nu=np.array(nu);x0=np.linalg.solve(B0,b-nu)
   if np.all(x0>=-1e-10) and np.all(x0<1-1e-10):reps.append((r,nu,x0))
 ck('ALL unique genuine rooted flag-free periodic classes of comparison maps',len(reps)==round(lf**d+lf**(-d)-2))
 G,W=np.polynomial.legendre.leggauss(23);cut=[-2.0,-1.,-.53,-.30,-.18,-.12,-.07,0,.07,.12,.18,.30,.53,1.,2.];xx=[];ww=[]
 for l,r in zip(cut,cut[1:]):xx.extend(.5*((r+l)+(r-l)*G));ww.extend((r-l)*W/2)
 a=np.array(xx);ww=np.array(ww)
 if d==1:y=a[:,None];weights=ww
 else:y=np.stack(np.meshgrid(a,a,indexing='ij'),axis=-1).reshape(-1,2);weights=np.multiply.outer(ww,ww).ravel()
 f=np.clip(y,-.18,.18);U0=y-1j*f;di=1-1j*(abs(y)<.18);ma=abs(y).max(axis=1);win=np.clip((.12-ma)/.05,0,1)
 # Product tent instead of max in d=2 for smooth rectangular quadrature (leggauss tensor would otherwise cut diagonal triangles). It still has compact support where rotation is linear and agrees with q on the same core.
 a1=np.clip((.12-abs(y))/.05,0,1);win=a1.prod(axis=1);dw=np.zeros_like(y)
 for j in range(d):dw[:,j]=-(np.sign(y[:,j])/.05)*((abs(y[:,j])>.07)&(abs(y[:,j])<.12))*np.prod(np.delete(a1,j,axis=1),axis=1)
 for r,nu,x0 in reps:
  x=x0.copy()
  for k in range(8):x+=np.linalg.solve(B0-np.diag(pot2(x)),-B0@(x-x0)+pot1(x))
  B=B0-np.diag(pot2(x));Bi=inv(B);T=pot3(x);q=(U0**2*T)@Bi.T/6;Z=U0+win[:,None]*q;inside=win>0
  J=np.ones((len(Z),d,d),complex)*np.eye(d);J[np.arange(len(Z))[:,None],np.arange(d),np.arange(d)]=di
  for i in range(d):
   for j in range(d):J[:,i,j]+=win*Bi[i,j]*T[j]*U0[:,j]*di[:,j]/3+q[:,i]*dw[:,j]
  jac=J[:,0,0] if d==1 else J[:,0,0]*J[:,1,1]-J[:,1,0]*J[:,0,1]
  v=x+r;xp=np.roll(x,-1);action=-np.sum(3*xp*xp-2*xp*v+3*v*v)/8-nu@x+np.sum(pot(x));phi=-.5*np.sum((Z@B0)*Z,axis=1)+np.sum(pot(x+Z)-pot(x)-pot1(x)*Z,axis=1)
  weight=weights*np.exp(2j*np.pi*n*phi);fac=(np.sqrt(n)/2)**d*np.exp(2j*np.pi*((3*n*d%8)/8+n*action));gg=(.5**d)*np.exp(2j*np.pi*((3*n*d%8)/8+n*action)-1j*np.pi*d/4)/np.sqrt(det(B));loc=fac*(weight@jac)
  allI+=loc;allA+=gg;wrong+=fac*(weight@di.prod(axis=1));cnt+=1;ck('curved integral individual determinant-normalized compared to genuine exact toral root output',abs(loc/gg-1)<3*d/n)
 eq('all-curved-saddle integrals with cutoff Jacobian vs independently multiplied literal nonlinear torus operator',allI,Y,6e-10)
 no('ignoring the genuine normal form Jacobian is not equally valid',abs(allI-wrong)>1e-6)
 return [d,n,cnt,round(abs(allI-Y),13),round(abs(allA-Y),12)]
out=[true(d,n) for d,n in [(1,21),(1,41),(1,103),(2,25),(2,41)]]
# 1D rigorous scalar proof budget for quartic exponential after clipping: e^v-1 <= v e^v, p fixed and rho fixed. Independent high-order quadrature including tails.
y,w=np.polynomial.hermite.hermgauss(95)
for n in (41,101,336,4900,30001):
 for b in np.linspace(.67,2.4,34):
  v=y/np.sqrt(2*np.pi*n*b);h=(v*v+n*v**4)*(abs(v)<.085);one=(np.dot(w,np.exp(3*h))/np.sqrt(np.pi)-1)
  ck('one-coordinate Hölder decoupler costs at most fixed C/N',0<=one<.9/n)
for z in ('without Hessian inverse the cubic survives','discarding the Jacobian linear term gives order epsilon not epsilon squared','product estimate with independence denominator fails on the actual coupled Hessian','ignoring the genuine normal form Jacobian is not equally valid'):ck('required adverse '+z,neg[z]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,nonlinear_curved_complete_comparator=out,genuine_hamiltonian_equilibrium_cubic_derivatives=pp,scope='actual Hamiltonian first response and class accounting; fully independent direct nonlinear comparison trace integrals, not a physical gigantic N simulation'),sort_keys=True,indent=2))
