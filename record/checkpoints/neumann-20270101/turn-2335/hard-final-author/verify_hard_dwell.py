"""Finite author checks, not a proof of native FUP, Gibbs input or W17. No assert statements."""
import sys,itertools,math,cmath,json,hashlib
from fractions import Fraction as F
from collections import Counter
import numpy as np
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=Counter()
def ck(key,cond):
 if not cond: raise ArithmeticError(key)
 C[key]+=1
def canon_runs(word,u):
 m=len(word)
 if all(word):return () # convention used only before restricting to primitive
 out=[]
 for i in range(m):
  if word[i] and not word[(i-1)%m]:
   l=1
   while word[(i+l)%m]:l+=1
   if l>=u:out.append((i,l))
 return tuple(out)
def ins(w,i,l):
 m=len(w)
 return all(w[(i+j)%m] for j in range(l)) and (not w[(i-1)%m] if mut!='left' else True) and (not w[(i+l)%m] if mut!='right' else True)
def subs(R):
 for k in range(len(R)+1):yield from itertools.combinations(R,k)
def sign(R):
 return (1,1j,-1,-1j)[(21+sum((i+7)*(l+2) for i,l in R))%4]
# Every hard binary orbit through period twelve including wrap, all-one, and singleton gaps.
for m in range(3,13):
 for w in itertools.product((0,1),repeat=m):
  for u in {2,min(3,m-1)}:
   R=canon_runs(w,u); E=tuple((i,l) for i in range(m) for l in range(u,m) if ins(w,i,l))
   ck('complete maximal-run flags, boundaries tie correctly',R==E)
   dates=[(i+t)%m for i,l in R for t in range(l)];ck('genuine monomial charges disjoint covered dates',len(dates)==len(set(dates)) and len(dates)>=u*len(R))
   if R:ck('free end date always exists',len(set(dates))<m)
   h=lambda S,T:sign(S) if sum(l for i,l in S)>=T else 0
   for T in (u,min(m,2*u+1)):
    total=0
    for S in subs(R):
     delta=sum((1 if mut=='parity' else (-1)**(len(S)-len(U)))*h(U,T) for U in subs(S))
     ck('Boolean tail zero and sharp finite coefficient bound',abs(delta)<=2**len(S) and (sum(l for i,l in S)>=T or delta==0))
     total+=delta
    ck('exact sparse Mobius on same orbit',total==h(R,T))
   for b in {min(m,max(2*u,4)),m}:
    good=all(any(all(w[(i+t+p)%m] for p in range(u)) for t in range(b-u+1)) for i in range(m))
    if good and not all(w):ck('disjoint windows imply heavy true occupied dates',len(dates)>=u*(m//b))
# Native bare linear cat. Verify hard full run above a true fixed point by direct wrapping,
# separately from the analytic eigenvector endpoint formula, for irrational boundaries as well.
L=np.array([[3,-4],[-2,3]],dtype=object); la=3+2*math.sqrt(2)
V=np.array([[math.sqrt(2),-math.sqrt(2)],[1,1.0]]);Vi=np.linalg.inv(V)
# first column stable, second unstable for this L.
for q in (7,11,13,17,19,23,29,31,37,41):
  delta=.0793261; zs=[(i,j) for i in range(q) for j in range(q)]
  def vals(z):return Vi@np.array([((i+q//2)%q-q//2)/q for i in z])
  def spot(z):return max(map(abs,vals(z)))<=delta
  for z in zs:
   s,t=map(abs,vals(z));p=z;live=True
   for l in range(1,8):
    live=live and spot(p)
    pred=s<=delta and t<=delta*la**(-(l if mut=='ends' else l-1))
    ck('full native hard Bowen box vs independently wrapped true finite cat',bool(live)==bool(pred))
    p=((3*p[0]-4*p[1])%q,(-2*p[0]+3*p[1])%q)
# Actual integer lines obtained from strictly realizable arbitrary-real slopes: use exact
# rational sequences plus perfect irrational thresholds at small known algebraic points.
# Test finite grid classification by all possible low-height direction normals + best intercept
# independently of a numerical LP. Integer normals only need polynomial height; q^2 suffices here.
for q in (3,5,7,9):
 pts=[(x,y) for x in range(q) for y in range(q)]
 for ar,br,c in ((math.sqrt(2),-1.0,math.sqrt(2)-1.0),(-math.sqrt(3),1.0,-math.sqrt(3)*2+1),(.1,math.pi,1.743),(-1.0,2.0,0)):
  for strict in (True,False):
   labs=tuple((ar*x+br*y<c if strict else ar*x+br*y<=c) for x,y in pts)
   yes=[p for p,flag in zip(pts,labs) if flag];no=[p for p,flag in zip(pts,labs) if not flag]
   if not yes or not no:continue
   found=None
   for aa in range(-2*q,2*q+1):
    for bb in range(-2*q,2*q+1):
     v=max(aa*x+bb*y for x,y in yes);w=min(aa*x+bb*y for x,y in no)
     if v<w:found=(aa,bb,v);break
    if found:break
   ck('irrational inclusive/exclusive finite labels have a small strict integer separator',found is not None)
   aa,bb,v=found; vals0=[v-aa*x-bb*y for x,y in pts];r=max(map(abs,vals0));H=2*r+3 if mut!='alias' else max(2,r//2+1)
   phase=np.array([int(t<=r) for t in range(H)],float)
   fo=np.fft.fft(phase)/H
   for w,truth in zip(vals0,labs):
    recon=sum(c*cmath.exp(2j*math.pi*k*w/H) for k,c in enumerate(fo))
    ck('off-grid lifted interval preserves label with safe modulus',abs(recon-int(truth))<1e-8)
# Distinct check: group restriction (frequency cosets) and non-grid Dirichlet l1.
for q in (9,12,16,24,31,41,64,127):
 for f0 in (0.,.5/q,math.sqrt(2),2.01,2.5):
  seq=np.exp(2j*np.pi*f0*np.arange(q));fo=np.fft.fft(seq)/q
  ck('normalized Dirichlet uniform bound',sum(abs(fo))<=2+2*math.log(2*q))
 for a,b in [(1,2),(3,1),(-1,4)]:
  v=np.fromfunction(lambda i,j:(((a*i+b*j+2)%q)<q//3).astype(float),(q,q))
  sub=v[np.arange(q),(3*np.arange(q))%q]
  ck('Wiener norm restriction to subgroup nonincreasing',abs(np.fft.fft(sub)/q).sum()<=abs(np.fft.fft2(v)/q**2).sum()+1e-10)
# untruncated all-root/once-primitive identity with a nontrivial hard orbit statistic
def mob(n):
 p=2;s=1
 while p*p<=n:
  if n%p==0:
   n//=p;s=-s
   if n%p==0:return 0
  p+=1
 return s if n==1 else -s
for m in range(3,14):
 pr=0j; allsub={e:0j for e in range(1,m+1) if m%e==0}
 for w in itertools.product((0,1),repeat=m):
  if all(w):continue
  pp=next(e for e in allsub if all(w[(i+e)%m]==w[i] for i in range(m)))
  R=canon_runs(w,2); val=sign(R)*(1+2j)**(sum(w)%5)
  if pp==m:pr+=val
  for e in allsub:
   if e%pp==0:allsub[e]+=val
 inv=sum((1 if mut=='repeat' else mob(m//e))*v for e,v in allsub.items())
 ck('full-clock signed primitive subgroup Mobius exact',inv==pr)
# Positive vs signed: exact complex bin TV can be much smaller than raw absolute point weights.
weights=(1,-1,1j,-1j,3+1j,-2-1j);keys=('a','a','b','b','c','c')
group={k:sum(z for z,s in zip(weights,keys) if s==k) for k in set(keys)}
ck('pushed-forward signed variation is not the microscopic variation',sum(map(abs,group.values()))==1<sum(map(abs,weights)))
print(json.dumps(C,sort_keys=True)); print('PASS: bounded hard record, native finite cat, real-line comparator, finite Fourier restriction, true Boolean and period inclusion-exclusion; no machine proof of FUP.')
