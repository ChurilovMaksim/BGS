"""Independent finite audit of the calibrated trace, 179051c3; computations are not finite W6 bounds."""
import numpy as np, math, mpmath as mp, collections, json, itertools
from scipy.integrate import solve_ivp
from scipy.optimize import root
from fractions import Fraction as Q
mp.mp.dps=100
nchecks=collections.Counter(); negative=collections.Counter(); maxerr={}
def ck(s,t,c=1):
 if not t: raise ValueError(s)
 nchecks[s]+=int(c)
def near(s,a,b,e):
 ar,br=np.broadcast_arrays(a,b);v=float(np.max(abs(ar-br)));ck(s,math.isfinite(v) and v<=e,ar.size);maxerr[s]=max(v,maxerr.get(s,0))
def no(s,t):
 if t:negative[s]+=1
def sym(q,p):
 x,y=2*np.pi*q,2*np.pi*p;c=np.cos(x);s=np.sin(x);C=np.cos(7*x);S=np.sin(7*x);r=(1-C)*(1+c);rr=(1+C)*(1-c);d=1/10+s/100;v=(-3*np.cos(y)+4*np.sin(y))/500
 a=C-1/10+r*d+rr*v
 ax=-7*S+(7*S*(1+c)-(1-C)*s)*d+r*c/100+(-7*S*(1-c)+(1+C)*s)*v
 ay=rr*(3*np.sin(y)+4*np.cos(y))/500
 return a,ax,ay
# Fourier independently from two disjoint physical mixed grids, also propagate the derivative envelopes.
def spectrum(n,m):
 q=np.arange(n)[:,None]/n;p=np.arange(m)[None,:]/m
 z=sym(q,p)[0];f=np.fft.fft2(z)/z.size
 return {(i if 2*i<n else i-n,j if 2*j<m else j-m):c for (i,j),c in np.ndenumerate(f) if abs(c)>1e-11}
f=spectrum(29,9);ff=spectrum(43,13);ck('true Fourier support',set(f)==set(ff) and len(f)==32);near('independent grids true symbol coefficients',list(f.values()),[ff[k] for k in f],2e-15)
A=sum(map(abs,f.values()));ck('physical Wiener and constant bounds',1.125<A<1.17 and (0,0) not in f)
for o,C in ((1,100),(2,10**4),(3,10**6)):
 # Hamiltonian vector field has first derivative of the angular a as components; these estimates in physical lengths.
 norm=sum(abs(v)*max(abs(k[0]),abs(k[1]))*(2*np.pi*(abs(k[0])+abs(k[1])))**(o-1) for k,v in f.items())
 ck('bare H field induced infinity derivative cost',norm<C)
# Integers certify round-to-nearest times independently: tr(L^b)=lambda^b+lambda^-b.
P=[2,6]
while len(P)<401: P.append(6*P[-1]-P[-2])
H=mp.log(3+2*mp.sqrt(2));Lmb=mp.exp(H);tau=mp.mpf(10)**-80;diagn=[]
for n in range(1,89):
 N=41**n; tt=next(t for t in range(1,200) if P[2*t-1]<=N**2 < P[2*t+1]-1);d=2*tt
 ck('exact rounded window lower and upper',Lmb**(tt-mp.mpf('.5'))<N<Lmb**(tt+mp.mpf('.5')))
 # Direct check the invariant factors for this single fixed cat on the explicit target level.
 m=np.array([[3,-4],[-2,3]],dtype=object)
 M=np.linalg.matrix_power(m,d)-np.eye(2,dtype=object);D=abs(M[0,0]*M[1,1]-M[0,1]*M[1,0]);f1=math.gcd(*map(int,M.flatten()));f2=D//f1;g=math.isqrt(math.gcd(N,f1)*math.gcd(N,f2));e0=1
 if d%5==0:
  x=d
  while x%41==0:x//=41;e0*=41
  e0=min(N,41*e0)
 ck('genuine G_d[N] size from two invariant factors',g==e0 and g<=max(1,41*d/5) and D==P[d]-2)
 if n in (48,49,50):
  s=N*tau
  x=64*mp.sqrt(Lmb)*g/N*mp.exp(mp.mpf('1.17')*abs(s)*d);y=10**29*(d+1)*tau*(1+abs(s));B=x+y;diagn.append([n,tt,str(s),mp.nstr(x,10),mp.nstr(y,10),mp.nstr(N*B*B,10)])
  if n==49:ck('actual level 49 and 2.30e-49 / 5.7e-19 strict gates',tt==103 and d==206 and g==1 and mp.mpf('.10626')<s<mp.mpf('.10628') and B<mp.mpf('2.30e-49') and N*B**2<mp.mpf('5.7e-19'))
  if n==50:no('literal 50 cannot be extrapolated from 49',s>mp.mpf('4.35') and N*B**2>100)
E=np.array([[math.sqrt(2/3),math.sqrt(3)/2],[-1/math.sqrt(3),math.sqrt(3/8)]]);L=np.array([[3,-4],[-2,3]],int);near('area-one physical tangent axes',np.linalg.det(E),1,1e-15);near('correct bare unstable and dual stable slopes',L@E,E@np.diag([float(Lmb),float(1/Lmb)]),1e-14)
rng=np.random.default_rng(413827)
def roots(M):
 B=np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]]);D=abs(M[0,0]*M[1,1]-M[0,1]*M[1,0]);S={(0,0)};l=[(0,0)]
 for x in l:
  for u in B.T:
   v=tuple((u+x)%D)
   if v not in S: S.add(v);l.append(v)
 ck('genuine d-periodic points count',len(l)==D);return D,np.array(l)
