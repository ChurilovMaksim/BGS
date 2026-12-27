if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial

def cycles(p):
 seen=set();k=0
 for i in range(len(p)):
  if i not in seen:
   k+=1
   while i not in seen:seen.add(i);i=p[i]
 return k
def inv(p):
 q=[0]*len(p)
 for i,j in enumerate(p):q[j]=i
 return q
def comp(p,q):return tuple(p[i] for i in q)

# Independent complex Ginibre moment counts vs rising factorial closed form.
checks=0
for r in range(1,9):
 sig=tuple((i+1)%r for i in range(r));si=inv(sig)
 hist=[0]*(r+1)
 for p in permutations(range(r)):hist[cycles(comp(comp(comp(sig,inv(p)),si),p))]+=1
 for n in range(1,10):
  x=sum(F(v)*F(n)**(k-r) for k,v in enumerate(hist))
  y=F(sum(factorial(j+r)//factorial(j) for j in range(max(0,n-r),n)),n**r)
  assert x==y;checks+=1
# Independent real Ginibre moments all perfect matchings on small circles.
def pairs(S):
 if not S:yield {};return
 i=S[0]
 for j in S[1:]:
  for p in pairs([v for v in S if v not in (i,j)]):yield {i:j,j:i,**p}
counts=0
for h in range(1,7):
 r=2*h;hist=[0]*(h+1)
 for p in pairs(list(range(r))):
  q={i:p[(i-1)%r]+1 for i in range(r)}
  q={i:j%r for i,j in q.items()}
  # union of two matchings gives two orbits of composition per component.
  c=cycles(tuple(q[p[i]] for i in range(r)))//2
  hist[c]+=1
  counts+=1
 for n in range(1,9):
  v=sum(F(x)*F(n)**(k-h) for k,x in enumerate(hist));z=F(1)
  for j in range(h):z*=1+F(2*j,n)
  assert v==z

# Exact n=3 comparator counterexample to literal m=3 wording.
# Integers in Q[zeta_3], represented by a+b*z with z²=-1-z.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def times(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def root(k):return [(1,0),(0,1),(-1,-1)][k%3]
def matmul(a,b):
 out=[]
 for i in range(3):
  row=[]
  for j in range(3):
   z=(0,0)
   for k in range(3):z=add(z,times(a[i][k],b[k][j]))
   row.append(z)
  out.append(row)
 return out
C=[[root(i*(i-1)//2+i*j) for j in range(3)]for i in range(3)]
C3=matmul(matmul(C,C),C)
assert all(C3[i][j]==(C3[0][0] if i==j else (0,0)) for i,j in product(range(3),repeat=2))
a,b=C3[0][0]; norm=a*a-a*b+b*b
assert norm==27
assert F(9*norm,27)==9 # |Tr B^3|², B=C/sqrt3

# Star classification for directed roots; algebraic normalized exponent arrays.
stars=0
for n in range(3,8):
 E=[tuple(int(i==k)-int(j==k) for k in range(n))for i in range(n)for j in range(n)if i!=j];es=set(E)
 for e,f in product(E,repeat=2):
  if e==f:continue
  diff=tuple(x-y for x,y in zip(e,f))
  if diff in es: assert e.index(1)==f.index(1) or e.index(-1)==f.index(-1);stars+=1
print('complex moments',checks,'real matching counts',counts,'root-star checks',stars,'n=3 m=3 exact comparator counterexample: 9')
