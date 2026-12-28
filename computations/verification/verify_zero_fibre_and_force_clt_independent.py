#!/usr/bin/env python3
"""Independent two-date native symbol filters, true cyclic Markov marginals, and three-channel covariance by transfer traces."""
import math
import numpy as np
from itertools import product
from collections import defaultdict
def need(k,m):
 if not k:raise RuntimeError(m)
def ct(d,t,k):
 for i,z in [(-1,-1),(0,6),(1,-1)]:d[t+i]+=z*k
def run():
 n=5;J=np.ones((n,n))/n
 p0=np.eye(n)[[2,0,1,4,3]];p1=np.eye(n)[[3,2,4,0,1]];P=.58*p0+.26*p1+.16*J
 need(np.linalg.norm(P@P.T-P.T@P)>1e-2,'nonnormal check')
 Z=np.exp(2j*np.pi*np.arange(n)/n)
 def ex(obs,m=None):
  co=defaultdict(int)
  for t,v in obs.items():co[t if m is None else t%m]+=v
  ks=sorted(k for k,v in co.items() if v%n);A=np.eye(n,dtype=complex)
  if not ks:return 1.
  for i,t in enumerate(ks):
   A=A * Z[None,:]**(co[t]%n)
   if i+1<len(ks):A=A@np.linalg.matrix_power(P,ks[i+1]-t)
  if m is None:return A.sum()/n
  return np.trace(A@np.linalg.matrix_power(P,m-ks[-1]+ks[0]))/np.trace(np.linalg.matrix_power(P,m))
 def line(items):
  c=[defaultdict(int) for _ in range(3)]
  for i,t,k in items:ct(c[i],t,k)
  return math.prod(ex(w) for w in c)
 def cyc(items,m):
  c=defaultdict(int)
  for t,k in items:ct(c,t,k)
  return ex(c,m)
 cc=0; magnitude=[0.0]*3
 for m,d in [(701,177),(689,240)]:
  for k,l in [(1,-1),(1,1),(2,1),(-1,2)]:
   for h in range(-4,5):
    one=[(1,0,k),(0,0,-k)]
    for s,sec in [(0,[(1,h,l),(0,h,-l)]),(1,[(2,h,l),(1,h,-l)]),(-1,[(0,h,l),(2,h,-l)])]:
     t=h+s*d;exact=cyc([(d,k),(0,-k),(t+d,l),(t,-l)],m)-cyc([(d,k),(0,-k)],m)*cyc([(d,l),(0,-l)],m)
     pred=line(one+sec)-line(one)*line(sec);cc+=1;magnitude[{0:0,1:1,-1:2}[s]]=max(magnitude[{0:0,1:1,-1:2}[s]],abs(pred))
     need(abs(exact-pred)<1e-11,'incorrect three-channel cyclic orientation')
 need(min(magnitude)>1e-5,'insensitive cross comparisons')
 g=12;Pg=np.linalg.matrix_power(P,g);R=2*Pg-J;need(R.min()>=0 and np.linalg.norm(R.sum(1)-1)<1e-13 and np.max(np.abs((R+J)/2-Pg))<1e-15,'regenerative skeleton')
 dep=0
 for m in (31,49,76):
  for d in range(1,m):
   for L in (1,2,3):
    off={j%m for j in range(-L,1)}|{(d+j)%m for j in range(-L,1)}
    adj={(i-j)%m for i in off for j in off}
    cap={(k+j)%m for k in (0,d,-d) for j in range(-L,L+1)}
    need(adj<=cap and len(adj)<=3*(2*L+1),'wrapped bounded degree');dep+=1
 return cc,dep
def truejets():
 # Directly sample the genuine symbol g(Q,(-3Q+q)/4) on the side-four torus: frequencies
 # (4k−3,1) detect exactly coefficient g_{k,1}. Full sampled grid avoids an 8/9 Nyquist alias.
 L=160;Q=(np.arange(L)*4/L)[:,None];q=(np.arange(L)*4/L)[None,:];p=(-3*Q+q)/4
 alpha=math.atan2(4,-3);r=lambda u:(1-np.cos(14*np.pi*u))*(1+np.cos(2*np.pi*u))
 G=np.cos(14*np.pi*Q)+r(Q)/10+r(Q)*np.sin(2*np.pi*Q)/100 +r(Q+.5)*np.cos(2*np.pi*p-alpha)/100-.1
 for k,c in [(0,1/200),(1,-1/400)]:
  got=(G*np.exp(-2j*np.pi*((k-.75)*Q+q/4))).mean()
  need(abs(got-c*np.exp(-1j*alpha))<1e-12,'incorrect physical Fourier jet phase')
 ct=0
 for n in (11,21,31,41,43,75):
  for a,b,ell in product(range(-n,n+1),range(-n,n+1),range(-3,4)):
   if (-3*a+b+ell*n)%(4*n)==0 and (a+b+ell*n)%(4*n)==0:need(a%n==b%n==0,'undetected nonintegral sheet')
   ct+=1
 # Strict two-sided hyperbolic bounded run, all nonzero torus lattice states.
 longest=0;ors=0
 for n in (41,101,181,307):
  seen=set()
  for a,b in product(range(n),repeat=2):
   if (a,b) in seen or a==b==0:continue
   ins=[];w=(a,b)
   while w not in seen:
    seen.add(w);x,y=w;ins.append(max(min(x,n-x),min(y,n-y))<n/100);w=(y,(6*y-x)%n)
   need(not all(ins),'nonzero homogeneous exactly localized')
   streak=0
   for v in ins+ins:
    streak=streak+1 if v else 0;longest=max(longest,streak)
   ors+=1
  need(longest<3*math.log(n),'nonzero grid orbit unrealistically trapped')
 return ct,ors,longest
if __name__=='__main__':
 cc,dep=run();ct,ors,mx=truejets()
 print(f'PASS {cc} separated true cyclic vs three oriented stationary covariances, including nonzero cross channels; {dep} cyclic dependency neighborhoods; regeneration. Two actual symbol HJ coefficients, {ct} image-sheet phase exclusions; {ors} nonzero homogeneous lattice orbits, longest subthreshold streak {mx}.')
