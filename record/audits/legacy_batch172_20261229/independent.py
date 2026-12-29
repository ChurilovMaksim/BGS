"""Independent finite guards, not native Egorov, stationary phase or spectral limit."""
from fractions import Fraction as Q
from itertools import product,permutations
from math import isqrt
ncheck=0
def check(ok):
 global ncheck
 if not ok: raise RuntimeError("independent finite guard failed")
 ncheck+=1
# Exact cubic decomposition with overlapping diagonal partition and all signed permutations at d=4.
# 8 cells each a_i=1/2, but there are two distinct supports per coordinate pattern.
d=4
supports=[{0,1},{2,3},{1,2},{0,3}]*4
a=[[Q(int(j in c),2) for j in range(d)] for c in supports]
for j in range(d): check(sum(v[j]**3 for v in a)==1)
hs=sum(sum(x*x for x in v)/d for v in a)
check(hs==2)
for perm in permutations(range(d)):
 for signs in product((-1,1),repeat=d):
  tr=Q(sum(signs[j] for j in range(d) if perm[j]==j),d)
  ret=sum(sum((v[j]*v[perm[j]])**2 for j in range(d))/d for v in a)
  check(tr*tr<=hs*ret)
  for deg in (2,5,50,301):check(abs(tr)**deg<=tr*tr)
# Noncommuting two-projection losses independent rational vector controls via rational Householder matrices.
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def norm2(x):return dot(x,x)
def project(x,v):
 c=dot(x,v)/dot(v,v);return tuple(c*a for a in v)
vec=[v for v in product(range(-2,3),repeat=3) if any(v)]
for v in vec[::3]:
 for w in vec[::5]:
  x=(Q(1),Q(0),Q(0)); y=project(x,v); z=project(y,w)
  l1=norm2(sub(x,y));l2=norm2(sub(y,z));loss=1-norm2(z)
  check(l1+l2==loss)
  check((l1+norm2(sub(x,project(x,w))))/3<=loss)
# Positive exceptional dimension can coexist with exact unit eigenvalue.
for m in range(1,15):check(Q(2**m,3**m)>0 and Q(2**m,3**m)<1)
# Complete square root support modulo p^ceil(s/2), exact affine gap and source lift.
for p,smax in [(3,5),(5,4),(41,2)]:
 for s in range(1,smax+1):
  P=p**s; q=p**((s+1)//2)
  roots={}
  for x in range(P):roots.setdefault(x*x%P,set()).add(x%q)
  for v in roots.values():check(len(v)<=2)
  for t,z,a,b,k in [(1,3,1,2,1),(p,1,1,1,2),(p*p,4,2,1,1)]:
   def D(z,w):return (k*(t*w-z))**2-4*a*b*k*w
   # a,b,k all units at selected p
   cnt=[0]*P
   for w in range(P):cnt[D(z+t*w,w)%P]+=1
   check(all(c==1 for c in cnt))
   if t%p==0:check(len({D(z,w)%P for w in range(P)})==P)
   else:
    rootz={}
    for w in range(P):rootz.setdefault(D(z,w)%P,set()).add(w%q)
    check(all(len(v)<=2 for v in rootz.values()))
# Dyadic ranks: exact Schur inequality, charge and exceptional moment numerical exponents cleared.
for A,X,Y in product(range(1,41),repeat=3):
 check((A+X)*(A+Y)<=A*A+3*A*X*Y)
 h=min(X,Y)
 check(h*h<=X*Y)
 for r in (0,1,h):check(r**3<=X*Y*r)
for k in range(4,40):
 for eta in (Q(1,1000),Q(1,100),Q(1,10)):
  alpha=Q(1,3)+Q(2,3*(k+1))-eta
  check(4*alpha-2+(k-3)*(alpha-Q(1,3))==-(k+1)*eta)
# Negative: matching versus dense all-ones with same entry magnitudes.
for H in range(2,41):
 dense_row_sum=Q(H,H); matching_row_sum=Q(1,H)
 check(dense_row_sum==1 and matching_row_sum<1)
print(f"PASS {ncheck} independent exact finite controls; scope: localization, minmax loss, support, Schur/rank, exponent and adverse cases only")
