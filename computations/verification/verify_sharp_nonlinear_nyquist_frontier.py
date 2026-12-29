"""Finite individual spectra, odd rank defect, exact convex-envelope algebra, and attainable comparison caps."""
if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import math, json, itertools, random
import numpy as np
rng=random.Random(274463)
def phi(k,h):
 if k==0:return min(4,max(0,h))
 n=2*k+1;peak=4*math.sin(math.pi/(2*n))**2
 return 4 if h>=peak else 4*math.sin(n*math.asin(math.sqrt(max(0,h))/2))**2
def intr(k,h):
 n=2*k+1
 if h<1e-14:return 0
 u=math.asin(math.sqrt(h)/2)
 return phi(k,h)-h*n*math.sin(2*n*u)/math.sin(2*u)
def cap(k):
 hi=4*math.sin(math.pi/(2*(2*k+1)))**2;lo=0
 for i in range(60):
  a=(lo+hi)/2
  if intr(k,a)>2:hi=a
  else:lo=a
 return (hi+lo)/8
def feats(x,K):
 n=len(x);l=n//2;j=np.arange(n);a=np.asarray(x);dlt=np.exp(2j*np.pi*(a[:,None]-a[None,:]))
 V=np.exp(2j*np.pi*a[:,None]*j[None,:])/math.sqrt(n)
 H=V[:,:l]@V[:,:l].conj().T; B=H-np.eye(n)*l/n
 z=np.exp(2j*np.pi*a[:,None]*np.arange((K+2)*n+1)[None,:]).mean(axis=0)
 R=range(1,n);D=sum(2*(1-r/n)*abs(z[r])**2 for r in R)
 assert abs(D-np.linalg.norm(V@V.conj().T-np.eye(n))**2/n)<1e-9
 W=np.abs(B)**2/n; eta=dlt**l; h=np.abs(1+eta)**2
 q=l/n; T=sum((max(l-r,0)+max(n-l-r,0))*2*abs(z[r])**2/n for r in R)
 assert W.sum()<=.25+T/2+2e-10
 d1=float((W*h).sum()); checks=0
 if n%2==0:assert abs(d1-D)<1e-9
 else:assert abs(d1-D)<=2*math.sqrt(D/n)+1/n+1e-9
 for k in range(K+1):
  v=sum(16*max(0,1-4*abs(r/n-.5))**2*abs(z[k*n+r])**2 for r in R)
  tri=sum(min(r/n,1-r/n)*abs(z[k*n+r])**2 for r in R)
  s=float(np.sum(W*np.abs(1+eta**(2*k+1))**2));assert v<=32*tri+1e-10
  err=(2*k+1)**2*(2*math.sqrt(D/n)+1/n)
  if n%2==0:
   assert abs(T+2*tri-s)<1e-8
   if W.sum()>1e-11:
    assert v/16<=W.sum()*phi(k,D/W.sum())-T+1e-8
    if k==1 and D<=cap(1):
     assert v<=16*D*(3-4*D)**2+1e-8
  else:assert abs(T+2*tri-s)<=err+1e-8
  checks+=1
 return checks
pol=0;moment=0
for h in (Q(i,60) for i in range(241)):
 f=h*(3-h)**2
 assert f==9*h-6*h*h+h**3
 assert 4-f==(4-h)*(h-1)**2
 if h>=1:assert f<=4
 if h<=1:assert f-h*(9-12*h+3*h*h)==6*h*h-2*h**3
 pol+=1
for n in (3,4,7,10,15,16,21,24):
 for Z in [[rng.random() for j in range(n)] for _ in range(6)]+[[j/n for j in range(n)],[0.0]*n,[j%3/3 for j in range(n)]]:
  moment+=feats(Z,3)
for n in range(2,7):
 for x in itertools.combinations_with_replacement(range(5),n):moment+=feats([j/5 for j in x],2)
jensen=sh=0
for k in range(1,9):
 dc=cap(k)
 assert abs(intr(k,4*dc)-2)<1e-10
 for i in range(130):
  t=sorted((rng.random()*4,rng.random()*4));p=rng.random()
  assert phi(k,p*t[0]+(1-p)*t[1])+1e-11>=p*phi(k,t[0])+(1-p)*phi(k,t[1])
  jensen+=1
 for d in (.1*dc,.5*dc,.99*dc):
  for m in (8,20,48):
   s=2*math.asin(math.sqrt(d)); x=[(j+s*(-1)**j/(2*math.pi))/m for j in range(m)]
   v=sum(16*max(1-4*abs(r/m-.5),0)**2*abs(sum(np.exp(2j*math.pi*(k*m+r)*np.array(x)))/m)**2 for r in range(1,m))
   assert abs(v-16*math.sin((2*k+1)*s/2)**2)<1e-9
   assert abs(v-4*phi(k,4*d))<1e-9
   sh+=1
lower=math.sin(math.asin(1/math.sqrt(6))/3)**2
assert 1/54<lower<1/8<cap(1) and abs(16*lower*(3-4*lower)**2-8/3)<1e-12
print(json.dumps(dict(status='PASS',exact_rational_cubic_envelope=pol,odd_even_half_frame_relations=moment,concave_Jensen_checks=jensen,
 simultaneous_positive_defect_sharp_bands=sh,critical_one_sharp_threshold=lower,canonical_cubic_range=cap(1)),sort_keys=True))
