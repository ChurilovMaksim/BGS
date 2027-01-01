#!/usr/bin/env python3
"""Independent finite exact polynomial Fock implementation, plus true U(N) Casimirs and continuous tilted-score tests."""
if not __debug__: raise RuntimeError('optimized execution is not auditable')
from fractions import Fraction as F
import math,itertools,functools,json
import numpy as np
from scipy.special import factorial
from scipy.linalg import det
S=5;zero=(0,)*(2*S)
def req(b,s):
 if not b: raise ArithmeticError(s)
def plus(*aa):
 w={}
 for a,k in aa:
  for e,v in a.items():w[e]=w.get(e,0)+k*v
 return {e:v for e,v in w.items() if v}
def prod(a,b):
 z={}
 for e,v in a.items():
  for f,w in b.items():
   h=tuple(x+y for x,y in zip(e,f));z[h]=z.get(h,0)+v*w
 return {e:v for e,v in z.items() if v}
def parts(n,k=999):
 if n==0:yield ()
 for i in range(min(n,k),0,-1):
  for p in parts(n-i,i):yield (i,)+p
@functools.lru_cache(None)
def h(n,k):
 if n<0:return {}
 a={}
 for p in parts(n):
  ee=[0]*(2*S)
  if p and p[0]>S:continue
  for j in p:ee[k*S+j-1]+=1
  z=math.prod(j**p.count(j)*math.factorial(p.count(j)) for j in set(p));a[tuple(ee)]=F(1,z)
 return a
@functools.lru_cache(None)
def schur(p,k):
 res={};l=len(p)
 for v in itertools.permutations(range(l)):
  w={zero:F(1)}
  for i,j in enumerate(v):w=prod(w,h(p[i]-i+j,k))
  nor=sum(i<j and v[i]>v[j] for i in range(l) for j in range(l));res=plus((res,1),(w,(-1)**nor))
 return res
def wick(P):
 yy={}
 for e,v in P.items():
  for rr in itertools.product(*(range(1+min(e[j],e[S+j])) for j in range(S))):
   f=list(e);b=v
   for j,r in enumerate(rr):
    b*=(-j-1)**r*math.comb(e[j],r)*math.comb(e[S+j],r)*math.factorial(r)
    f[j]-=r;f[S+j]-=r
   a=tuple(f);yy[a]=yy.get(a,0)+b
 return {e:v for e,v in yy.items() if v}
def old(P,i,add):
 w={}
 for e,v in P.items():
  g=list(e)
  if add>0:g[i]+=1
  elif e[i]:g[i]-=1;v*=e[i]
  else:continue
  w[tuple(g)]=v
 return w
def cr(P,j):return plus((old(P,j,1),1),(old(P,(j+S)%(2*S),-1),-(j%S+1)))
def cut(P,k):
 w={}
 for i in range(1,S):
  for j in range(1,S-i+1):
   a=i-1+k*S;b=j-1+k*S;c=i+j-1+k*S
   w=plus((w,1),(cr(cr(old(P,c,-1),b),a),i+j),(cr(old(old(P,b,-1),a,-1),c),i*j))
 return w
