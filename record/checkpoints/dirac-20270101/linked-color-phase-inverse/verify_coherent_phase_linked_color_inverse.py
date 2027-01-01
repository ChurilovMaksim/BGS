#!/usr/bin/env python3
"""Independent exact Gaussian-rational permutation arithmetic plus bounded phase tests."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from dataclasses import dataclass
from math import factorial,sqrt
import cmath,random,json,collections
rng=random.Random(2749)
@dataclass(frozen=True)
class Z:
 a:Q=Q(0);b:Q=Q(0)
 def __post_init__(self):
  object.__setattr__(self,"a",Q(self.a));object.__setattr__(self,"b",Q(self.b))
 def __add__(x,y):
  if not isinstance(y,Z):y=Z(Q(y))
  return Z(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return Z(-x.a,-x.b)
 def __sub__(x,y):return x+-y
 def __mul__(x,y):
  if not isinstance(y,Z):y=Z(Q(y))
  return Z(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
 __rmul__=__mul__
 def inv(x):
  d=x.a*x.a+x.b*x.b
  return Z(x.a/d,-x.b/d)
 def pow(x,n):
  if n<0:return x.inv().pow(-n)
  a=Z(Q(1))
  for _ in range(n):a=a*x
  return a
one=Z(Q(1))
perms={k:list(permutations(range(k)))for k in (4,6)}
def p(c,A,unit):
 s=0
 for perm in perms[len(c)]:
  w=unit
  for i,j in enumerate(perm):w=w*A[c[j]][c[i]]
  s=s+w
 return s*Q(1,factorial(len(c)))
def mix(c,Ws,unit):
 s=0
 for perm in perms[len(c)]:
  w=unit
  for i,j in enumerate(perm):w=w*Ws[i][c[j]][c[i]]
  s=s+w
 return s*Q(1,factorial(len(c)))
cnt=collections.Counter()
co=(0,0,1,1,2,2)
winding=collections.Counter()
for s in perms[6]:
 n=collections.Counter((co[j],co[i])for i,j in enumerate(s))
 r=n[0,1]-n[1,0]
 assert r==n[1,2]-n[2,1]==n[2,0]-n[0,2]
 winding[r]+=1
 cnt['permutation_balanced_winding']+=1
assert dict(winding)=={0:384,1:160,-1:160,2:8,-2:8}
for real,imag in product(range(-4,5),range(-3,4)):
 R=Z(Q(real,2),Q(imag,3))
 if R==Z():continue
 A=[[one,R],[one,one]]
 assert p((0,0,1,1),A,one)-one==(R-one)*(R+5)*Q(1,6)
 cnt['exact_complex_pair']+=1
 # Use arbitrary reciprocal holonomies, not only unit phase.
 A=[[one,R,one],[R.inv(),one,one],[one,one,one]]
 S=R+R.inv()
 assert p(co,A,one)-one==(S-Z(Q(2)))*(S+22)*Q(1,90)
 cnt['exact_complex_triple']+=1
# Exact root -5 and exceptional real quadratic triangle.
A=[[one,Z(Q(-5))],[one,one]]
assert p((0,0,1,1),A,one)==one and A[0][1]!=one
cnt['adverse_nonflat_pair']+=1
# Represent a+b√30, q=-11+2√30, q^-1=-11-2√30.
def qm(x,y):a,b=x;c,d=y;return (a*c+30*b*d,a*d+b*c)
q=(-11,2); inv=(-11,-2);assert qm(q,inv)==(1,0) and (q[0]+inv[0],q[1]+inv[1])==(-22,0)
assert ((-22)-2)*((-22)+22)==0 and q!=(1,0)
cnt['adverse_nonflat_reciprocal_triple']+=1
# Gaussian-rational unit phases and common/per-duration gauge checks.
unit=[one,Z(0,1),Z(-1),Z(0,-1),Z(Q(3,5),Q(4,5)),Z(Q(5,13),Q(-12,13))]
for trial in range(10):
 g=[rng.choice(unit)for _ in range(4)]
 ref=[[x*y.inv()for y in g]for x in g]
 for ij in combinations(range(4),2):
  assert p(tuple(x for x in ij for _ in range(2)),ref,one)==one;cnt['exact_unit_gauge']+=1
 for ij in combinations(range(4),3):
  assert p(tuple(x for x in ij for _ in range(2)),ref,one)==one;cnt['exact_unit_gauge']+=1
 for i,j in permutations(range(4),2):
  v=rng.choice(unit);E=[[one if x==y else rng.choice(unit) for y in range(4)]for x in range(4)]
  E[i][j]=v*g[i]*g[j].inv()
  assert mix((i,i,j,j),[ref,ref,ref,E],one)==(one+v)*Q(1,2);cnt['exact_mixed_phase']+=1
# Independent numerical stability on near-rank-one scalar transfers; no fit.
maxratio=0.
for kind in ('unit','bounded'):
 for tr in range(20):
  n=4
  a=[cmath.exp(1j*rng.uniform(-3,3))*(1 if kind=='unit' else rng.uniform(.8,1.2))for _ in range(n)]
  W=[[1+0j if i==j else a[i]/a[j]*cmath.exp((0 if kind=='unit'else rng.uniform(-.002,.002))+1j*rng.uniform(-.0025,.0025))for j in range(n)]for i in range(n)]
  eps=max([abs(p(tuple(x for x in ij for _ in range(2)),W,1+0j)-1)for ij in combinations(range(n),2)]+[abs(p(tuple(x for x in ij for _ in range(2)),W,1+0j)-1)for ij in combinations(range(n),3)])
  assert eps<=.01
  V=[[1+0j if i==j else W[i][j]/cmath.sqrt(W[i][j]*W[j][i])for j in range(n)]for i in range(n)]
  g=[V[i][0]for i in range(n)]
  for i,j in product(range(n),repeat=2):
   err=abs(W[i][j]*g[j]/g[i]-1);bound=(6 if kind=='unit'else 370)*sqrt(eps)
   assert err<=bound+1e-12;maxratio=max(maxratio,err/bound);cnt['quantitative_'+kind]+=1
for n in (10,100,1000,10000):
 t=1/n;q=cmath.exp(3j*t)
 W=[[1,cmath.exp(1j*t),cmath.exp(-1j*t)],[cmath.exp(-1j*t),1,cmath.exp(1j*t)],[cmath.exp(1j*t),cmath.exp(-1j*t),1]]
 e=abs(p(co,W,1+0j)-1)
 assert e>0 and e<10*t*t and abs(q-1)>2*t
 cnt['sharp_phase_triangle']+=1
print(json.dumps(dict(counts=dict(cnt),max_error_to_bound=maxratio,winding_counts=dict(winding),scope='exact finite complex scalar algebra; limited numerical gauge stability; no actual generic W6 kernel or BGS closure',status='PASS'),sort_keys=True))
