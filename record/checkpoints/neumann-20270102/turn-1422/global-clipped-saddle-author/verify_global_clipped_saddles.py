"""Finite author gate: exact odd gauge quotient, true fixed FM001 monodromy at tau=1e-80, all two-variable aliases versus complete finite odd traces in nonlinear analytic potential controls, 45-degree determinant and Gaussian cancellation. Scope is explicit."""
import numpy as np, math,itertools,collections,json
from scipy.linalg import det
from fractions import Fraction as Q
import mpmath as mp
C=collections.Counter();neg=collections.Counter();mx={};rng=np.random.default_rng(774581)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
L=np.array([[3,-4],[-2,3]],np.int64);eye=np.eye(2,dtype=np.int64);lf=3+math.sqrt(8);H=math.log(lf)
def pts(d):
 M=np.linalg.matrix_power(L,d)-eye;D=abs(int(M[0,0]*M[1,1]-M[0,1]*M[1,0]));adj=np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]]);P=[(0,0)];seen=set(P)
 for x in P:
  for col in adj.T:
   k=tuple((col+x)%D)
   if k not in seen:P.append(k);seen.add(k)
 ck('number of distinct physical rooted periodic classes',len(seen)==D);return D,np.array(P)
def labs(d):
 D,x=pts(d);q=[];i=[];o=[];r=[];init=x.copy()
 for t in range(d):
  u=x@L.T;z=u%D;w=(u-z)//D;rr=w[:,0]%4;ii=(w[:,0]+3*rr)//4;q.append(x[:,0]);i.append(ii);o.append(w[:,1]-2*rr+3*ii);r.append(rr);x=z
 n=np.roll(o,1,axis=0)-i;ck('full torus closure of labelled four-branch orbit',np.array_equal(init,x),D)
 ck('full-period labels plus vertex phases distinguish same projected positions',len(set(map(tuple,np.concatenate([np.array(q).T,np.array(r).T],axis=1))))==D)
 return D,np.array(q).T,np.array(r).T,n.T
def act8(q,r,n,D):
 y=np.roll(q,-1,axis=-1);u=q+D*r
 return -np.sum(3*y*y-2*y*u+3*u*u+8*n*q*D,axis=-1)
def trans(k,r,nu):
 A=np.roll(k,-1,axis=-1);B=k;y=(r-B+3*A)%4;x=B+y-r;out=(x-3*A)//4;inp=(A-3*x)//4
 return y,nu+inp+np.roll(out,1,axis=-1)
for d in range(1,7):
 D,q,r,n=labs(d);allr=np.arange(D) if d<=5 else rng.choice(D,4800,replace=False)
 q,r,n=q[allr],r[allr],n[allr];k=rng.integers(-19,20,q.shape);k2=rng.integers(-19,20,q.shape);y,m=trans(k,r,n);rr,nu=trans(k2,y,m);w,p=trans(k+k2,r,n)
 ck('complete lattice action every local word/dual, exact cocycle law',np.array_equal(rr,w) and np.array_equal(nu,p),len(q)*d)
 # exact phases at stationary positions AND independent off-critical points with integer denominator 113.
 for den,x in [(D,q),(113,rng.integers(-229,325,q.shape))]:
  # use object only here for the larger odd periods and shifts.
  xx=x.astype(object);ka=k.astype(object)
  dif=act8(xx+ka*den,y,m,den)-act8(xx,r,n,den)
  ck('true lattice phase stays invariant everywhere after all vertex dual shifts',np.all(dif%(8*den**2)==0),len(q)*d)
  no('keeping wrong dual after correct four-branch permutation breaks a genuine phase',np.any((act8(xx+ka*den,y,n,den)-act8(xx,r,n,den))%(8*den**2)!=0))
 B=np.eye(d)*1.5-(np.roll(np.eye(d),1,axis=0)+np.roll(np.eye(d),-1,axis=0))*.25
 eq('bare cyclic Hessian including d=1,2 aliases and monodromy',4**d*np.linalg.det(B),D,1e-8)
def monstress(mats):
 d=len(mats);B=np.zeros((d,d));P=np.eye(2);prod=1
 for j,M in enumerate(mats):
  k=(j+1)%d;a,b=M[0];c,e=M[1];b=-b;P=M@P;B[j,j]+=a/b;B[k,k]+=e/b;B[j,k]-=1/b;B[k,j]-=1/b;prod*=b
 return B,P,prod
