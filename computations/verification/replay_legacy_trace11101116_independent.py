if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import combinations,product
from math import factorial
from sympy import Matrix,eye
# 1110 analytic factor exact inequality in cos(theta), constant coefficient Bernoulli.
for k in range(1,151):
 r=1-F(1,2*k)
 assert (1-F(1,4*k))**k>=F(3,4)
 for c in [F(j,20) for j in range(-20,21)]:
  diff=4*(1+r*r-2*r*c)-(1+r)**2*(2-2*c)
  assert diff==2*(1-r)**2*(1+c)>=0
print('1110 exact annihilator factors',150*41)
# 1111 row chain identities on exact symmetric nonnegative weights.
nchecks=0
for n in range(2,8):
 W=Matrix(n,n,lambda i,j:1+((i+j)**2+min(i,j)*3)%11)
 rs=W*Matrix.ones(n,1); D=Matrix.diag(*rs); P=D.inv()*W
 H1=D-W; H2=Matrix.diag(*(W*rs))-W**2
 for x in [Matrix([i**2 for i in range(n)]),Matrix([(-1)**i for i in range(n)])]:
  a=(x.T*H2*x)[0]
  b=sum(rs[i]**2*((P*Matrix([v*v for v in x]))[i]-(P*x)[i]**2) for i in range(n))
  assert a==b>=0
  q=(x.T*D*(eye(n)-P**2)*x)[0]
  assert min(rs)*q<=a<=max(rs)*q
  nchecks+=1
print('1111 exact row Loewner intermediate',nchecks)
# 1113 line frequencies distinct.
freq={k+20*l for k,l in product(range(-9,10),range(-1,2))}
assert len(freq)==57 and min(freq)==-29 and max(freq)==29
# 1112 exact positive triangular averaging coefficient.
for h in range(1,40):
 counts={r-s:sum(1 for a,b in product(range(h),repeat=2) if a-b==r-s) for r,s in product(range(h),repeat=2)}
 for d,v in counts.items():assert v==h-abs(d)
 assert all(counts[d]>=F(h,2) for d in range(-h//2+1,h//2+1))
print('1112 triangular weights; 1113 line frequency guard')
# 1115 unique minimum valuation under excluded coordinate.
nchecks=0
for n in range(3,10):
 ds=[i*i+i for i in range(n)]
 for j in range(1,n+1):
  r=j-1
  for i in range(j):
   vals=[(sum(ds[c] for c in C)-sum(ds[h] for h in R),R,C) for R in combinations(range(n),r) for C in combinations([v for v in range(n) if v!=i],r)]
   low=min(v for v,R,C in vals)
   assert [(R,C) for v,R,C in vals if v==low]==[(tuple(range(n-r,n)),tuple(v for v in range(j) if v!=i))]
   nchecks+=1
print('1115 exact unique extremal valuation cases',nchecks)
# 1116 parameter exponents near one-cell threshold; graph slope contract.
assert F(1,2)/F('5.8')<F('.1') and 7*F('.1')<1
for ep in [F(1,100),F(1,2),F(9,10),F(99,100),F(999,1000)]:
 a=(1+max(F(1,2),ep))/2; mu=1-a; nu=min(a-ep,mu,2-ep)/20
 assert min(a-ep-nu,mu-nu,2-ep-nu,mu-4*nu)>0
print('1116 contraction and squeezed cutoff exponents PASS')
