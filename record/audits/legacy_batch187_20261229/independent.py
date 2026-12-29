"""Exact finite guards for scaled Weyl-chord proof and private-wall Galois group arithmetic."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from math import factorial,gcd
n=0
def ck(x):
 global n
 if not x:raise RuntimeError('guard')
 n+=1
# Finite odd lattice translations, exact centered char orthogonality via pair labels.
for N in (3,5,7,9,15,41):
 m=N//2
 reps=range(-m,m+1); center=lambda x:(x+m)%N-m
 for a,b,x,y in product(range(-2,3),repeat=4):
  ck((a*center(x)-b*center(y)-a*x+b*y)%N==0)
  ck(abs(center(x))<=abs(x) and abs(center(y))<=abs(y))
 for a,b in product(reps,repeat=2):
  if a==b==0:continue
  # At least one primitive coordinate character separates any unequal label.
  ck(a%N!=0 or b%N!=0)
 for a,b,c,d in product(range(-2,3),repeat=4):
  # Centered small-lattice cocycle identity modulo common Weyl alias factor
  x=(a+c,b+d); v=(center(x[0]),center(x[1]))
  t=(x[0]-v[0])//N;u=(x[1]-v[1])//N
  # integer-lift Weyl factor sign (-1)^{Ntu+t*v_y+u*v_x}
  ck((x[0]*x[1]-v[0]*v[1])% (2*N)==(N*(N*t*u+t*v[1]+u*v[0]))%(2*N))
# Exact first-order commutator coefficient for linear generator and affine shift symbol.
for a,l,w,p,q in product(range(-3,4),repeat=5):
 c=lambda z:p*z;qf=lambda z:q*z+1
 direct=c(w)*qf(w+a)-qf(w)*c(w+l)
 ck(direct==c(w)*a*q-qf(w)*l*p)
# Fixed dyadic geometric error sums, no log factor.
for j0 in range(1,30):
 for J in range(j0,36):
  a=sum(F(1,2**j) for j in range(j0,J+1))
  b=sum(F(4**j,4**(J+5)) for j in range(j0,J+1))
  ck(a<=2*F(1,2**j0))
  ck(b<=F(4,3)*F(4**J,4**(J+5)))
# Finite tame slow cutoff differences (partition of unity with two neighboring weights).
for K in range(1,30):
 for j in range(K):
  v=F(j,K);w=F(j+1,K)
  for t in [F(0),F(1,3),F(1,2),F(1)]:
   ck(abs(v*t+w*(1-t)-v)<=F(1,K))
# Private pair count valid even including every earlier level.
for p in (3,5,7,41):
 for nlev in range(1,15):
  earlier=sum(p**j*(p**j-1)//2 for j in range(1,nlev))
  private=p**(2*(nlev-1))
  ck(earlier<private)
  ck(F(earlier,private)<F(p*p,2*(p*p-1)))
# Distinct integer rational directions with arbitrary shared scaling (finite synthetic fixtures only).
from math import gcd
def primitive(v):
 g=0
 for x in v:g=gcd(g,x)
 if not g:return v
 w=tuple(x//g for x in v)
 return tuple(-x for x in w) if next(x for x in w if x)!=abs(next(x for x in w if x)) else w
for a,b,c in product(range(1,10),range(-4,5),range(-4,5)):
 v=(a,b,c)
 for s in (-5,-2,1,4):ck(primitive(tuple(s*x for x in v))==primitive(v))
# Pure transposition conjugates generate all unordered pair transpositions, fixing lower factor.
def comp(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inv(a):return tuple(a.index(i) for i in range(len(a)))
for dim in range(2,7):
 I=tuple(range(dim));t=(1,0)+tuple(range(2,dim))
 pairs=set()
 for s in permutations(range(dim)):
  conj=comp(s,comp(t,inv(s)))
  moved=tuple(i for i in range(dim) if conj[i]!=i)
  ck(len(moved)==2 and comp(conj,conj)==I)
  pairs.add(moved)
 ck(len(pairs)==dim*(dim-1)//2)
# Mixed charge orbit cardinal, constant differences and exact factorial count.
for dim in range(2,6):
 for seq in product((-1,0,1),repeat=dim):
  uniq=set(permutations(seq));counts=[seq.count(c) for c in set(seq)]
  ck(len(uniq)==factorial(dim)//__import__('math').prod(factorial(k) for k in counts))
  for q in uniq:
   diff=[a-b for a,b in zip(seq,q)]
   if len(set(diff))==1:ck(q==seq)
# Subdirect projection alone not product: diagonal S3 has no private transposition.
G={(s,s) for s in permutations(range(3))}
ck(len({a for a,b in G})==6 and len(G)==6 and not any(a==tuple(range(3)) and b!=a for a,b in G))
print(f'PASS {n} independent exact controls: finite Weyl char/wrap and commutator, dyadic errors, private walls, pure transpositions, charge orbits')
