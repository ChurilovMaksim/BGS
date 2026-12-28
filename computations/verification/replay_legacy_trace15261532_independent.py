if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product, permutations
from math import ceil
# Affine compatibility: B^m-I = -A_m^T B^m, e.g. L=[[5,2],[2,1]]
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(a):return tuple(zip(*a))
def mi(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((F(a[1][1],d),F(-a[0][1],d)),(F(-a[1][0],d),F(a[0][0],d)))
def mv(a,x):return tuple(sum(a[i][j]*x[j] for j in range(2)) for i in range(2))
I=((1,0),(0,1)); J=((0,1),(-1,0)); L=((5,2),(2,1))
def sub(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
P=I; C=0
for m in range(1,8):
 P=mm(P,L); A=sub(P,I); B=tr(mi(P))
 assert mm(tr(A),B)==sub(I,B)
 for v in product([F(-3,7),F(0),F(4,11)],repeat=2):
  Njv=tuple(41*u for u in mv(J,v)); xi=mv(mi(sub(B,I)),Njv)
  assert tuple(-u for u in mv(B,xi))==mv(tr(mi(A)),Njv); C+=1
# Signed cycle time equation, arbitrary schedules satisfying source/target durations
for r in product(range(-2,3),repeat=3):
 for gs in product(range(3),repeat=3):
  for gamma in permutations(range(3)):
   sig=(1,2,0); pi=tuple(gamma[sig[i]] for i in range(3))
   t=(3,7,12)
   gt=tuple(r[i]-r[pi[i]]+gs[i]-t[sig[i]]+t[pi[i]] for i in range(3))
   unseen=set(range(3))
   while unseen:
    j=min(unseen); cyc=[]; k=j
    while k not in cyc:
     cyc.append(k); unseen.remove(k); k=gamma[k]
    inv=[sig.index(k) for k in cyc]
    assert sum(r[i]-r[j] for i,j in zip(inv,cyc))==sum(gt[i]-gs[i] for i in inv); C+=1
# Smooth alias signs: J^T(d+S s)+n, no accidental minus
for d,s,n in product(list(product(range(-2,3),repeat=2)),repeat=3):
 a=tuple(x+y+z for x,y,z in zip(mv(tr(J),d),mv(tr(J),s),n)); i=max(range(2),key=lambda k:abs(a[k])); y=[0,0];y[i]=-1 if a[i]>0 else 1
 assert sum(a[k]*y[k] for k in range(2))==-max(map(abs,a)); C+=1
# Distinctness partition Moebius identity on all finite tuples
from collections import Counter
from math import factorial
def partitions(seq):
 if not seq:yield [];return
 for p in partitions(seq[1:]):
  yield [[seq[0]]]+p
  for i in range(len(p)):yield p[:i]+[[seq[0]]+p[i]]+p[i+1:]
for x in product(range(5),repeat=4):
 s=0
 for p in partitions(list(range(4))):
  if all(len({x[i] for i in b})==1 for b in p):
   w=1
   for b in p:w*=(-1)**(len(b)-1)*factorial(len(b)-1)
   s+=w
 assert s==int(len(set(x))==4);C+=1
print("exact rational/integer checks:",C)
