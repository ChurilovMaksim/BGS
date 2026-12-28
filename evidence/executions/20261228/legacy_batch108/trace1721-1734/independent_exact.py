"""Independent bounded exact QA for TRACE1721,1722,1730--34; analytic proofs reviewed separately."""
from fractions import Fraction as F
from math import factorial
from collections import Counter
import random
def ck(x):
 if not x: raise ArithmeticError("guard failed")
p=41
# Independent primitive stationary-root counts for all h mod p^2 on selected coefficients.
root_cases=0
for A,B in [(1,0),(0,1),(p,1),(1,p),(1,1),(1,-1),(4,-4),(2,3)]:
 q=p*p
 # map unit root to h by solving A u² + h u -B=0
 root=Counter((B*pow(u,-1,q)-A*u)%q for u in range(1,q) if u%p)
 for h in range(q):
  r=root[h]
  if A%p==0 or B%p==0:ck(r<=1)
  else:
   D=(h*h+4*A*B)%q
   # squared inequality avoids sqrt
   d=2 if D==0 else (1 if D%p==0 else 0)
   ck(r*r<=4*p**d)
  root_cases+=1
# Exact lower for tapered scalar sums and c_beta margin.
taper=0
for J in range(4,1301):
 a=[min(j,J-j) for j in range(J+1)]
 ck(J*J*sum((a[j]-a[j-1])**2 for j in range(1,J+1))<=64*sum(x*x for x in a))
 taper+=1
ck(F(34,p**3)+F(51,10**8)<F(5,10000))
ck(F(1,100)*F(2223,1000)**2<F(5,100))
ck(F(336,10)<34*F(2223,1000))
# Exact resonance variance/clock thresholds.
sig=F(1650797,4000000); kap=F(55,41); a=2*kap*sig
ck(a==F(18158767,16400000));ck(F(5,4)<kap<F(7,4));ck(4/a==F(65600000,18158767))
# Contour residual constants, conservative quadratic margin.
g_beta=F(8,10**12); eta=F(1,10**20)
ck(F(1,5)-2*10**5*g_beta-30000*eta-2*10**6*g_beta*g_beta>F(1,10))
# A second independent finite reconstruction of the conductor 41 gap uses a tight Machin interval.
def altatan(x,last):return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(last+1))
lo=16*altatan(F(1,5),15)-4*altatan(F(1,239),14)
hi=16*altatan(F(1,5),14)-4*altatan(F(1,239),15)
ck(lo<hi and F(314159,100000)<lo and hi<F(314160,100000))
def cos_poly(x,last):return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(last+1))
Clo=[];Chi=[]
for d in range(21):
 Clo.append(cos_poly(2*hi*d/p,9));Chi.append(cos_poly(2*lo*d/p,10))
ck(all(x<=y for x,y in zip(Clo,Chi)))
R=lambda b:{0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
g={}
for b in range(-9,10):
 for c in [-1,0,1]:
  xy=(2000*(abs(b)==7)+100*R(b)-400*(b==0),5*(R(b+1)-R(b-1))) if c==0 else (-3*(-1 if b%2 else 1)*R(b),-4*c*(-1 if b%2 else 1)*R(b))
  if xy!=(0,0):g[b,c]=xy
T=lambda a: (3*a[0]+2*a[1],4*a[0]+3*a[1])
weights={v:x*x+y*y for v,(x,y) in g.items()}
for u,(x,y) in g.items():
 v=T(u)
 if v in g:
  a,b=g[v];weights[v]+=2*(a*x+b*y)
ck(all(w>0 for w in weights.values()));ck(sum(weights.values())==6603188)
hist=Counter()
orbit=set()
for sign in [-1,1]:
 v=(sign*19,0)
 for _ in range(5):orbit.add(tuple(x%p for x in v));v=T(v)
ck(len(orbit)==10)
for v,w in weights.items():
 for _ in range(5):
  hist[(v[0]%p,v[1]%p)]+=w;v=T(v)
S=5*sum(weights.values())
minlo=F(10);maxhi=F(0);other=F(0)
for i in range(p):
 for j in range(p):
  if i==j==0:continue
  c=Counter()
  for (x,y),w in hist.items():
   d=(x*j-y*i)%p;c[min(d,p-d)]+=w
  L=sum(Clo[d]*w for d,w in c.items())/S;H=sum(Chi[d]*w for d,w in c.items())/S
  if (i,j) in orbit:
   minlo=min(minlo,sig*(1-H));maxhi=max(maxhi,sig*(1-L))
  else:other=max(other,H)
ck(F(68170,10**6)<minlo<=maxhi<F(68172,10**6));ck(other<F(786,1000))
# Growing-degree critical exponents (parameter exponent a < 1/16).
for a0 in [F(1,1000),F(1,24),F(1,17),F(999,16000)]:
 ck(all(v<0 for v in [2*a0-1,3*a0-F(1,2),4*a0-F(1,4),2*a0-F(1,8),2*a0-F(1,4)]))
print(dict(root_cases=root_cases,taper_cases=taper,conductor_labels=p*p-1,lambda_lower=float(minlo),lambda_upper=float(maxhi),runner_upper=float(other),native_seed_count=len(g)))