for d in range(1,31):
 mats=[]
 for j in range(d):
  a,b,e=rng.uniform(2.45,3.6),-rng.uniform(3.6,4.7),rng.uniform(2.45,3.6);c=(a*e-1)/b;mats.append(np.array([[a,b],[c,e]]))
 B,P,p=monstress(mats);eq('full inhomogeneous root determinant via cyclic monodromy (relative)',np.linalg.det(B)*p/(np.trace(P)-2),1,8e-13)
 ck('uniform real row margins and covariance at duplicate and generic cycles',np.min(2*np.diag(B)-np.sum(abs(B),axis=1))>.5 and np.linalg.norm(np.linalg.inv(B),2)<2,d)
 for j in range(70):
  y=rng.normal(size=d)*10**rng.uniform(-1,2);f=np.clip(y,-.12,.12);A=y@(B@f);margin=np.min(2*np.diag(B)-np.sum(abs(B),axis=1));ck('coordinate clipped monotone row-margin inequality before contour deformation',A>=margin*np.vdot(abs(y),abs(f))-2e-13)
  no('coordinatewise clipping cannot replace entire correlated Gaussian by product of marginals',abs(np.linalg.det(B)-np.prod(np.diag(B)))>.001)
# Actual nonzero-kick monodromies where differences are genuinely resolved. Fixed axes q=0,1/2, both protected period-two p=1/4,3/4.
mp.mp.dps=160;lm=mp.matrix([[3,-4],[-2,3]])
def fm(x,k):
 cp=[1,0,-1,0][k];sp=[0,1,0,-1][k];u=49*x*(1+x)-(1-x)*x;v=-49*x*(1-x)+(1+x)*x;A=500*(-49*x+mp.mpf(u)/10)+v*(-3*cp+4*sp)
 return mp.matrix([[1,0],[mp.mpf('1e-80')*mp.pi*A/250,1]])*lm
native=[]
for x in [1,-1]:
 for p in (0,1,2):
  for d in (1,2,4,6,8,12):
   if p==1 and d%2:continue
   B=mp.matrix(d);P=mp.eye(2);prod=mp.mpf(1);po=p
   for j in range(d):
    po=(3*po)%4;M=fm(x,po);k=(j+1)%d;den=-M[0,1];B[j,j]+=M[0,0]/den;B[k,k]+=M[1,1]/den;B[j,k]-=1/den;B[k,j]-=1/den;prod*=den;P=M*P
   expected=P[0,0]+P[1,1]-2;er=abs(mp.det(B)*prod/expected-1);ck('literal FM001 nonzero-kick cyclic determinant and actual fixed/repeated arcs',er<mp.mpf('1e-145'),d*d)
   no('replacing original finite tau Hessian by bare loses literal determinant',abs(expected-( (3+2*mp.sqrt(2))**d+(3-2*mp.sqrt(2))**d-2))>mp.mpf('1e-80'))
   if d==2:native.append([x,p,mp.nstr(expected-32,15)])
