"""Finite diagnostics for the circular Dyson/free-density theorem. Actual heat probability via exact periodized Gaussian/Galerkin biorthogonality; deterministic replication separately by backward finite sine-polynomial flow."""
import numpy as np, math,json
from collections import Counter
C=Counter(); rng=np.random.default_rng(4135206); diagnostics={}; errmax={}
def ck(k,b):
 if not b: raise ArithmeticError(k)
 C[k]+=1
def watch(k,v):errmax[k]=max(errmax.get(k,0.),float(v))
def moving(x,y):return np.angle(np.exp(1j*(np.asarray(x)-y)))
def F(s,b,ang,wt,der=False):
 s=np.atleast_1d(s); b=np.broadcast_to(b,s.shape);v=s[:,None]-ang;yb=b[:,None];den=2*(np.sinh(yb/2)**2+np.sin(v/2)**2); Rj=np.sinh(yb)/den;Jj=np.sin(v)/den
 if not der: return Rj@wt,Jj@wt
 Ry=(np.cosh(yb)/den-Rj*Rj)@wt;Rx=(-Rj*Jj)@wt
 return Rj@wt,Jj@wt,Ry,Rx

def graph(s,ang,wt,t,h):
 s=np.asarray(s);lo=np.full(s.shape,1e-14+h); hi=np.full(s.shape,h+4.0)
 for _ in range(52):
  mid=(lo+hi)/2; v=h+t/2*F(s,mid,ang,wt)[0]>mid;lo=np.where(v,mid,lo);hi=np.where(v,hi,mid)
 b=(lo+hi)/2;b=np.where(b<2.1e-14,0.,b);R,J,Ry,Rx=F(s,b,ang,wt,True);D=1-t*Ry/2;B=t*Rx/2;active=b>1e-13;den=np.where(active,D,1);slope=np.where(active,D+B**2/den,D);return b,s+t*J/2,R,slope

def backdet(x,t):
 m=len(x);k=np.arange(m,-1,-1);Q=np.poly(np.exp(1j*x))*np.exp(t*((k-m/2)**2-(m/2)**2)/(2*m));r=np.roots(Q);ck('true-finite-deterministic-heat-roots-on-circle',np.max(abs(abs(r)-1))<2e-6);return np.sort(np.angle(r))
def circW(u,v):
 return min(float((moving(u,np.roll(v,j))**2).mean()) for j in range(len(u)))
# Replication comparison of two exact deterministic flows, not a simulated drift.
for raw in ([0.,.04,2.4],[-2.8,-1.7,-.5,.4],[0.12,1.,2.8],[-1.4,-1.4,.4,1.8]):
 x=np.asarray(raw); N=len(x)
 for r in (2,3,4):
  for t in (.12,.34,.75):
   z=backdet(np.repeat(x,r),t);p=backdet(x,t);d=circW(z,np.repeat(p,r));ck('exact-replicated-cotangent-flow-bound',d<=t*(r-1)/(N*r)+1e-8)
# Explicit signed cross- and intra-group drift on circles seeded at arbitrary cuts, incl splits which wrap the usual pi branch.
for it in range(100):
 n,k=5,4;m=n*k;Y=np.repeat(np.sort(rng.uniform(-2.8,3.0,n)),k)+rng.uniform(-5.,5.);Z=np.sort(rng.uniform(-2.9,3.05,m))+rng.uniform(-3.,3.);ind=np.repeat(np.arange(n),k);same=ind[:,None]==ind;v=Z[:,None]-Z;w=Y[:,None]-Y;di=np.eye(m,dtype=bool);dv=np.where(di,1,v);dw=np.where(same,1,w);T=(v-w)*(1/np.tan(dv/2)-np.where(same,0,1/np.tan(dw/2)));ck('dissipative-between-packets-different-lift-cuts',max(T[~same])<=2e-11);ck('finite-intra-group-true-budget',T[same&~di].sum()<=2*m*(k-1)+1e-9)
