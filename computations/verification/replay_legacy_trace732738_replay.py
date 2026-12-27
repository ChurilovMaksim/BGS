if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
# 732 first return formal finite renewal on toy non-symmetric integer matrix, no physical claims.
U=((1,2,0),(0,1,1),(3,0,1)); n=3
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)) for i in range(n))
I=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
P=[I]
for k in range(1,8):P.append(mul(U,P[-1]))
cnt=0
for j in range(n):
 b=[0]
 for r in range(1,8):
  q=sum(P[r][j][j] for _ in [0])-sum(b[l]*P[r-l][j][j] for l in range(1,r))
  direct=0
  for path in product([i for i in range(n) if i!=j],repeat=r-1):
   z=(j,)+path+(j,);p=1
   for l in range(r):p*=U[z[l+1]][z[l]]
   direct+=p
  assert q==direct;b.append(q);cnt+=1
print("732 exact renewal controls",cnt)
# 733 cyclic clumps and packing direct exhaustive small clock sets.
cnt=0
for m in range(6,13):
 for r in range(2,m//2):
  for bits in range(1,1<<m):
   S=[i for i in range(m) if bits>>i&1]
   gs=[(S[(i+1)%len(S)]-s)%m or m for i,s in enumerate(S)]
   if max(gs)>r:
    starts=[S[(i+1)%len(S)] for i,g in enumerate(gs) if g>r]
    lengths=[]
    for a in starts:
     rel=sorted((i-a)%m for i in S)
     seq=[0]
     for d in rel[1:]:
      if d-seq[-1]>r:break
      seq.append(d)
     d=seq[-1]+r
     assert d<m
     greed=[]
     for q in seq:
      if not greed or q>greed[-1]+r:greed.append(q)
     assert 2*r*len(greed)>=d
     lengths.append(len(seq))
    assert sum(lengths)==len(S)
   cnt+=1
print("733 proper clump and greedy packing controls",cnt)
# 735 anchored support counts by explicit partition recursion.
def parts(xs):
 if not xs:yield [];return
 a,*rest=xs
 for p in parts(rest):
  yield [[a]]+[x[:] for x in p]
  for i in range(len(p)):yield [([a]+x if j==i else x[:]) for j,x in enumerate(p)]
for r in range(3,8):
 count=0
 for p in parts(list(range(r+1))):
  if sum(len(x)-1 for x in p)==3 and any(0 in x and len(x)>1 for x in p):
   assert sum(len(x) for x in p if len(x)>1)<=6
   count+=1
 assert count==comb(r,3)+10*comb(r,4)+15*comb(r,5)
print("735 exact anchored rank-three counts")
# 736 curvature margins and profile combinations.
assert F(".48")*3>F("1.02") and F(".48")*4>F("1.52")
for sizes,total,exception in [([4],1,0),([2,3],10,1),([2,2,2],15,3)]:
 n=sum(sizes); pp=[p for p in parts(list(range(n))) if sorted(map(len,p))==sizes]
 assert len(pp)==total and sum(any(len(x)==2 and 0 in x and n-1 in x for x in p) for p in pp)==exception
print("736 exact profile classes and curvature margins")
# 737 exact s=5 gap quadratic form coefficient in rational toy jets.
for g in (F(6),F(61,10),F(69,10)):
 c=F(1,100);Dm=g*g-g-1;Dp=g*g+g-1
 w1=-2*c*(g-2)**2*(g*g-1)/Dm**2;w2=-2*c*(g-2)**2/Dm**2
 got=((g+1)*w1*w1+2*w1*w2+g*w2*w2)/(4*Dp)
 expected=c*c*(g-2)**4*((g+1)*(g*g-1)**2+2*(g*g-1)+g)/(Dm**4*Dp)
 assert got==expected>0
assert F(9,8)*F(7,25)/(1-F(7,25))==F(7,16)
print("737 quartic coefficient and reflected tail margin")
# 738 balanced char release exact counting, T2 exponent.
count=0
for N in (3,5,7):
 for b in range(2,6):
  allbalanced=[q for q in product(range(N),repeat=b) if sum(q)%N==0]
  for a in range(1,min(2,b-1)+1):
   for target in product(range(N),repeat=a):
    assert sum(q[:a]==target for q in allbalanced)==N**(b-1-a)
    count+=1
assert F(1,4)/F(3,8)==F(2,3) and F(1,1)/F(5,3)==F(3,5)
print("738 exact balanced charge release counts",count)
