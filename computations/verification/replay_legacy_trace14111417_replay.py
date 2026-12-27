if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product,combinations,permutations
from math import prod
import sympy as sp
# 1411 direct finite Eulerian graph contraction with independent rational
# real unitary/transpose/sign choices; fixed root.
M=((F(3,5),F(4,5)),(-F(4,5),F(3,5))); cap=F(4,5)
def connected(v,edges):
 seen={0}
 while 1:
  more=seen|{b for a,b in edges if a in seen}|{a for a,b in edges if b in seen}
  if more==seen:return len(seen)==v
  seen=more
count=0
for v in (1,2,3,4):
 ed=list((i,j) for i in range(v) for j in range(i,v))
 for mults in product(range(3),repeat=len(ed)):
  E=sum(mults)
  if E>8 or E==0:continue
  edges=[e for e,m in zip(ed,mults) for _ in range(m)]
  deg=[sum((a==x)+(b==x) for a,b in edges) for x in range(v)]
  if any(d%2 for d in deg) or not connected(v,edges):continue
  for root in range(2):
   z=F(0)
   for tail in product(range(2),repeat=v-1):
    lab=(root,)+tail
    z+=prod(M[lab[b]][lab[a]] if j%2 else M[lab[a]][lab[b]] for j,(a,b) in enumerate(edges))
   assert abs(z)<=cap**(E-2*v+2),(v,edges,root,z)
  count+=1
# 1412 principal minor reciprocal polynomial exact for H4
H=sp.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
z=sp.Symbol('z')
Z=0
for k in range(5):
 for S in combinations(range(4),k):
  det=H.extract(S,S).det() if S else 1
  Sc=tuple(i for i in range(4) if i not in S)
  assert det**2==(H.extract(Sc,Sc).det() if Sc else 1)**2
  Z+=z**k*det**2
assert sp.expand(Z-z**4*Z.subs(z,1/z))==0
# 1413 unique label edges conditional occurrence-preserving positional bijections
checks=0
for i in product(range(3),repeat=5):
 blocks=[[r for r,v in enumerate(i) if v==x] for x in range(3)]
 edges=[tuple(sorted((i[r],i[(r+1)%5]))) for r in range(5)]
 for r,e in enumerate(edges):
  if e[0]==e[1] or edges.count(e)!=1:continue
  hit=total=0
  for perm in product(*(list(permutations(b)) for b in blocks)):
   f={a:b for B,C in zip(blocks,perm) for a,b in zip(B,C)}
   mapped={tuple(sorted((f[t],f[(t+1)%5]))) for t in range(5)}
   present=tuple(sorted((r,(r+1)%5))) in mapped
   assert present==(f[r]==r and f[(r+1)%5]==(r+1)%5)
   hit+=present;total+=1
  assert F(hit,total)==F(1,i.count(i[r])*i.count(i[(r+1)%5]))
  checks+=1
# 1415 positive Poisson identity exact real nonnormal contraction.
I=sp.eye(2);T=sp.Matrix([[sp.Rational(1,3),sp.Rational(1,4)],[0,sp.Rational(1,5)]])
for r in (sp.Rational(1,4),sp.Rational(1,2),sp.Rational(9,10)):
 R=(I-r*T).inv()
 K=R+R.T-I
 assert K==R.T*(I-r*r*T.T*T)*R
 assert K.is_positive_definite
# 1416 exact positive trace vs squared compressed singular values for all masks H4
for bits in product((0,1),repeat=4):
 D=sp.diag(*bits);E=H.T*D*H
 for k in range(1,5):assert sp.trace((D*E)**k)==sp.trace(((D*H*D).T*(D*H*D))**k)
# 1417 Poisson secant exact pointwise guard
for r in (F(1,3),F(1,2),F(9,10),F(99,100)):
 for a in range(-10,11):
  x=F(a,10)
  P=(1-r*r)/(1-2*r*x+r*r);L=(1+r*r+2*r*x)/(1-r*r)
  assert L>=P
print('1411 Eulerian rooted graph cases',count)
print('1412 exact H4 reciprocal principal-minor polynomial', Z)
print('1413 conditional unique edge checks',checks)
print('1415 exact Poisson positivity; 1416 mask Gram trace; 1417 radial secant PASS')