for d in (1,2,3,4,5):
 M=np.linalg.matrix_power(L,d)-np.eye(2,dtype=int);D,G=roots(M);w=(G@M.T)//D;theta=(w[:,0]*w[:,1]*D+w[:,0]*G[:,1]-w[:,1]*G[:,0])%(2*D);det=abs(M[0,0]*M[1,1]-M[0,1]*M[1,0]);ck('exact fixed point deck labeling',not np.any(G@M.T%D) and det==D,D)
 for N in (1,2,13,41,41**2):
  radical=np.all(N*G%D==0,axis=1).sum(); bound=math.sqrt(D*radical);Q0=np.exp(1j*np.pi*((N*theta)%(2*D))/D)
  for fr in [(0,0),(1,0),(0,1)]+[tuple(x) for x in rng.integers(-19,20,(14,2))]:
   value=sum(Q0*np.exp(2j*np.pi*((G@fr)%D)/D));ck('actual shifted odd-comb Gauss magnitude theorem',abs(value)<bound+1e-8);ck('actual inactive / active radical dichotomy',min(abs(value),abs(abs(value)-bound))<2e-8)
   if d==5 and N==41:no('radical cannot be optimistically omitted',abs(value)>2*math.sqrt(D))
  x=G/D; phase=sym(x[:,0],x[:,1])[0]*0;
  for j in range(d):
   phase+=sym(x[:,0],x[:,1])[0];x=(x@L.T)%1
  for s in (.10627,.47):
   act=Q0*np.exp(1j*s*phase);numer=abs(act.sum());ck('zero external character: full true nonlinear first orbit phase',numer<=bound*np.exp(d*s*A)+1e-8);no('deleting physical phase cannot preserve signed trace',abs(act.sum()-Q0.sum())>.01);no('absolute summation on the bare roots loses square-root',D>2*numer and D>2*math.sqrt(D))
# Direct nonlinear stationary-action derivative on exact FM001 smooth kick -> F, NOT a discrete action model:
# use actual ODE lifts p dq-H dt. In each step subtract the fixed physical deck p-component times reduced terminal q.
def signed_return(z,d,ws,tau):
 p0=np.array(z,float);S=0.;miss=0.;aval=0
 for w in ws:
  y=L@p0;q,p=y;v,_,_=sym(q,p);aval+=v
  Sb=-(3*p0[0]**2-2*p0[0]*q+3*q*q)/8
  def rhs(u,Y):
   q,p,tmp=Y;a,ax,ay=sym(q,p)
   return (tau*ay,-tau*ax,tau*(p*ay-a/(2*math.pi)))
  sol=solve_ivp(rhs,(0.,1.),[q,p,0.],atol=2e-13,rtol=3e-13,method='DOP853');Y=sol.y[:,-1];p0=Y[:2]-w
  miss+=w[1]*p0[0];S+=Sb+Y[2]-w[1]*p0[0]
 return p0,S,miss,aval
stress=[]
for d in (2,3):
 B=np.linalg.matrix_power(L,d)-np.eye(2,dtype=int);D,G=roots(B)
 for idx in rng.choice(np.arange(1,D),size=3,replace=False):
  z=G[idx]/D;z=z-np.floor(z+.5);u=z.copy();ws=[]
  for j in range(d):
   v=L@u;w=np.floor(v+.5).astype(int);ws.append(w);u=v-w
  for tau0 in (0.,.00003):
   Z=[]
   for dt in (-2e-7,0.,2e-7):
    J=tau0+dt;sol=root(lambda x:signed_return(x,d,ws,J)[0]-x,z,tol=2e-11);zz=sol.x;Y,S,miss,aa=signed_return(zz,d,ws,J);near('actual perturbed orbit and deck closure',Y,zz,3e-12);Z.append((S,miss,aa))
   v=2*np.pi*(Z[2][0]-Z[0][0])/(4e-7);theory=-Z[1][2];near('true closed action derivative with kick and nonzero deck',v,theory,6e-7)
   bad=v+2*np.pi*(Z[2][1]-Z[0][1])/(4e-7)
   no('skipping deck variation leaves wrong phase derivative',abs(bad-theory)>.02)
   no('introducing extra 2pi changes native radians',abs(theory)>0.1 and abs(v-2*np.pi*theory)>.1);stress.append(round(abs(v-theory),9))
for k in ['literal 50 cannot be extrapolated from 49','radical cannot be optimistically omitted','deleting physical phase cannot preserve signed trace','absolute summation on the bare roots loses square-root','skipping deck variation leaves wrong phase derivative','introducing extra 2pi changes native radians']:ck('required negative '+k,negative[k]>0)
print(json.dumps({'status':'PASS','finite_checks':nchecks,'total':sum(nchecks.values()),'negative_mutation_witnesses':negative,'maximum_errors':maxerr,'actual_clocks_n_t_s_barebudget_shape_NB2':diagn,'actual_symbol_wiener':A,'stationary_action_stress_error':stress,'scope':'original calibrated finite critical trace only; no long-time fixed-strength all-tower bound, no finite W6 remainder claim'},sort_keys=True,indent=2))
