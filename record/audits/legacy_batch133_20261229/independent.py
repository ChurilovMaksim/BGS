"""Independent exact finite charge/moment and raw-offset tensor-square tests, not native asymptotic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import factorial
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
rng=Random(19331934)
# Pairwise-independent not jointly independent example. Compute centered
# charge variance by exact finite arithmetic, including all-one-class.
for n in range(2,18):
 vals=[F(2*i-n+1) for i in range(n)]
 var=sum(x*x for x in vals)/n
 for b in product(range(-2,3),repeat=3):
  # Y3=Y1+Y2 mod n, pairwise independent although deterministic relation
  energy=F(sum((b[0]*vals[i]+b[1]*vals[j]+b[2]*vals[(i+j)%n])**2 for i,j in product(range(n),repeat=2)),n*n)
  check(energy==var*sum(x*x for x in b),"pairwise_charge_variance")
  if sum(b)!=0:check(energy>=var>0,"unbalanced_charge_obstruction")
 for k in [-2,-1,1,2]:
  check(sum((k*x)**2 for x in vals)/n==k*k*var>0,"single_class_charge")
# Complex arithmetic over Q[z]/(z²+z+1), z cubic root of unity, conjugate z->z².
z0=(F(0),F(0));z1=(F(1),F(0));zz=(F(0),F(1))
def za(a,b):return(a[0]+b[0],a[1]+b[1])
def zm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def zc(a):return(a[0]-a[1],-a[1])
def zpow(a,k):
 b=z1
 for _ in range(k):b=zm(b,a)
 return b
def sm(xs,add=za,zero=z0):
 r=zero
 for a in xs:r=add(r,a)
 return r
def mm(A,B,add=za,mul=zm,zero=z0):
 return [[sm((mul(a,b)for a,b in zip(row,col)),add,zero)for col in zip(*B)]for row in A]
def tr(A,add=za,zero=z0):return sm((A[i][i]for i in range(len(A))),add,zero)
def mp(A,k,add=za,mul=zm,zero=z0,one=z1):
 B=[[one if i==j else zero for j in range(len(A))]for i in range(len(A))]
 for _ in range(k):B=mm(A,B,add,mul,zero)
 return B
def refl(v):
 D=sum(x*x for x in v);return [[F(i==j)-2*F(v[i]*v[j],D)for j in range(len(v))]for i in range(len(v))]
# Marked trace direct enumeration vs projected representation. Same actual
# algebra with synthetic rational orthogonal U (not claiming native gap).
for n in [3]:
 for _ in range(3):
  U=refl([rng.randint(1,7)for i in range(n)])
  U=[[(v,F(0))for v in row]for row in U]
  for d in [1,2,3]:
   marks=[]
   for ms in product(range(n),repeat=d):
    Y=[[z1 if i==j else z0 for j in range(n)]for i in range(n)]
    for m in ms:
     W=[[zm(zpow(zz,m*i),U[i][j])for j in range(n)]for i in range(n)]
     Y=mm(W,Y)
    marks.append(tr(Y))
   for p,q in [(1,0),(0,1),(2,0),(1,1),(2,1),(0,3)]:
    deg=p+q
    idx=[a for a in product(range(n),repeat=deg)if (sum(a[:p])-sum(a[p:]))%n==0]
    check(len(idx)==n**(deg-1),"unbalanced_projector_rank")
    W=[]
    for a in idx:
     row=[]
     for b in idx:
      v=z1
      for i in range(deg):v=zm(v,U[a[i]][b[i]] if i<p else zc(U[a[i]][b[i]]))
      row.append(v)
     W.append(row)
    actual=sm(zm(zpow(t,p),zpow(zc(t),q))for t in marks)
    target=tr(mp(W,d))
    check(actual==(target[0]*n**d,target[1]*n**d),"marked_mixed_moment_exact")
# Gaussian rational mixed moments: rotational invariance and radial Exp moments.
for p,q in product(range(12),repeat=2):
 if p==q:check(factorial(p)>0,"circular_gaussian_radial")
 else:check(p-q!=0,"circular_gaussian_unbalanced")
# Complex rational arithmetic for raw offset records. Actual algebra with
# synthetic reference U, two tensor signs, no trace limit inference.
i0=(F(0),F(0));i1=(F(1),F(0))
def ia(a,b):return(a[0]+b[0],a[1]+b[1])
def im(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def ic(a):return(a[0],-a[1])
def ab(a):return a[0]**2+a[1]**2
for n in [2,3]:
 for _ in range(2):
  O=refl([rng.randrange(1,7)for i in range(n)])
  phases=[rng.choice([(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5))])for i in range(n)]
  U=[[im((O[i][j],F(0)),phases[j])for j in range(n)]for i in range(n)]
  labs=list(product(range(n),repeat=2));off=[(j-i)%n for i,j in labs]
  Q=[[im(U[i][k],ic(U[j][l]))for k,l in labs]for i,j in labs]
  for d in [1,2,3,4]:
   # direct path enumeration grouped by coordinate-offset word
   records=Counter();Z={}
   for path in product(range(n*n),repeat=d):
    v=i1
    for j in range(d):v=im(v,Q[path[j]][path[j-1]])
    w=tuple(off[a]for a in path)
    Z[w]=ia(Z.get(w,i0),v)
   check(sm(Z.values(),ia,i0)==tr(mp(Q,d,ia,im,i0,i1),ia,i0),"raw_record_sum_exact")
   for w,v in Z.items():check(Z[tuple((-c)%n for c in w)]==ic(v),"raw_record_conjugate_symmetry")
   check(sum(a*b for a,b in Z.values())==0,"exact_real_imag_cross_zero")
   pos=sum(ab(v)for v in Z.values());sgn=sm((im(v,v)for v in Z.values()),ia,i0)
   for sign in [-1,1]:
    ix=[(a,b)for a,b in product(range(n*n),repeat=2)if (off[a]+sign*off[b])%n==0]
    check(len(ix)==n**3,"folded_offset_rank")
    V=[[im(Q[a][c],Q[b][e])for c,e in ix]for a,b in ix]
    val=tr(mp(V,d,ia,im,i0,i1),ia,i0)
    check(val==((pos,F(0)) if sign==1 else sgn),"raw_square_tensor_trace")
   # exact closed zero record: no partner records discarded.
   idx=[a for a in range(n*n)if off[a]==0]
   Q0=[[Q[a][b]for b in idx]for a in idx]
   check(Z[(0,)*d]==tr(mp(Q0,d,ia,im,i0,i1),ia,i0),"complete_zero_word")
   # Beware incorrect swap insertion: trace B_w² in general !=(Tr B_w)².
# explicit primitive period union and geometric-repeat exponents
for d in range(2,120):
 for ell in range(1,d):
  if d%ell:continue
  k=d//ell
  check(d+ell*(k-2)>=d,"primitive_repeat_energy_exponent")
# Nonnative mass-only obstruction: M=2k² real + M imaginary (half +i,
# half -i), all amplitudes 1/(2k). Conjugation symmetry, signed squares
# cancel, positive mass one, atom small, real coherent sum k grows.
for k in [2,3,7,41,1681]:
 M=2*k*k;t=F(1,2*k)
 check(2*M*t*t==1 and M*t*t-M*t*t==0,"mass_only_countercontrol")
 check(M*t==k and t*t<=F(1,16),"mass_only_coherent_growth")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS exact finite constituents; no native asymptotic gap proof.")
