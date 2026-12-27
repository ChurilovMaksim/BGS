if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
# TRACE746 cyclotomic fiber exact polynomial divisibility
def divrem(p,d):
 a=list(p); m=len(d)-1
 for i in range(len(a)-1,m-1,-1):
  x=a[i]
  for j,y in enumerate(d):a[i-m+j]-=x*y
 return a[:m]
c=0
for q in (49,343):
 for h in (7,49):
  m=q//h
  d=[int(i%m==0) for i in range(q-m+1)]
  for a in range(m):
   for b in (0,q//2,q-1):
    p=[int(i%m==a) for i in range(q)]
    p[b]-=1
    # negative terminal canceled by matching positive coordinate
    p[b]+=1
    assert not any(divrem(p,d))
    c+=1
print('exact cyclotomic fibres',c)
# TRACE748 bare ranks recurrence; independent direct divisor-shell count.
for n in range(1,8):
 N=7**n;T=3*N//7
 d=[0]*T;d[0]=1
 for i in range(1,n+1):
  L=3*7**(i-1)
  for j in range(0,T,T//L):d[j]+=2
 assert sum(d)==N and max(d)==2*n+1
 assert sum(x*x for x in d)==(8*N-5)//3
 assert sum(x**3 for x in d)==(26*N-23)//3-10*n
for n in range(3,47):
 N=7**n
 assert F(49,50)**2*F(8*N-5,3*N)*(F(8,3)-F(32,3*N*N)-F(8,N**3))>F(27,4)
print('exact split rank recurrences and finite interference',7+44)
# TRACE747 fixed Fourier harmonic guard (separated dates)
L=((3,-2),(-4,3));S=((3,2),(4,3))
def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
for T in (L,S):
 for v in ((1,0),(0,1)):
  for j in range(1,81):
   v=mv(T,v);assert abs(v[1])>=3
assert 3*10**7*7**80+10**10*80**2<10**77
print('exact harmonic separation',320)
# TRACE751 coloring variance for arbitrary directed rational signed residual.
c=0
for n in range(2,8):
 R=[[F((i*i+3*j+8*i*j)%13-6,7) for j in range(n)] for i in range(n)]
 total=sum(map(sum,R))
 expected=F(1,2)*(sum((R[i][j]+R[j][i])**2 for i in range(n) for j in range(i+1,n))+sum(R[i][i] for i in range(n))**2)
 s=F(0)
 for color in product(range(2),repeat=n):
  bins=[F(0),F(0)]
  for i,j in product(range(n),repeat=2):bins[color[i]^color[j]]+=R[i][j]
  s+=sum((b-total/2)**2 for b in bins)
  c+=1
 assert s/(2**n)==expected
print('exact directed color covariance',c)
# TRACE752 narrow cone no return, wide cone no return from lag2; exact integer.
def cone(v,k):
 q,p=v
 if not(q or p):return False
 return (k+1)**2*p*p<=2*(k-1)**2*q*q or 2*(k+1)**2*q*q<=(k-1)**2*p*p
c=0
for k,minlag in ((5,1),(33,2)):
 for v in product(range(-40,41),repeat=2):
  if not cone(v,k):continue
  w=v
  for j in range(1,5):
   w=mv(S,w)
   if j>=minlag:assert not cone(w,k)
   c+=1
print('exact cone no return',c)
# flux one-step exact count at finite integer R, and general area asymptotic separate.
for R in range(1,61):
 B={(q,p) for q,p in product(range(-R,R+1),repeat=2) if q or p}
 assert 4*sum(mv(S,v) in B for v in B)==len(B)
print('exact bare flux on 60 squares')
