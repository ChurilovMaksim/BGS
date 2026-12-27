if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import comb,gcd
# 865 exact balanced circular mask run count
count=0
for q in range(2,16,2):
 hist={}
 for mask in product((0,1),repeat=q):
  if sum(mask)!=q//2:continue
  r=sum(mask[i]==1 and mask[(i+1)%q]==0 for i in range(q))
  hist[r]=hist.get(r,0)+1
 for r,n in hist.items():
  assert n==Q(q,r)*comb(q//2-1,r-1)**2
  count+=n
# 866 bare packets
L=((3,-4),(-2,3))
def move(z):return tuple(sum(L[i][j]*z[j] for j in range(2))%1 for i in range(2))
z2=(Q(3,4),Q(1,8));z3=(Q(6,7),Q(11,14))
pts=[[],[]]
for lap,z in enumerate((z2,z3)):
 for j in range(6):pts[lap].append(z[0]);z=move(z)
 assert z==(z2,z3)[lap]
def dist(x,y):return min((x-y)%1,(y-x)%1)
ports=[Q(j-3,7)%1 for j in (1,2,4,6)]
assert min(Q(1,14)-Q(1,112)-min(dist(x,c) for c in ports) for p in pts for x in p)==Q(3,112)
assert min(dist(x,y) for x,y in zip(*pts))==Q(1,28)
# 867 integral mixture exact scalar c_r domain derivative and factorization rational
for r in [Q(1,10),Q(1,2),Q(9,10),Q(99,100)]:
 for t in range(100):
  m=1/(1+r)+Q(t,99)*(1/(1-r)-1/(1+r))
  c=m-Q(1,2)-1/(1+r)+1/(2*(1+r)*m)
  assert m*c==(m-Q(1,2))*(m-1/(1+r))
  assert c<=r/(1-r)
# 868 exact cyclotomic chirp proof: A_xy=p^-1/2 ζ^((x-y)^2).
# Unitary by nontrivial linear character sums. For nearest ell=1 u=y,v=x.
# Normalize primitive polynomial in ζ via each exponent modulo p; zero iff all coefficients equal.
for p in [3,5,7,11,13,17]:
 for x in range(p):
  for y in range(p):
   poly=[0]*p
   for z in range(p):poly[((x-z)**2-(y-z)**2)%p]+=1
   assert poly==([p]+[0]*(p-1) if x==y else [1]*p)
 # 4-entry products have common normalization p^-2; all exact cyclotomic terms below.
 for lag in [1,-1]:
  coeff=[0]*p
  for x,y in product(range(p),repeat=2):
   u,v=(y,x) if lag==1 else (x,y)
   for z in range(p):
    if z in (u,v):continue
    coeff[((x-z)**2+(z-y)**2-(x-u)**2-(u-y)**2)%p]+=1
  # raw summed K = -1+1/p; normalized cap /p.
  expected=-(p-1)*p
  coeff[0]-=expected
  assert len(set(coeff))==1
  assert Q(expected,p**3)==-Q(1,p)+Q(1,p*p)
print('865 circular masks',count,'866 exact packets; 867 c_r; 868 nearest synthetic circulant scope counterexample')
# 870 finite coefficients Fejer minorant exact nonnegative, regular polygon equality via rational Poisson summation.
for d in range(2,30):
 for r in [Q(1,3),Q(2,3),Q(9,10)]:
  f={j:Q(d-abs(j),d) for j in range(-d+1,d)}
  L=sum(w*r**j for j,w in f.items())
  H=lambda n:r**n-sum(w*r**abs(n-j) for j,w in f.items())/L
  assert all(H(n)>=0 for n in range(d-1))
  assert all(H(n)==0 for n in range(d-1,2*d+1))
  # dN diagonal correction and minimum
  P0=(1+r)/(1-r)
  H0=sum(H(n)*(1 if n==0 else 2) for n in range(d-1))
  assert H(0)+(P0-H0)/d==1+2*r**d/(1-r**d)
# 869/871 exact weight support and explicit strict separation.
assert 4/(1+Q(7,4))>Q(14,10)
assert Q(15)/(1+Q(7,4))==Q(60,11)
assert 50*Q(159,160)*Q(99,100)>Q(4919,100)>Q(140,3)
# e^7.5 > 100 follows from terms through degree four
assert sum(Q(15,2)**j/Q(__import__('math').factorial(j)) for j in range(5))>100
print('869/871 duration and strict bounds; 870 exact Poisson-Fejer minimum fixtures')
