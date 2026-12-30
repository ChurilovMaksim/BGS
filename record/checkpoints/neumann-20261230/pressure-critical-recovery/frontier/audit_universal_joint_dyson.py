"""Independent circular pressure/transport audit: authentic cotangent drift, exact moments and vacuum/free action."""
import math,json
import numpy as np
from collections import Counter
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import roots_hermite
rng=np.random.default_rng(998126684);C=Counter();M={}
def ck(k,t):
 if not t:raise ArithmeticError(k)
 C[k]+=1
def err(k,x,b):
 v=float(np.max(np.abs(x)));M[k]=max(M.get(k,0.),v);ck(k,v<b)
pi=np.pi
def drift(x):
 n=len(x); z=(x[:,None]-x[None,:])/2;np.fill_diagonal(z,np.pi/2);return (.5/np.tan(z)).sum(axis=1)/n
# Stieltjes convex ordering plus actual 2t/N drift, random highly squeezed order/wrap.
for N in [3,5,7,9,13]:
 for k in [2,3,5]:
  for i in range(14):
   shift=rng.uniform(-6,4); xx=shift+np.sort(rng.uniform(0,2*pi,N)); z=shift+np.sort(rng.uniform(0,2*pi,k*N));y=np.repeat(xx,k)
   raw=2*np.mean((z-y)*(drift(z)-np.repeat(drift(xx),k)))
   intra=0.;inter=0.
   for r in range(k*N):
    for s in range(r):
     u=z[r]-z[s];v=y[r]-y[s]
     if r//k==s//k:intra+=u/np.tan(u/2)
     else:
      delta=(u-v)*(1/np.tan(u/2)-1/np.tan(v/2));ck('every-cross-packet-drift-dissipates',delta<=1e-12);inter+=delta
   err('literal-cotangent-multiplicity-factor',raw-(intra+inter)/(k*N)**2,2e-8)
   ck('Ito-budget-including-noise',raw+1/N<=2/N+1e-9)
   for l in [1,2,3,5]:
    cs=lambda j:np.mean(np.exp(-1j*j*z))
    d=-1j*l*np.mean(np.exp(-1j*l*z)*drift(z))
    v=-l*(cs(l)+sum(cs(j)*cs(l-j) for j in range(1,l)))/2
    err('finite-repeller-correction-to-free-drift',d-v-l*l*cs(l)/(2*k*N),1e-9)
# Solve free density in original coordinates, including a full repeated source, two hard seams, off-center and box arrays.
def bsolve(x,t,a):
 s2=2*np.sin((x-a)/2)**2
 if min(s2)<1e-25:ok=True
 else:ok=np.mean(1/s2)>2/t
 if not ok:return 0.
 def root(b):
  den=s2+2*np.sinh(b/2)**2
  return (np.sinh(b)/b/den).mean()-2/t
 return brentq(root,1e-13,5,xtol=5e-14)
def coeff(x,t,a):
 b=bsolve(x,t,a);d=2*np.sin((x-a)/2)**2+2*np.sinh(b/2)**2;J=np.mean(np.sin(x-a)/d)
 if not b:
  der=1-.5*t*np.mean(1/d);return b,x+t*J/2,max(0.,der)
 R=np.sinh(b)/d;rb=R*(np.cosh(b)/np.sinh(b)-R);rs=-np.sin(x-a)*np.sinh(b)/d**2
 D=1-t*np.mean(rb)/2;B=.5*t*np.mean(rs);der=D+B*B/D
 return b,x+t*J/2,der
def actions(x,b,alpha,t,a):
 return np.real((x+1j*b-alpha)**2/(2*t))+np.mean(np.log(np.maximum(1e-290,abs(2*np.sin((x+1j*b-a)/2)))))
def refine(x,t,a):
 # actual support-edges for c: analytic b0 threshold at zero. Used to integrate first two moments safely.
 def h(s):return np.mean(1/(2*np.maximum(np.sin((s-a)/2)**2,1e-25)))-2/t
 grid=np.linspace(-np.pi,np.pi,900);w=[h(s) for s in grid];out=[-np.pi,np.pi]
 for j,v in enumerate(w[:-1]):
  if v*w[j+1]<0:out.append(brentq(h,grid[j],grid[j+1]))
 return sorted(out)
