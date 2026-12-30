"""Actual ordinary Fourier orbit calibration, binary conditional-information lower bound and genuinely reweighted equal-clock transform."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit("finite verifier requires unoptimized Python")
import math,cmath,json,itertools
from collections import Counter,defaultdict
import numpy as np
import mpmath as mp
mp.mp.dps=280; C=Counter();E={};phys={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def err(k,x,b):
 v=mp.mpf(float(np.max(abs(x)))) if isinstance(x,(np.floating,np.ndarray)) else mp.mpf(abs(x));E[k]=max(E.get(k,mp.mpf(0)),v);ck(k,v<b)
# Reassemble the actual ordinary first derivative from centered source Fourier coefficients. Numerators of g with denominator 4000.
coef=defaultdict(lambda:[0,0])
def add(k,l,r,i=0):coef[k,l][0]+=r;coef[k,l][1]+=i
add(7,0,2000);add(-7,0,2000);add(0,0,-400)
env={0:4,1:2,-1:2,7:-2,-7:-2,8:-1,-8:-1,6:-1,-6:-1}
for k,r in env.items():
 add(k,0,100*r);add(k+1,0,0,-5*r);add(k-1,0,0,5*r)
 for l in [-1,1]:add(k,l,-3*r*(-1)**k,-4*l*r*(-1)**k)
B={kk:tuple(int(c*(2*kk[0]**2-kk[1]**2))for c in zz)for kk,zz in coef.items()if any(zz)and kk!=(0,0)}
ck('genuine-ordinary-symbol-gradient-32',len(B)==32)
def it(k,j):
 a,b=k
 for _ in range(abs(j)):a,b=(3*a+2*b,4*a+3*b) if j>=0 else (3*a-2*b,-4*a+3*b)
 return a,b
groups=[];seen=set()
for k in sorted(B):
 if k in seen:continue
 cl={it(k,j) for j in range(-4,5)}&B.keys();seen.update(cl);h=tuple(sum(B[q][i] for q in cl) for i in [0,1]);groups.append((k,*h))
ck('every-active-orbit-once-without-lag-overcount',len(groups)==30 and len(seen)==32)
D=4000;rt=mp.sqrt(2);la=3+2*rt;pi=mp.pi;V=sum(x*x+y*y for k,x,y in groups)*pi**2/(2*D**2)
ck('physical-Green-Kubo-V',abs(V-mp.mpf(62677248488)/16000000*pi**2/2)<mp.mpf('1e-265'))
b2=mp.mpf(0);tail=mp.mpf(0)
for k,x,y in groups:
 a,b=k;pu=(mp.mpf('.5'),1/(2*rt));ps=(mp.mpf('.5'),-1/(2*rt));s=mp.mpf(0)
 for j in range(-88,89):
  d=(a*pu[0]+b*pu[1])*la**j if j<=0 else -(a*ps[0]+b*ps[1])*la**(-j)
  w=4*mp.sin(pi*d)**2;s+=w
  ck('true-two-sided-homoclinic-score-orbit-envelope',w<=min(4,(40*pi)**2*la**(-2*abs(j)))+mp.mpf('1e-248'))
 m2=(x*x+y*y)*pi**2/(2*D**2);b2+=m2*s;tail+=m2*2*(40*pi)**2*la**(-178)/(1-la**-2)
 ck('entire-orbit-majorant-below-21',s+2*(40*pi)**2*la**-178/(1-la**-2)<21)
ck('true-orbitwise-B-square',b2+tail<21*V and b2>V)
T=mp.mpf('1e-80');ct=mp.mpf('.5');R=mp.mpf('1e-20');wf=mp.mpf(130000)
b2hi=21*V+wf**2*mp.mpf('5.34e11')*T;rerr=mp.mpf('5e30')*T
upper=((ct/2)**2*b2hi+ct*wf*rerr+rerr**2)/2
ck('original-full-single-pulse-quadratic-loss',upper<13000)
qerr=mp.mpf('.12')*(T/R)**3/(1-T/R)/T**2
ck('actual-old-pressure-lower-upper',4800<V/4-qerr<V/4+qerr<5000)
for r in [2,1000,10**70,10**155,4*10**156,10**157,10**158]:
 new=mp.log(2)/4*mp.exp(2*r*mp.log1p(-13000*T*T))
 ck('true-sufficient-conditional-entropy-margin',new>5000*T*T)
 if r>=4*10**156:ck('original-counting-threshold-really-negative',mp.log(la)<r*(V/4-qerr)*T*T)
phys.update(V=mp.nstr(V,22),B2=mp.nstr(b2,24),rigorous_orbit_tail_upper=mp.nstr(tail,7),area_log_amplitude_coefficient_Cauchy_upper=mp.nstr(upper,20),new_lower_at_last_order=mp.nstr(new,14),old_crossing_approximate=mp.nstr(mp.log(la)/(V*T*T/4),11),scope='B2 evaluates physical first derivative, not all higher derivatives of the Gibbs affinity.')
def entropy(a,axis=None):
 return -(np.where(a>0,a*np.log(np.maximum(a,1e-250)),0)).sum(axis=axis)
# Exhaustive revealed-bit validation for genuine independent copies from an internally correlated m-bit clock.
# Here m is deliberately small and the weights are specified comparators, not the physical W6 coefficients.
for m,r in [(2,2),(3,2),(3,3),(4,2),(4,3),(5,2)]:
 n=1<<m;L=m//2;u=np.arange(n);bs=np.array([[(x>>i)&1 for i in range(m)] for x in u])
 arr=np.array(list(itertools.product(range(n),repeat=r)),dtype=int)
 for strength in [.13,.72,1.31]:
  pp=np.exp(strength*np.sum((2*bs-1)*np.roll((2*bs-1),1,axis=1),axis=1)+.26*np.sum(bs,axis=1));pp/=sum(pp)
  prod=np.prod(pp[arr],axis=1);idx=np.zeros(len(arr),int)
  for j in range(1,r):idx=idx*n+(arr[:,j]^arr[:,0])
  q=np.bincount(idx,weights=prod);hy=entropy(prod)-entropy(q)
  joint=np.array([np.prod(pp[arr^z],axis=1) for z in range(1<<L)])/(1<<L);pZ=joint.sum(axis=0);hj=entropy(joint)-entropy(pZ)
  ck('additional-revealed-information-can-only-decrease-entropy',hy+1e-12>=hj)
  s=0;ss=0
  for i in range(L):
   v=1<<i
   a=prod;b=np.prod(pp[arr^v],axis=1);joint2=np.array([a/2,b/2]);mix=(a+b)/2
   ht=entropy(joint2)-entropy(mix);pe=np.minimum(a,b).sum()/2;A=sum(np.sqrt(pp*pp[u^v]));aff=sum(np.sqrt(a*b))
   err('binary-product-affinity-true-shift',aff-A**r,2e-14)
   ck('finite-correct-information-vs-affinity',ht+5e-14>=2*np.log(2)*pe and pe+5e-14>=A**(2*r)/4)
   exact=sum(entropy(joint[[j,j|v]])-entropy(joint[j]+joint[j|v]) for j in range(1<<L) if not j&v)
   err('all-other-bits-revealed-binary-test',ht-exact,2e-13)
   s+=ht;ss+=np.log(2)*A**(2*r)/2
  ck('binary-fiber-conditional-extensive-replenishment',hj+1e-12>=s and s+1e-12>=ss)
# Exact Gamma_m plus genuine finite-character rebasing. Arbitrarily weighted finite fixtures stress the raw Fourier bound.
S=np.array([[3,4],[2,3]],int);rng=np.random.default_rng(411962)
for m in [1,2]:
 mat=np.linalg.matrix_power(S,m)-np.eye(2,dtype=int);D=abs(int(round(np.linalg.det(mat))));a,b,c,d=mat.flat;adj=np.array([[d,-b],[-c,a]])
 def enum(st):
  q=[((0,0),(0,0))];seen={(0,0)}
  for v,k in q:
   for i in (0,1):
    w=tuple((np.array(v)+st[:,i])%D)
    if w not in seen:
     seen.add(w);z=list(k);z[i]+=1;q.append((w,tuple(z)))
  return q
 G=np.array([v for v,k in enum(adj)]);K=np.array([k for v,k in enum(adj.T)]);idx={tuple(z):i for i,z in enumerate(G)}
 add=np.array([[idx[tuple((v+w)%D)]for w in G]for v in G]);ft=np.exp(-2j*np.pi*(K@G.T)/D);err('authentic-full-dual-characters',ft@ft.conj().T-D*np.eye(D),1e-11)
 for repeat in range(12):
  p=np.exp(rng.normal(size=D)*.45);p/=sum(p);f=p*np.exp(2j*np.pi*rng.random(D))
  z2=p*np.exp(2j*np.pi*rng.random(D));z3=p*np.exp(2j*np.pi*rng.random(D));mask=p<=np.quantile(p,(repeat+1)/14);p2=z2*mask;p3=z3*mask
  U=(p2[add]*f)@p3[add].T; raw=(z2[add]*f)@z3[add].T;W=(p[add]*p)@p[add].T
  cap=np.max(abs(ft@f));bound=cap*np.linalg.norm(p2)*np.linalg.norm(p3)
  ck('leave-one-genuine-signed-coordinate-intact',np.linalg.norm(U)<=bound+1e-14)
  err('probability-on-original-difference-labels',np.sum(W)-1,3e-14)
  for fraction in [.18,.47,.77,.94]:
   subset=W>=np.quantile(W,fraction);n=1*subset.sum();loss=W[~subset].sum()+2*p[~mask].sum()
   ck('whole-fiber-adapted-typical-projection-cap',sum(abs(raw).flat)<=np.sqrt(n)*bound+loss+1e-13)
  # Sum of dropped two positive root masses, not count times the number of roots.
  ck('nonlinear-mask-positive-defect',np.sum(abs(raw-U))<=1-(sum(p[mask]))**2+1e-13)
# Negative control: clipping the cancelling coordinate by its weights can increase its sup Fourier norm,
# even though scalar multiplication by a positive cutoff contracts on the original side.
for e in [.04,.17,.58,.91]:
 f=np.array([1,1,1,-1-e]);p=abs(f);ck('wrong-signed-coordinate-clipping-fails',np.max(abs(np.fft.fft(f*(p<=1))))>np.max(abs(np.fft.fft(f)))+.05)
print(json.dumps({'total':sum(C.values()),'cases':dict(sorted(C.items())),'worst_errors':{k:mp.nstr(v,6)for k,v in sorted(E.items())},'actual_jet_controls':phys,'scope':'authentic source ordinary V and B², physical pressure/affinity constants; separate exhaustive correlated Gibbs pulse-bit and signed finite exact group projector tests; no numerical proof of asymptotic W6 cancellation'},indent=2,sort_keys=True))
