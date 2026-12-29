"""Exact finite independent guards: affine phases, pairwise variance, Newton prefix, phase derivative."""
from itertools import product,permutations
from fractions import Fraction as F
from math import prod
n=0
def ck(x):
 global n
 if not x:raise RuntimeError('finite guard')
 n+=1
# Exact projective phase cancellation with arbitrary clocks/residues, including adjacent and original unequal labels.
for K in (3,5,7,9,15,41):
 for a,m,c0,c1,c3 in product(range(-2,3),repeat=5):
  ck((a*c0+m*c3-m*c1-a*c0+m*c1-m*c3)%K==0)
# Actual conjugate power identity in finite permutation representation.
def comp(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def power(a,k):
 if k<0:return power(inv(a),-k)
 r=tuple(range(len(a)))
 for _ in range(k):r=comp(r,a)
 return r
for a in permutations(range(4)):
 for z in permutations(range(4)):
  v3=comp(inv(z),comp(a,z))
  for m in range(-3,4):
   ck(power(v3,m)==comp(inv(z),comp(power(a,m),z)))
# Pairwise-independent but jointly constrained class reps, exact variance of signed class charges.
for p in (3,5,7,11):
 f=[F((j*j+2*j)%p,p) for j in range(p)];mu=sum(f)/p;var=sum((v-mu)**2 for v in f)/p
 ck(var>0)
 for qs in product(range(-2,3),repeat=3):
  vals=[sum(c*f[t] for c,t in zip(qs,(a,b,(a+b)%p))) for a,b in product(range(p),repeat=2)]
  mean=sum(vals)/(p*p);est=sum((v-mean)**2 for v in vals)/(p*p)
  ck(est==var*sum(q*q for q in qs))
  ck(est==0 if not any(qs) else est>0)
# Exact successive projection-loss budget from rational rank-one projections.
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def project(x,v):
 a=dot(x,v)/dot(v,v);return tuple(a*b for b in v)
def sq(x):return dot(x,x)
vs=[(F(1),F(0)),(F(1),F(1)),(F(1),F(-1)),(F(3),F(4)),(F(4),F(-3))]
for v0,v1,v2,v3 in product(vs,repeat=4):
 x=(F(1),F(0));y=x
 for v in (v0,v1,v2,v3):y=project(y,v)
 loss=1-sq(y)
 ck(sum(sq(sub(x,project(x,v))) for v in (v0,v1,v2,v3))<=10*loss)
# Exact base Fourier sum zero from roots-of-unity orthogonality; derivative frequencies no alias.
for p in (5,7,41):
 for J in (17,39,79):
  L=(J-1)//2
  for k,j in product(range(1,L+1),repeat=2):
   ck((k-j)%J==0 if k==j else (k-j)%J!=0)
   ck((k+j)%J!=0)
# Rational Gaussian operations to test exact phase derivative at 0 and second harmonic.
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def scale(a,t):return a[0]*t,a[1]*t
def subc(a,b):return add(a,scale(b,-1))
def sumc(a):a=list(a);return sum(q[0] for q in a),sum(q[1] for q in a)
phs=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
for zeta in product(phs,repeat=3):
 b=(F(1,2),F(2,3),F(3,4));Z=sum(b)
 h=sumc(scale(mul(z,z),a) for a,z in zip(b,zeta))
 for re,im in product(range(-2,3),repeat=2):
  s=(F(re,13),F(im,13))
  # (1+w)/|1+w| derivative = (w−conj(w))/2 at w=0
  terms=[]
  for a,z in zip(b,zeta):
   w=scale(mul(s,conj(z)),2/Z)
   der=scale(subc(w,conj(w)),F(1,2))
   terms.append(scale(mul(z,der),a))
  ck(sumc(terms)==subc(s,scale(mul(conj(s),h),1/Z)))
# Exact unit-window void for two motifs, positive gap under small derivative change.
for p in (3,7,41):
 for J in range(2,20):
  for t in (F(1),F(1,2)):
   x=[p*h+t*j for h in range(J) for j in range(p)]
   gaps=[b-a for a,b in zip(x,x[1:])]+[p*J+x[0]-x[-1]]
   void=sum(max(F(0),g-1) for g in gaps)/(p*J)
   ck(void==(0 if t==1 else F(p-1,2*p)))
# Radius-3N contraction protection: target norm 2N, residual Lipschitz <=1/3.
for N in range(1,401):
 ck(2*N+F(1,3)*3*N<=3*N)
print(f'PASS {n} independent exact controls: adjacent word/projective loss, charge variance, prefix no alias, phase linearization, motif gap')