for data in [np.array([.21]*5),np.array([-.91]*5+[1.52]*2),np.linspace(-2.87,2.1,13),np.array([-2.29,-1.2,-1.19,-1.181,.88,2.49,2.50,2.506,2.512])]:
 for t in [.018,.11,.73]:
  xg=np.linspace(-pi,pi,411);vv=[coeff(xx,t,data) for xx in xg];bs,th,ds=np.array(vv).T
  ck('source-map-with-real-vacua-monotone',min(np.diff(th))>=-1e-10)
  ck('actual-positive-root-and-image-Lipschitz',min(ds)>-1e-8 and max(ds)<2+1e-8)
  err('degree-one-lift-global',th[-1]-th[0]-2*pi,2e-12)
  bd=refine(xg,t,data);cs0=np.mean(np.exp(-1j*data));cs2=np.mean(np.exp(-2j*data))
  for j,oracle in [(0,1),(1,np.exp(-t/2)*cs0),(2,np.exp(-t)*(cs2-t*cs0**2))]:
   def fun(x):
    b,th,der=coeff(x,t,data);return b*2/t*der*np.exp(-1j*j*th)/(2*pi)
   out=sum(quad(lambda x:fun(x).real,l,r,epsabs=5e-9,limit=200)[0]+1j*quad(lambda x:fun(x).imag,l,r,epsabs=5e-9,limit=200)[0] for l,r in zip(bd,bd[1:]))
   err('true-free-law-by-PDE-vs-saddle-harmonic',out-oracle,1e-6)
  # stationary action comparison to derivative on both edge-free and vacuum-crossing intervals.
  for i0 in np.where(bs>.09*t)[0][::19]:
   c=xg[i0];b=bs[i0];tar=th[i0];ref=actions(c,b,tar,t,data)
   for jj in [-72,-17,8,47,83]:
    j0=min(len(xg)-1,max(0,i0+jj));v=xg[j0];ab=actions(v,bs[j0],tar,t,data)-ref
    ck('true-graph-real-action-minimum',ab>=-2e-9)
    diff=np.angle(np.exp(1j*(v-c)))
    if abs(diff)<1.9 and abs(v-c)<2. and abs(v-c)>1e-6:
     area=quad(lambda u:(coeff(u,t,data)[1]-tar)/t,c,v,epsabs=2e-7,limit=120,points=[x for x in bd if min(c,v)<x<max(c,v)])[0]
     err('full-action-including-remote-vacuum',ab-area,3e-6)
   for mul in [.1,.43,1.3,2.1,4.2]:
    ck('actual-vertical-action-maximizer',actions(c,b*mul,tar,t,data)<=ref+1e-8)
  # N=1 actual Brownian angular normal; squared circle transport integrated over genuine heat and exact free law <=2t.
  if len(set(data))==1:
   eta=data[0];node,wt=roots_hermite(16);angles=eta+np.sqrt(2*t)*node
   def fun(x):
    b,th,der=coeff(x,t,data);sq=np.angle(np.exp(1j*(th-angles)))**2
    return b*2/t*der*(wt@sq)/np.sqrt(pi)/(2*pi)
   cusps=list(bd)
   for ang in angles:
    for turn in range(-4,5):
     cut=ang+(2*turn+1)*pi
     if th[0]<cut<th[-1]:cusps.append(brentq(lambda x:coeff(x,t,data)[1]-cut,-pi,pi))
   cusps=sorted(set(cusps))
   cost=sum(quad(fun,l,r,epsabs=3e-8,limit=140)[0] for l,r in zip(cusps,cusps[1:]))
   ck('actual-one-particle-transport-to-free-law',cost<=2*t+1e-7 and cost>.7*t)
print(json.dumps({'total':sum(C.values()),'checks':dict(sorted(C.items())),'max_numerical_errors':dict(sorted(M.items())),'scope':'separate actual packet dynamics, genuine scalar Brownian transport, singular free-law support and global contour checks; not a finite proof of bulk universality'},indent=2,sort_keys=True))
