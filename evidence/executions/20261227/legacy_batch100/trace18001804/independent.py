if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter,deque
from itertools import product, permutations,combinations
from math import comb,factorial
# 1800 strict margins with rational square-root enclosures
lo,hi=F(1414213562373095,10**15),F(1414213562373096,10**15)
assert lo*lo<2<hi*hi
lam=3+2*lo
assert F(51,100)<(1-1/lam)*F(3,4)
assert (1-1/lam)-F(51,100)>F(1,4)
assert lam-1-F(51,100)>F(1,4)
# Layer cake exact finite rational example whose operator is a contraction:
# a signed two by two Hadamard block, weights respecting both edges.
for k in range(1,10):
 for x,y in product(range(-5,6),repeat=2):
  c=F(k);d=c/2
  assert d*d*((F(x+y,2))**2+(F(x-y,2))**2)<=c*c*(x*x+y*y)
# 1801 actual carrier support isolation, orbit arithmetic, two dated source path
C=lambda v:(3*v[0]+2*v[1],4*v[0]+3*v[1])
Ci=lambda v:(3*v[0]-2*v[1],-4*v[0]+3*v[1])
assert [(a,b) for a,b in product(range(-9,10),range(-1,2)) if (2*a*a-b*b)%41==39]==[(-9,0),(9,0)]
for n in (1,2,3):
 N=41**n; a=(9,0);v=a;orb=set()
 while v not in orb:
  orb.add(v);v=tuple(x%N for x in C(v))
 assert len(orb)==5*41**(n-1) and v==a
 assert tuple(-x%N for x in a) not in orb
 assert (9*C(a)[1])%41 !=0
# Lie graph on unit-step label coordinates incl composite odd 9,25.
for N in (3,9,25,41):
 S={(1,0),(N-1,0),(0,1),(0,N-1)};q=deque(S)
 while q:
  x,y=q.popleft(); nb=[]
  if y:nb.extend([((x+1)%N,y),((x-1)%N,y)])
  if x:nb.extend([(x,(y+1)%N),(x,(y-1)%N)])
  for z in nb:
   if z not in S:S.add(z);q.append(z)
 assert len(S)==N*N-1 and (0,0) not in S
# 1802 Catalan leading ratio; each transposition may merge/split only.
def cyc(p):
 S=set();c=[]
 for i in range(len(p)):
  if i not in S:
   j=i;n=0
   while j not in S:S.add(j);n+=1;j=p[j]
   c.append(n)
 return c
def cat(k):return comb(2*k,k)//(k+1)
def p0(p):
 q=1
 for n in cyc(p):q*=cat(n-1)
 return q
count=0
for r in range(2,7):
 for p in permutations(range(r)):
  for i,j in combinations(range(r),2):
   z=list(p);z[i],z[j]=z[j],z[i];assert abs(len(cyc(p))-len(cyc(z)))==1
   assert p0(z)<=r**8*p0(p);count+=1
# 1803 independent repeated-mismatch completion on small complete assignments.
def defect(a,b):return len(a)-sum((Counter(a)&Counter(b)).values())
completion=0
for r,d in ((1,1),(2,1),(2,2),(3,1),(3,2)):
 R=r+d
 for A,B in product(product(range(2),repeat=R),repeat=2):
  if Counter(A)!=Counter(B):continue
  for sig in permutations(range(R)):
   if not all(A[i]==B[sig[i]] for i in range(R)):continue
   kept={i:sig[i] for i in range(r) if sig[i]<r}
   aa=[i for i in range(r) if i not in kept];bb=[j for j in range(r) if j not in kept.values()]
   for label in (0,1):
    for i,j in zip([i for i in aa if A[i]==label],[j for j in bb if B[j]==label]):
     kept[i]=j;aa.remove(i);bb.remove(j)
   kept.update(zip(aa,bb));alpha=tuple(kept[i] for i in range(r));assert len(set(alpha))==r
   assert sum(A[i]!=B[j] for i,j in enumerate(alpha))==defect(A[:r],B[:r])
   assert sum(sig[i]!=(alpha[i] if i<r else i) for i in range(R))<=2*d;completion+=1
# 1804 even winding torsion annihilator and exact fixed-point parity.
L=lambda s:(3*s[0]-4*s[1],-2*s[0]+3*s[1])
for s in product([F(0),F(1,2)],repeat=2):
 assert all(x.denominator==1 for x in (2*s[0]+4*s[1],2*s[0]+2*s[1]))
 assert all((a-b).denominator==1 for a,b in zip(L(s),s))
 if s!=(0,0):assert (7*s[0]).denominator==2 or s[1].denominator==2
assert 7*F(1,1000)+585*F(1,10**80)<F(1,100)
print('PASS independent layer-cake, isolated orbit and Lie graph, Catalan transpositions',count,'repeated completion',completion,'and torsion guards')
