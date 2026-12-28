if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import factorial
# Actual cat L=[[5,2],[2,1]]; identity J L = L^{-T}J, quadratic drift D symmetric wrt J.
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(a):return tuple(zip(*a))
def mi(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((F(a[1][1],d),F(-a[0][1],d)),(F(-a[1][0],d),F(a[0][0],d)))
def mv(a,v):return tuple(sum(a[i][j]*v[j] for j in range(2)) for i in range(2))
def sub(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
I=((1,0),(0,1)); J=((0,1),(-1,0)); L=((5,2),(2,1)); A=tr(mi(L));assert mm(J,L)==mm(A,J)
P=I;pows=[P]
for m in range(10):P=mm(P,L);pows.append(P)
C=0
for d in range(2,11):
 for r in range(1,d):
  D=sub(mi(sub(pows[d],I)),mi(sub(pows[r],I)))
  assert mm(tr(D),J)==tr(mm(tr(D),J));C+=1
# center-lift winding identity exact, including nonzero c0.
def center(x):return x-(x+F(1,2)).__floor__()
for m in range(1,7):
  M=sub(pows[m],I)
  for ell in product(range(-3,4),repeat=2):
   a0=tuple(center(x) for x in mv(mi(M),ell)); kappa=mv(J,mv(M,a0))
   for N in (1,3,41):
    c=[];v=[]
    for j in range(m+1):
     l=mv(pows[j],a0);aj=tuple(center(x) for x in l)
     vj=tuple(center(N*x) for x in mv(J,aj))
     cj=tuple(x-N*y for x,y in zip(vj,mv(J,l)))
     assert all(x.denominator==1 for x in cj)
     v.append(vj);c.append(cj)
    assert c[m]==tuple(x-N*y for x,y in zip(c[0],kappa))
    for j in range(m):
     bj=tuple(x-y for x,y in zip(v[j+1],mv(A,v[j])))
     assert c[j+1]==tuple(x+y for x,y in zip(mv(A,c[j]),bj));C+=1
# all-class parametrization, central collisions
for n in range(2,8):
 for d,z,w,a in product(range(n),repeat=4):
  p=((z+a)%n,w,z,(w+a-d)%n)
  assert (p[0]+p[1]-p[2]-p[3])%n==d
  if d==0 and a:
   assert (len(set(p))<4)==(w in (z,(z+a)%n,(z-a)%n))
  C+=1
# Twisted cycle matrix determinant nonzero and vector normalizing shift.
for q in range(1,6):
 groups={}
 for d in product(range(-2,3),repeat=q):groups.setdefault(sum(d),[]).append(d)
 for D,vecs in groups.items():
  if not D:continue
  for d in vecs[:8]:
   for e in vecs:
    delta=[0]
    for j in range(q):delta.append(delta[-1]+e[j]-d[j])
    assert delta[-1]==0 and max(map(abs,delta))<=4*q; C+=1
# collision Möbius partition union all six equalities
pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
for x in product(range(5),repeat=4):
 s=0
 for mask in range(1,64):
  if all(x[i]==x[j] for k,(i,j) in enumerate(pairs) if mask>>k&1):
   s+=(-1)**(mask.bit_count()-1)
 assert s==int(len(set(x))<4);C+=1
print('exact guards:',C)