# Separate nonlinear branch-exact torus potential stress: an actual smooth periodic *one-coordinate* kick whose exact odd matrix and full action integrals can be independently evaluated; not labelled the full FM001.
def F(x):return .0032*np.sin(2*np.pi*x)+.00051*np.cos(4*np.pi*x+.14)
def Fp(x):return .0032*2*np.pi*np.cos(2*np.pi*x)-.00051*4*np.pi*np.sin(4*np.pi*x+.14)
def Fpp(x):return -.0032*(2*np.pi)**2*np.sin(2*np.pi*x)-.00051*(4*np.pi)**2*np.cos(4*np.pi*x+.14)
def quadr(d,N,want):
 D,q,rr,nn=labs(d); q=q/D;B=(1.5*np.eye(d)-.25*(np.roll(np.eye(d),1,axis=0)+np.roll(np.eye(d),-1,axis=0)))
 rho=.17
 cut=[-2.6,-1.7,-1.0,-.58,-.34,-rho,0,rho,.34,.58,1.,1.7,2.6];zg,wg=np.polynomial.legendre.leggauss(38);xx=[];ww=[]
 for l,r in zip(cut,cut[1:]):
  y=(l+r)/2+(r-l)*zg/2;xx.extend(y-1j*np.clip(y,-rho,rho));ww.extend((r-l)*wg/2*(1-1j*(abs(y)<rho)))
 xx=np.array(xx);ww=np.array(ww)
 if d==1:Z=xx[:,None];W=ww.copy()
 else:Z=np.stack(np.meshgrid(xx,xx,indexing='ij'),axis=-1).reshape(-1,2);W=np.multiply.outer(ww,ww).ravel()
 base=-.5*np.sum((Z@B)*Z,axis=1);ii=np.arange(N);jj=ii[:,None];M=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*ii*ii-2*ii*jj+3*jj*jj))%N)/N)/np.sqrt(N)
 for ee in (.0,1.0):
  U=np.exp(2j*np.pi*N*ee*F(ii/N))[:,None]*M;direct=np.trace(np.linalg.matrix_power(U,d));I=0j;sp=0j;rootmax=0
  for x0,r,n in zip(q,rr,nn):
   x=x0.copy()
   for _ in range(12):x+=np.linalg.solve(B-ee*np.diag(Fpp(x)), -B@(x-x0)+ee*Fp(x))
   ck('complete visible nonlinear physical-root continuation under analytic periodic stress',np.max(abs(B@(x-x0)-ee*Fp(x)))<6e-15,d)
   u=x+r;y=np.roll(x,-1);action=-(3*y*y-2*y*u+3*u*u).sum()/8-n@x+ee*sum(F(x));hs=B-ee*np.diag(Fpp(x));mag=(.5**d)/np.sqrt(np.linalg.det(hs));ph=np.exp(2j*np.pi*((3*N*d%8)/8+N*action)-1j*np.pi*d/4)
   if ee:
    rem=np.sum(F(x+Z)-F(x)-Fp(x)*Z,axis=1)
   else:rem=0
   phas=base+ee*rem;contrib=np.sum(W*np.exp(2j*np.pi*N*phas))*(N**.5/2)**d*np.exp(2j*np.pi*((3*N*d%8)/8+N*action));I+=contrib;sp+=mag*ph
   re=abs(contrib-mag*ph)/mag;rootmax=max(rootmax,re);ck('each true unfolded cone contribution within its own relative determinant normalization',re<2.1*d*d/N)
   if ee:no('opposite rotation or omission of Maslov would corrupt genuine phase',abs(contrib-mag*ph*np.exp(1j*np.pi*d/2))>mag)
  eq('sum of every fully deformed ordinary orbit integral versus independently multiplied finite odd torus kernel',I,direct,3e-9)
  if ee:want.append([d,N,round(max(rootmax,0),12),round(abs(sp-direct),12),round(abs(I-direct),12)])
diag=[]
for d,N in [(1,x) for x in (21,41,65,101,151,257)]+[(2,x) for x in (21,41,65)]:
 quadr(d,N,diag)
# True simultaneous Gaussian odd cancellation on correlated measures, and exact one-fifth pressure threshold. Tests of the arithmetic are not proofs of the analytic theorem.
for d in range(1,84,3):
 r=rng.normal(size=(d,d));B=2*np.eye(d)+r.T@r/d;Qm=np.linalg.inv(B)/43;X=rng.multivariate_normal(np.zeros(d),Qm,size=31);z=np.ones(d)+np.arange(d)/(2*d);Y=X+np.roll(X,1,axis=1)/3;odd=Y**3@z;opp=(-Y)**3@z
 eq('real-core centered Gaussian odd linear and correlated cubic terms cancel under inversion',odd+opp,0,1e-11)
 for N in [100,10000,100000000]:
  jb=np.linalg.inv(B)/N;cdiag=np.diag(jb);mom4=3*np.sum(cdiag*cdiag);mom6=15*np.sum(cdiag**3)
  ck('correlated Gaussian fourth and cubic-square costs per N',N*mom4<5*d/N and N*N*d*mom6<20*d*d/N)
for D in range(1,82):
 for v in range(D):
  for w in range(D):
   if v+2*w<=D and v+D<=3*w:ck('joint far-tail/cubic window cannot exceed one-fifth by this argument',5*v<=D)
ck('stable weighted powers at .49 and .98 range with real physical margin',(.49*(H+1e-5+.002)/H<.491 and .98*((H+1e-5)/2+.001)/H<.491))
for z in ('keeping wrong dual after correct four-branch permutation breaks a genuine phase','coordinatewise clipping cannot replace entire correlated Gaussian by product of marginals','replacing original finite tau Hessian by bare loses literal determinant','opposite rotation or omission of Maslov would corrupt genuine phase'):ck('required adverse '+z,neg[z]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,nonlinear_analytic_potential_control=[['period','odd dimension','worst individual relative saddle error','ordinary trace principal total error','numerical full contours vs exact direct matrix']]+diag,actual_fm001_dim_two_trace_minus_bare=native,scope='genuine odd gauge and nonzero FM001 protected cycles, plus exactly nonlinear analytic torus-control traces. No simulated full native W6 union or no-cancellation claim.'),sort_keys=True,indent=2))