kap=lambda p:sum(a*(a+1-2*(l+1)) for l,a in enumerate(p))
ne=nx=nc=nm=0;worst=0.;control=np.random.default_rng(413130)
for d in range(S+1):
 for aa in range(d+1):
  for p,q in itertools.product(parts(aa),parts(d-aa)):
   W=wick(prod(schur(p,0),schur(q,1)));ka,kb=kap(p),kap(q);plusc=cut(W,0);minusc=cut(W,1)
   req(plusc==plus((W,ka)) and minusc==plus((W,kb)),'exact Wick-Casimir on both arbitrary edges')
   for m in (-3,-1,0,1,2):
    Q={e:v*(sum((j+1)*(e[j]-e[S+j]) for j in range(S))) for e,v in W.items()};qq=plus((Q,1))
    w=plus((plusc,1),(minusc,1),(qq,2*m));delta=ka+kb+2*m*(2*aa-d)
    req(w==plus((W,delta)),'full determinant cross sign; oriented observables')
    ne+=1
    # True finite matrix Casimir and genuinely evaluated rational character via Weyl alternant.
    for n in (11,15):
     lam=np.array(list(p)+[0]*(n-len(p)-len(q))+[-b for b in reversed(q)],int)+m
     c=F(sum(int(x)*(int(x)+n+1-2*(j+1)) for j,x in enumerate(lam)),n)
     req(c==m*m+d+F(delta,n),'genuine finite-N normalized Casimir')
     for t in (.05,.22,.71):
      b=t*delta/(2*n);raw=math.exp(-t*float(c)/2);ideal=math.exp(-t*(m*m+d)/2)
      for r in (1,3,7):
       trunc=ideal*sum((-b)**k/math.factorial(k) for k in range(r))
       req(abs(raw-trunc)<=ideal*math.exp(abs(b))*abs(b)**r/math.factorial(r)+5e-14,'uniform true multiplier Taylor tail');nc+=1
     if m in (-1,0,1):
      a=(np.arange(n)+control.uniform(-.16,.16,n))*2*np.pi/n;z=np.exp(1j*a);pw=np.array([sum(z**j) for j in range(1,S+1)]);qs=np.r_[pw,pw.conj()]
      pred=np.prod(z)**m*sum(float(v)*np.prod(qs**np.array(e)) for e,v in W.items());actual=det(z[:,None]**(lam+np.arange(n-1,-1,-1)))/det(z[:,None]**np.arange(n-1,-1,-1))
      req(abs(pred-actual)<2e-10,'actual independent U(N) Weyl coefficient in physical input');nx+=1
# Exact scalar planted conjugation with nonzero noncircular-direction means; differentiate Gaussian times polynomial analytically.
for v in (.04,.15,.61,.92):
 for mu in (.24+.5j,-.9+.3j):
  for _ in range(8):
   u=complex(*control.normal(size=2));z=mu+np.sqrt(v)*u
   for h,k in ((0,0),(2,0),(1,3),(3,2)):
    P=(u**h)*(u.conjugate()**k);du=h*(u**(h-1))*u.conjugate()**k if h else 0;db=k*u**h*u.conjugate()**(k-1) if k else 0
    dz=(z.conjugate()-(z-mu).conjugate()/v)*P+du/np.sqrt(v)
    bc=z*P-((z-(z-mu)/v)*P+db/np.sqrt(v))
    req(abs(dz-(mu.conjugate()*P+(du-(1-v)*u.conjugate()*P)/np.sqrt(v)))<2e-10,'annihilator score under planted law')
    req(abs(bc-(u*P-db)/np.sqrt(v))<2e-10,'creator score under planted law')
    nm+=2
# Charge overshoots, mixed tall and label budgets, and positivity of exact phase-shift envelope.
ng=0;epss=[F(x,1000) for x in (1,7,30,50,59,62)]
for e in epss:
 req(F(3,4)+3*e<1-e and F(1,2)+3*e<1-e and 4*e<1 and 2*e<F(1,4) and 10*e<1,'simultaneous tail & score budget')
 for j in range(1,23):
  roots=np.exp(1j*np.linspace(0,2*np.pi,2048,endpoint=False));cmd=((roots.real+1.15)*2*np.pi/700)
  z=roots*np.exp(1j*cmd)
  req(np.mean(abs(z**j-roots**j))<=4*np.pi*j/700*1.08+1e-14,'sample-correlated rotation is still bounded by integrated fixed-angle derivative');ng+=1
print(json.dumps(dict(status='PASS; finite algebra, exact true characters and independent planted derivative',wick_two_alphabet_labeled_checks=ne,true_U_character_evaluations=nx,actual_heat_taylor_remainders=nc,pointwise_complex_derivative_conjugations=nm,dependent_small_angle_controls=ng),indent=2))
