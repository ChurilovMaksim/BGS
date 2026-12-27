if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
# 725 W>=8N/3 and exact centered discrete second differences.
def f(t):return 16*max(F(0),1-4*abs(t))**2
for N in range(3,151,2):
 a={j:f(F(j,N)) for j in range(-N,N+1)}
 W=sum(a.values());assert W>=F(8*N,3)
 ds=[a[j+1]+a[j-1]-2*a[j] for j in range(-N+1,N)]
 assert sum(map(abs,ds))==4*(a[0]-a[1])<=F(512,N)
print('exact centered cap controls',74)
# 726 finite safe constants, 1/2 <= ell <=1 and positive gap <=1/4
for N in range(128,260):
 for i in range(50,101):
  ell=F(i,100)
  assert ell*(2-ell-ell/N)>F(74,100)>F(10,16)
assert F(1,2)*(1+F(10,16))<1
print('exact gap depth exclusions',132*51)
# 727 integer triangular moment and first/sharpened quadratic coefficient.
def q(k,h):return max(0,min(k,2*h-k))
c=0
for h in range(1,65):
 for k in range(0,3*h+1):
  w=k-q(k,h);assert 0<=w<=k
  assert (w>0)==(k>h)
  step=q(k+1,h)-q(k,h); assert abs(step)<=1
  d2=q(k+2,h)-2*q(k+1,h)+q(k,h)
  assert d2==(-2 if k==h-1 else 1 if k==2*h-1 else 0)
  c+=1
print('exact triangular support and turns',c)
# 728 harmonic budget and grid shift relabel.
for n,expected in [(2,F(197,1400)),(3,F(9881,68600))]:
 a=F(1,10)+F(6**n+8**n,20)+F(1,100)*(1+F(2**n,2)+F(6**n+8**n,2)+F(5**n+9**n,4))+F(1,100)*(1+7**n+F(6**n+8**n,2))
 assert a/7**n==expected
c=0
for N in range(3,48,2):
 assert len({((a+3*b)%N,4*b%N) for a,b in product(range(N),repeat=2)})==N*N
 c+=N*N
print('exact literal harmonic budgets and Weyl relabel',c)
# 729 Pell determinant count via Smith invariants plus direct small fixed sets.
S=((3,4),(2,3));I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][j]*B[j][k] for j in range(2)) for k in range(2)) for i in range(2))
def powm(A,n):
 B=I
 for _ in range(n):B=mm(B,A)
 return B
def pell(p):
 h,v=1,0
 for _ in range(p):h,v=h+2*v,h+v
 return h
c=0
for p in range(1,16,2):
 hp=pell(p)
 for N in range(3,min(101,hp+1),2):
  if hp%N:continue
  for m in range(1,2*p+1):
   A=powm(S,m)
   count=sum((A[0][0]*x+A[0][1]*y-x)%N==0 and (A[1][0]*x+A[1][1]*y-y)%N==0 for x,y in product(range(N),repeat=2))
   assert count==gcd(N,pell(gcd(m,p)))**2
   c+=1
for r in range(1,20,2):
 assert pell(3*r)==4*pell(r)**3+3*pell(r)
print('exact Pell modular fixed counts',c)
# 731 cyclic high-shore marking with arbitrary rational site weights and count/lag dependent coupling.
Uks=(((1,2),(3,4)),((2,-1),(1,1)))
U=tuple(tuple(sum(A[i][j] for A in Uks) for j in range(2)) for i in range(2))
def weighted_edge(src,dst,k=None):return U[dst][src] if k is None else Uks[k][dst][src]
def return_sum(n,c,j,k,first=False):
 # sequence starts at j and ends at j; c returns counting final.
 total=0
 for mid in product(range(2),repeat=n-1):
  if mid.count(j)!=c-1:continue
  p=(j,)+mid+(j,)
  v=1
  for t in range(n):v*=weighted_edge(p[t],p[t+1],k if t==n-1 else None)
  total+=v
 return total
def Lam(a,b,r,k,l):return (a+2*b+r)*(k+1)-(l+2)
checks=0
for m in range(2,8):
 for j in range(2):
  for a in range(2,m+1):
   for b in range(a):
    direct=F(0)
    for word in product(range(2),repeat=m):
     visits=[t for t,x in enumerate(word) if x==j]
     if len(visits)!=a:continue
     for v,u in zip(visits,visits[1:]+visits[:1]):
      r=(u-v)%m;assert r
      for k,l in product(range(2),repeat=2):
       weight=Lam(a,b,r,k,l)
       for t in range(m):weight*=weighted_edge(word[(t-1)%m],word[t],k if t==v else l if t==u else None)
       direct+=F(weight,a)
    via=F(m,a)*sum(return_sum(m-r,a-1,j,k)*Lam(a,b,r,k,l)*return_sum(r,1,j,l) for r in range(1,m) for k,l in product(range(2),repeat=2) if a-1<=m-r)
    assert direct==via,(m,j,a,b,direct,via)
    checks+=1
print('exact cyclic two-arrival counting',checks)