# Boundary/positive-height free characteristic and moving vacuum zones.
m=12288;x=(np.arange(m)+.3123)*2*np.pi/m-np.pi
sources=[(np.array([.037]),np.array([1.])),(np.array([-2.3,-1.95,-.5,.13,1.12,2.89]),np.array([.012,.045,.58,.013,.26,.09])),(np.linspace(-2.7,2.7,13),np.full(13,1/13))]
for j,(ang,wt) in enumerate(sources):
 for t in (.023,.21,.92):
  b,th,d,sl=graph(x,ang,wt,t,0);mass=np.trapezoid(np.r_[d*sl,(d*sl)[0]],dx=1/m)
  ck('true-free-full-density-mass-and-angle-degree',abs(mass-1)<.0011 and max(sl)<=2+1e-8 and min(sl)>-1e-7)
  for k in (1,2):
   c=lambda j:np.sum(wt*np.exp(-1j*j*ang));v=np.mean(d*sl*np.exp(-1j*k*th));target=np.exp(-k*t/2)*(c(k) if k==1 else c(2)-t*c(1)**2);ck('initial-nonconstant-free-moment-triangular-ode',abs(v-target)<.0012)
  for eta in (.02,.11,.29):
   h=eta*t;bb,hh,rr,der=graph(x,ang,wt,t,h); ck('upper-source-map-never-expands-over-two',max(der)<=2+1e-11 and min(der)>0 and max(abs(bb-h-t*rr/2))<3e-13)
   for idx in (23,190,737,1190,2007,2390):
    g=np.sum((np.sinh(h)/(np.cosh(h)-np.cos(th-hh[idx])))*(d*sl))/m
    if h>.005:ck('positive-height-is-Poisson-of-the-free-not-original-law',abs(g-rr[idx])<.009)
   # Small-density E has little enlarged free mass: use discrete sample positions, a fixed small threshold, only windows whose true smoothed values are directly known.
   E=hh[rr<.13];take=E[::max(1,len(E)//70)]
   if len(take):
    v=np.min(abs(moving(th[:,None],take)),1)<2*h;ck('entire-selected-enlarged-vacuum-mass',np.sum((d*sl)[v])/m<.13*5)
# Actual finite circular heat from distinct starts, single-interval gap Fredholm via Fourier moment matrix. All columns use *one* genuine finite heat.
def exactgap(ang,t,left,right,ord=48):
 n=len(ang); l=np.arange(-(n//2),n//2+1);V=np.exp(1j*l[:,None]*ang);G=V*np.exp(-t*l[:,None]**2/(2*n)); u,w=np.polynomial.legendre.leggauss(ord); a,b=left,right;X=(a+b)/2+u*(b-a)/2;W=w*(b-a)/(4*np.pi);D=moving(X[:,None],ang);p=np.sqrt(2*np.pi*n/t)*sum(np.exp(-n*(D+2*np.pi*k)**2/(2*t)) for k in range(-2,3));J=(np.exp(1j*l[:,None]*X)*W)@p
 return np.linalg.det(np.eye(n)-np.linalg.solve(G,J))
def sinegap(d,side):
 u,w=np.polynomial.legendre.leggauss(40);x=u*side/2;w=w*side/2;S=d*np.sinc(d*(x[:,None]-x));return np.linalg.det(np.eye(len(u))-np.sqrt(w)[:,None]*np.sqrt(w)*S)
for n in (7,11,17,25,35):
 v=2*np.pi*(np.arange(n)+.27)/n-np.pi
 for typ in (0,1,2):
  ang=v+(.0 if typ==0 else .30 if typ==1 else -.27)*np.sin(v)+(.14 if typ==2 else 0)*np.cos(2*v);wt=np.full(n,1/n)
  for t in (.21,1.):
   s=np.linspace(-np.pi,np.pi,1361,endpoint=False)+.00031; bb,zz,rr,_=graph(s,ang,wt,t,0)
   dif=[]
   for theta in (-1.71,-.53,.1,1.23):
    th=theta
    while th<zz[0]:th+=2*np.pi
    while th>zz[0]+2*np.pi:th-=2*np.pi
    d=np.interp(th,np.r_[zz,zz[0]+2*np.pi],np.r_[rr,rr[0]]);side=.66
    one=exactgap(ang,t,theta-np.pi*side/n,theta+np.pi*side/n);two=exactgap(ang,t,theta-np.pi*side/n,theta+np.pi*side/n,32);ck('actual-circular-dyson-biorthogonal-gap-valid',abs(one.imag)<1e-9 and 0<one.real<1 and abs(one-two)<1e-9);pred=sinegap(d,side);dif.append(float(abs(one-pred)))
   diagnostics[f'n{n}-k{typ}-t{t:.2f}']=max(dif)
   # These are exploratory finite error outputs, not a uniform finite-N rate.
   if n==35 and t==1.:ck('recorded-largest-size-positive-bulk-gap-error-under-two-percent',max(dif)<.020)
# For a large source-free arc at rare origin, weak law can be vacuum, not unit sine.
ang=np.array([.011]); w=np.array([1.]);b,th,r,_=graph(x,ang,w,.02,0);ck('high-concentration-vacuum-adversary',np.mean(r==0)>.8 and r.max()>5)
print(json.dumps({'counts':C,'total':sum(C.values()),'actual_heat_gap_errors':diagnostics,'source':'author independent of source code for the exact kernel and finite deterministic flows; finite diagnostics, not the proof'},sort_keys=True,indent=2))
