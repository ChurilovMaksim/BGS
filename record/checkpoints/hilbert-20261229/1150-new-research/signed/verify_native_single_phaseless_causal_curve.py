"""Finite exact Laurent/phaseless countermodels; independent meromorphic Fourier evaluation.
The optional nonalgebraic Fourier checks use 65 decimal digits. No asymptotic inference from these controls."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
from dataclasses import dataclass
import json
import mpmath as mp
C=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    C[s]+=1
@dataclass(frozen=True)
class Z:
    x:Q=Q(0)
    y:Q=Q(0)
    def __add__(s,t):return Z(s.x+t.x,s.y+t.y)
    def __sub__(s,t):return s+(-t)
    def __neg__(s):return Z(-s.x,-s.y)
    def __mul__(s,t):return Z(s.x*t.x-s.y*t.y,s.x*t.y+s.y*t.x)
    def __truediv__(s,t):
        u=s*t.bar();n=t.x**2+t.y**2
        return Z(Q(u.x)/n,Q(u.y)/n)
    def bar(s):return Z(s.x,-s.y)
    def __pow__(s,n):
        if n<0:return ONE/(s**(-n))
        if n==0:return ONE
        return s*(s**(n-1))
ONE=Z(Q(1));I=Z(Q(0),Q(1));O=Z()
def zz(x=0,y=0):return Z(Q(x),Q(y))
def f(z,sites,marks,a,p=2):
    return sum((v*(a+I*(z-x))**(-p) for x,v in zip(sites,marks)),O)
def symbolic_J(z,sites,marks,a):
    # Independent rational numerator/denominator after clearing all factors.
    w=[a+I*(z-x) for x in sites];v=[a-I*(z-x) for x in sites]
    def prod0(ls):
        ans=ONE
        for u in ls:ans=ans*u
        return ans
    bl=sum((m*prod0([o**2 for l,o in enumerate(w) if l!=j]) for j,m in enumerate(marks)),O)
    br=sum((m.bar()*prod0([o**2 for l,o in enumerate(v) if l!=j]) for j,m in enumerate(marks)),O)
    return bl*br,prod0([o**2 for o in w+v])
for a0 in (1,2,3):
 a=zz(a0)
 for k in (1,2,3,4):
  sites=[zz(j*j-2) for j in range(k)]
  for b in range(3):
   marks=[zz(1+j+b,2+b*j) for j in range(k)]
   for x,m in zip(sites,marks):
    p=x+I*a
    num,den=symbolic_J(p,sites,marks,a)
    other=ONE
    for y in sites:
        if y!=x:other=other*(a+I*(p-y))**2
        other=other*(a-I*(p-y))**2
    ck(den==O and num!=O and -num/other==-m*f(p.bar(),sites,marks,a).bar(),
       'exact-double-intensity-pole-coefficient')
   for j in range(2,7):
    t=zz(Q(1,j));v=f(t,sites,marks,a);num,den=symbolic_J(t,sites,marks,a)
    ck(num/den==v*v.bar() and (num/den).y==0 and (num/den).x>0,'one-sided-rational-intensity-samples')
    v2=f(t,sites,[I*u for u in marks],a)
    ck(v2*v2.bar()==num/den,'global-phase-not-needed')
   # Force exact full (order-two) reflected cancellation on a nonzero atom. m0 fixed =1, solve two complex equations.
 if True:
  xs=list(map(zz,(0,1,-1)));opp=-I*a
  q=[a+I*(opp-x) for x in xs]
  l=[v**(-2) for v in q];d=[v**(-3) for v in q]
  det=l[1]*d[2]-l[2]*d[1]
  m1=((-l[0])*d[2]+l[2]*d[0])/det;m2=((-d[0])*l[1]+l[0]*d[1])/det
  mm=[ONE,m1,m2]
  ck(all(y!=O for y in mm) and f(opp,xs,mm,a)==O and f(opp,xs,mm,a,3)==O and f(opp,xs,mm,a,4)!=O,
     'without-Gaussian-genericity-whole-upper-pole-can-disappear')
# Exact overlap/purity budget under a single uniform finite grid origin; arbitrary multiplicities.
for N in (5,8,11,16,19):
 for j in range(6):
  pts=[(i*i+3*j*i+j)%N if j%2 else (0 if i<N-j else i%N) for i in range(N)]
  g=[((v+2)*(v+3+j))%7-3 if v<=3 else 0 for v in range(N)]
  h=[((v*v+3*j+1)%9)-4 if v<=4 else 0 for v in range(N)]
  A=[[g[(x-o)%N] for x in pts] for o in range(N)]
  B=[[h[(x-o)%N] for x in pts] for o in range(N)]
  vv=[sum(q*q for q in v) for v in A];ww=[sum(q*q for q in v) for v in B]
  ck(sum(vv)==N*sum(q*q for q in g),'common-origin-first-variance-is-position-independent')
  ov=sum(abs(sum(x*y for x,y in zip(v,w))) for v in A for w in B)
  ck(ov<=N*sum(map(abs,g))*sum(map(abs,h)),'origin-cross-overlap-rank-free')
  for L in (3,15,40):
   sq=sum(sum(x*y for x,y in zip(v,w))**2 for i,v in enumerate(A) for k,w in enumerate(B) if vv[i]<=L and ww[k]<=L)
   ck(sq<=L*ov,'truncated-integrated-Wick-covariance')
# Saturated support mass against genuine hidden multiplicity; each finite concentrated location has a mark variance m.
for m in product(range(4),repeat=5):
 red=sum(v>0 for v in m);tot=sum(m);ex=tot-red
 ck(ex==sum(max(0,v-1) for v in m) and ((tot<=red)==(max(m)<=1)),'pointwise-support-intensity-saturation')
for k in range(11):
 d=2**k
 ck(sum(Q(1,n) for n in range(d,2*d))>=Q(1,2),'critical-negative-Sobolev-dyadic-divergence')
# Analytic independent Fourier check: closed Cauer sinc pole sum against truncated sum of strictly positive clock terms.
mp.mp.dps=65
for N in (3,9,41,83):
 for a in (mp.mpf('.7'),mp.mpf('1.5')):
  for t in (mp.mpf(0),mp.mpf('.31'),mp.mpc('.35','.12')):
   for x in (mp.mpf(0),mp.mpf(N)/3):
    w=t-x;q=mp.exp(-2*mp.pi*(a+1j*w)/N);M=int(mp.ceil(32*N/(a-mp.im(t))))
    direct=mp.fsum((4*mp.pi**2/N**2)*h*q**h for h in range(1,M+1))
    closed=-(mp.pi/N)**2/mp.sin(mp.pi*(w-1j*a)/N)**2
    ck(abs(direct-closed)<mp.mpf('1e-55'),'causal-positive-clock-sign-vs-periodized-pole-sum')
    H=4
    tail=mp.fsum((mp.mpf(h)/N)**2*mp.exp(-4*mp.pi*a*h/N)/N for h in range(H*N+1,M+1))
    bound=mp.exp(-4*mp.pi*a*H)*(H**2/(4*mp.pi*a)+2*H/(4*mp.pi*a)**2+2/(4*mp.pi*a)**3)
    ck(tail<=bound,'forward-tail-safe-quantitative-l2')
print(json.dumps(dict(sorted(C.items())),indent=2))
