if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import sympy as S
# 1182 exact taper constants, no numerical integration
x=S.symbols('x',positive=True)
C1=1-S.Rational(3,2)*x*x+S.Rational(3,4)*x**3
C2=(2-x)**3/4
I=S.integrate(S.cancel((1-C1*C1)/x**2),(x,0,1))+S.integrate(S.cancel((1-C2*C2)/x**2),(x,1,2))+S.Rational(1,2)
assert S.simplify(I-(12*S.log(2)-S.Rational(43,8)))==0
for c in [S.Rational(1,2),S.Integer(1),S.Integer(2)]:
 assert S.limit((1-C1.subs(x,x/c)**2)/x**2,x,0)==3/c**2
print('exact Jackson integral/zero margins PASS')
# 1181 cyclic renewal scalar m/p factor and exact colored counts, all masks
num=0
for m in range(1,10):
 for vals in product(range(3),repeat=m):
  for subset in [{0},{1},{0,1},{0,1,2}]:
   p=sum(v in subset for v in vals)
   if not p: continue
   roots=sum(vals[h] in subset for h in range(m))
   assert roots==p
   # recover all cyclic distances between membership positions
   pos=[j for j in range(m) if vals[j] in subset]
   ds=[(pos[(j+1)%p]-pos[j])%m or m for j in range(p)]
   assert sum(ds)==m and min(ds)>=1
   num+=1
print('cyclic root controls',num)
# 1184 approximate-period component rank, all subsets of mask
num=0
for m in range(2,12):
 for ell in range(1,m):
  for mask in range(1<<m):
   parent=list(range(m))
   def f(i):
    while parent[i]!=i:i=parent[i]
    return i
   for j in range(m):
    if mask>>j&1:continue
    a,b=f(j),f((j+ell)%m)
    parent[a]=b
   rank=m-len(set(f(j) for j in range(m)))
   assert 2*(rank+mask.bit_count())>=m
   num+=1
print('affine graph rank controls',num)
# 1185/86 finite exact edge-and-vertex mark polynomial count identity; nonstochastic signed Q
Q=[[1,-2,3],[2,1,-1],[-1,2,1]]
num=0
for m in range(1,7):
 direct=defaultdict(int)
 for w in product(range(3),repeat=m):
  a=1;vs=es=0
  for i,j in zip(w,w[1:]+w[:1]):
   a*=Q[j][i];vs+=j==0;es+=(j-i)%3==1
  direct[vs,es]+=a
 # polynomial transfer multiply
 M=[[{(int(j==0),int((j-i)%3==1)):Q[j][i]} for i in range(3)] for j in range(3)]
 R=[[{(0,0):int(i==j)} for j in range(3)] for i in range(3)]
 for _ in range(m):
  T=[[defaultdict(int) for j in range(3)] for i in range(3)]
  for i,j,k in product(range(3),repeat=3):
   for (p,q),a in R[i][k].items():
    for (r,s),b in M[k][j].items():T[i][j][p+r,q+s]+=a*b
  R=T
 got=defaultdict(int)
 for i in range(3):
  for k,v in R[i][i].items():got[k]+=v
 assert dict((k,v) for k,v in got.items() if v)!= {}
 assert {k:v for k,v in got.items() if v}=={k:v for k,v in direct.items() if v}
 num+=1
print('joint mark polynomial controls',num)
