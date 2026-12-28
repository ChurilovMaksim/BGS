"""Independent exact marked-affine reindex controls; toy finite matrices only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random
T=((3,2),(4,3)); I=((1,0),(0,1)); N=41; R=3

def mv(A,x): return (A[0][0]*x[0]+A[0][1]*x[1],A[1][0]*x[0]+A[1][1]*x[1])
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mod(x): return tuple(a%N for a in x)
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(A,w):
 a,b=A[0];c,d=A[1]; det=a*d-b*c
 return (F(d*w[0]-b*w[1],det),F(a*w[1]-c*w[0],det))
def coeff(d,v): return (3*d[0]+5*d[1]+7*v[0]+11*v[1])%7-3

def box(c):
 from math import ceil,floor
 return [mod((x,y)) for x in range(ceil(c[0]-R),floor(c[0]+R)+1) for y in range(ceil(c[1]-R),floor(c[1]+R)+1)]
def power(m):
 A=I
 for _ in range(m): A=mm(T,A)
 return A

def verify(m,k,vs):
 A=power(m);D=tuple(tuple(A[i][j]-I[i][j] for j in range(2)) for i in range(2));u=inv(D,k)
 # Original finite Fourier diagonal in each residue sector: independently enumerate incoming l0 bounded by relift, and all innovations.
 zs=[z for z in product(range(N), repeat=2) if mod(mv(D,z))==mod(k)]
 left={z:0 for z in zs};right={z:0 for z in zs}
 # For a given innovation path, solve the exact twisted base-frequency closure, without projections.
 for path in product(vs,repeat=m):
  b=(0,0)
  for v in path: b=add(mv(T,b),v)
  l=inv(D,sub((0,0),add(k,b)))
  if any(t.denominator!=1 for t in l):continue
  l=tuple(int(x) for x in l)
  for z in zs:
   d0=mod(add(l,z));d=d0;vprod=1
   for v in path:
    vprod*=coeff(d,v);d=mod(add(mv(T,d),v))
   assert d==d0
   left[z]+=vprod
 # Independent forward propagation of projected finite matrices; follow all physical states through changing apertures.
 for z in zs:
  c=sub(z,u); apertures=[]
  for j in range(m+1):
   apertures.append(set(box(c)));c=mv(T,c)
  assert apertures[0]==apertures[-1]
  for d0 in apertures[0]:
   mass={d0:1}
   for j in range(m):
    n={}
    for d,w in mass.items():
     for v in vs:
      e=mod(add(mv(T,d),v))
      if e in apertures[j+1]:n[e]=n.get(e,0)+w*coeff(d,v)
    mass=n
   right[z]+=mass.get(d0,0)
 assert left==right,(m,k,[(z,left[z],right[z]) for z in zs if left[z]!=right[z]][:5])
 return len(zs),sum(v!=0 for v in left.values())
if __name__ == "__main__":
    rng=random.Random(274137); tests=0; nonzero=0;sectors=0
    for m in (1,2,3):
     for _ in range(10):
      k=(rng.randrange(-5,6),rng.randrange(-5,6)); a,b=verify(m,k,tuple(product((-1,0,1),repeat=2)));sectors+=a;nonzero+=b;tests+=1
    # m=5 gives all 41^2 returned sectors for zero character; keep bounded innovations sparse.
    for k in [(0,0),(41,0)]:
     a,b=verify(5,k,((0,0),(1,0),(-1,0)));sectors+=a;nonzero+=b;tests+=1
    print('PASS', tests,'cases',sectors,'sectors, nonzero signed sectors',nonzero)

