#!/usr/bin/env python3
"""Finite author controls, not proofs of measure/analytic compactness or native BGS."""
import sys
if not __debug__ or sys.flags.optimize: raise SystemExit('refuses optimized Python')
import math, json, cmath, itertools
from collections import Counter
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import brentq
C=Counter(); S={}
def ck(t,k):
 if not t: raise AssertionError(k)
 C[k]+=1
def maxstat(k,x): S[k]=max(S.get(k,0.),float(x))
# Exact rational Fourier algebra for centered analytic carriers. Represent the
# pair of conjugate coefficient calculations independently from the numeric field.
def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def times(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return a[0],-a[1]
zero=(Q(0),Q(0));one=(Q(1),Q(0));ii=(Q(0),Q(1))
def mul(A,B):
 D={}
 for k,a in A.items():
  for l,b in B.items():D[k+l]=plus(D.get(k+l,zero),times(a,b))
 return {k:x for k,x in D.items() if x!=zero}
def add(A,B):
 D=dict(A)
 for k,b in B.items():D[k]=plus(D.get(k,zero),b)
 return {k:x for k,x in D.items() if x!=zero}
def coeff_g(D,h):return times(plus(D.get(h,zero),times((-1,0),cj(D.get(-h,zero)))),(0,Q(-1,2)))
rng=np.random.default_rng(970347)
for v,ell,d,J in itertools.product((1,2,4),(1,3),(1,2,5),(2,6,11)):
 f={0:one,v:(Q(1,11),Q(1,29)),-v:(Q(1,11),-Q(1,29))}; H={0:ii,v:times((0,2),f[v])}; w1={0:(Q(1,2),0),ell:(Q(1,5),0),-ell:(Q(1,5),0)};w2={0:(Q(1,2),0),ell:(-Q(1,5),0),-ell:(-Q(1,5),0)}
 K=J+v+ell+1
 p={K:(Q(1,19),-Q(1,21)),(d+1)*K:(0,Q(1,31))};p2={(d+1)*K:(Q(2,31),Q(1,29)),(d+2)*K:(Q(1,23),0)}
 Z=add(H,mul(f,add(mul(w1,p),mul(w2,p2))));addband=max(Z)
 ck(min(Z)==0 and Z[0]==ii,'exact polynomial Herglotz center and no negative leakage')
 for h in range(-J,J+1):ck(coeff_g(Z,h)==f.get(h,zero),'all low density coefficients preserved exactly')
 for h in range(1,addband+1):ck(times((0,2),coeff_g(Z,h))==Z.get(h,zero),'real-imaginary Fourier branches give exactly the same Herglotz response')
 A=np.arange(127)/127
 field=sum(complex(float(c[0]),float(c[1]))*np.exp(2j*np.pi*k*A) for k,c in Z.items()); floor=(1-2*math.hypot(1/11,1/29))*(1-sum(max(abs(complex(float(c[0]),float(c[1]))) for c in obj.values())*len(obj) for obj in [p,p2]));ck(field.imag.min()>floor>0,'unconditional positive boundary for each finite stage')
for K in (3,7,13,39):
 Z=mul({K:(1,0)}, {0:one,K+1:(Q(1,3),0),-K-1:(Q(1,3),0)})
 ck(-1 in Z,'deliberate too-small-carrier countercontrol has negative Fourier mode')
# Genuine singular target Herglotz radial/physical sampling, sign and mean.
for p in (.03,.31,.89):
 for a in (.013,.13,.29,.48,.68,.921):
  t=np.exp(2j*np.pi*a);ha=-np.pi*p/np.tan(np.pi*a);fa=1-p
  for eps in (.019,.004,.0002):
   s=1-eps;H=1j*np.pi*((1-p)+p*(1+s*t)/(1-s*t));dens=(1-p)+p*(1-s*s)/abs(1-s*t)**2;ck(abs(H.imag-np.pi*dens)<4e-13,'Poisson atom plus AC exact radial height');ck(abs(H-(ha+1j*np.pi*fa))<=2*np.pi*p*eps/(abs(1-s*t)*abs(1-t))+3e-13,'Poisson atom real cotangent sign and ae convergence bound')
 for n in (71,131,401):
  q=np.linspace(-n**-3,n**-3,n);zeta=np.exp(2j*np.pi*q)
  for a in (.061,.17,.41,.731,.913):
   w=np.exp(2j*np.pi*(a+1j/n));emp=(1j*np.pi*(zeta+w)/(zeta-w)).mean();h=-np.pi/np.tan(np.pi*a)
   lim=2*np.pi*(abs(1-abs(w))+2*np.pi*n**-3)/((abs(1-np.exp(2j*np.pi*a))-abs(1-abs(w))-2*np.pi*n**-3)*abs(1-np.exp(2j*np.pi*a)))
   ck(abs(emp-h)<=lim+1e-12,'pure atom simple clustered eigenangles, empty local limit but nonzero real field')
# CPT-free direct finite spectrum: alternate unit and double-point motifs in
# quantile coordinates according to the actual macro Hilbert transform sign.
def direct(beta,n):
 B=lambda a:a+beta*np.sin(2*np.pi*a)/(2*np.pi)
 inv=lambda u:brentq(lambda a:B(a)-u,0,1,xtol=5e-15)
 b=(2*np.arange(n//2)+1)/n;a=np.array([inv(u) for u in b]);marks=(-np.sin(2*np.pi*a)>0);off=np.where(marks,.5/n,1/n**2);th=np.array([inv(u) for u in np.sort(np.r_[b-off,b+off])]);zz=np.exp(2j*np.pi*th);ck(len(np.unique(th))==n,'both conditional motifs realized with simple angles')
 for a in (.065,.172,.319,.418,.582,.701,.815,.921):
  base=B(a);g=1+beta*np.cos(2*np.pi*a);d=-np.pi*beta*np.sin(2*np.pi*a);simple=d>0;V=((.5-n*base) if simple else (1-n*base)/2)%1;s=1 if simple else 2
  jj=np.searchsorted(th,a); neigh=th[jj-3:jj+3];gaps=n*np.diff(neigh)*g
  err=(np.abs(gaps-1).max() if simple else min(np.abs(gaps-np.array([0,2,0,2,0])).max(),np.abs(gaps-np.array([2,0,2,0,2])).max()));ck(err<23/n,'normalized spacings disclose invariant drift sign; equality of first moments insufficient')
  for y,x in ((.33,0),(.71,-.19),(1.2,.3),(3.1,-.23)):
   w=x+1j*y; u=np.exp(2j*np.pi*(a+w/n));emp=1j*np.pi*((zz+u)/(zz-u)).mean();tar=d+np.pi*g/np.tan(np.pi*(V-g*w/s));e=abs(emp-tar);maxstat('largest_macro_pullback_field_error',e);ck(e<52/n,'directly evaluated native-format fields agree with joint local shape, scaled argument and macro drift')
   rr=np.exp(-2*np.pi*y/n);macro=1j*np.pi*(1+beta*rr*np.exp(2j*np.pi*(a+x/n)));ck(abs(emp-macro)<=np.pi/y+1e-10,'finite transform vs quantile discrepancy all selected field points')
for beta in (.16,.37):
 for n in (1024,2112,8192):direct(beta,n)
# Deterministic continuity of the field at the empty real-boundary fiber.
for gap in (.012,.12,.43,1.3,3.8):
 for j in range(17):
  x=rng.choice((-1,1),30)*(gap+rng.exponential(2,size=30)); mult=rng.integers(1,7,size=30); h=rng.uniform(-7,7);G=lambda z:h+np.sum(mult/(x-z)); big=G(1j); limconst=2*(1+1/gap)
  for ang in (.15,.38,.76,1.4,2.1,2.94):
   w=gap/2*np.exp(1j*ang);ck(abs(G(w)-big)<=abs(w-1j)*limconst*big.imag+1e-10,'root-free-interval Herglotz difference bound for arbitrary integer spectral weights')
for r in (1/8,1/32,1/512,1/4096):
 ck(abs(r/(r-r*1j)-(.5+.5j))<1e-12,'forbidden atom arriving at zero would defeat boundary continuity')
# Finite exact disintegration/partition check: preserving marginals is not
# enough to preserve a drift-shape coupling even at constant r in a finite label test.
for m in range(2,27):
 aa=[Q(k,m) for k in range(m)]; mark=[(-1)**k for k in range(m)]; tag=[v*(2+(k%4)) for k,v in enumerate(mark)]; exact=sum(Q(t*s,m) for t,s in zip(tag,mark)); independent=sum(Q(t,m) for t in tag)*sum(Q(s,m) for s in mark);ck(exact>independent,'same tag and shape marginals, changed joint drift-shape diagnostic')
 for step in (2,3,7):
  for start in range(0,m,step):
   chunk=aa[start:start+step];cols=mark[start:start+step];ave=sum(cols,Q(0))/len(cols);b=chunk[0];ck(sum((b/len(cols))*t for t in cols)==b*ave,'exact frozen-base cancellation for averaged conditional laws')
print(json.dumps({'scope':'Finite interface controls only; no simulation of Poletsky or an actual fixed-map universality test.','cases':dict(C),'metrics':S},sort_keys=True,indent=2))
