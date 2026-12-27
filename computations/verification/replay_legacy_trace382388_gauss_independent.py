if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from collections import Counter
from itertools import product

def pell(n):
 a,b=1,0
 for _ in range(n): a,b=a+2*b,a+b
 return a,b

def native():
 r={0:F(1),1:F(1,2),-1:F(1,2),7:-F(1,2),-7:-F(1,2),6:-F(1,4),-6:-F(1,4),8:-F(1,4),-8:-F(1,4)}
 out={}
 for k,l in product(range(-9,10),range(-1,2)):
  if l: a,b=-3*r.get(k,0)/1000,-4*l*r.get(k,0)/1000
  else: a=(F(1,2) if abs(k)==7 else F(0)) + r.get(k,0)/10 -(F(1,10) if k==0 else 0); b=-(r.get(k-1,F(0))-r.get(k+1,F(0)))/200
  if a or b:out[k,l]=(a,b)
 return out
modes=native(); assert len(modes)==32
count=0
for r in [3,5,7]:
 N=pell(r)[0]
 for j in range(r):
  A,B=pell(2*j); a,b=1-A,-B
  d=gcd(j,r); u=pell(d)[0]; q=N//u
  # actual trace-superoperator diagonal fibers by direct enumeration
  buckets={n:[] for n in {(k%N,l%N) for k,l in modes}}
  for x,y in product(range(N),repeat=2):
   n=((a*x+b*y)%N,(2*b*x+a*y)%N)
   if n in buckets:buckets[n].append((x,y))
  for k,l in modes:
   pts=buckets[k%N,l%N]
   if k%u or l%u: assert not pts
   elif q==1: assert len(pts)==N*N;assert all((l*x-k*y)%N==0 for x,y in pts)
   else:
    c=(-b//u)*pow(2*((a//u)**2-2*(b//u)**2),-1,q)%q
    t=c*((l//u)**2-2*(k//u)**2)%q
    assert len(pts)==u*u
    assert all(((l*x-k*y)*pow(2,-1,N)-u*t)%N==0 for x,y in pts)
   count+=1
print('brute native trace-superoperator fibers',count)
# independently verify every contributing all-period inverse and reflected phase for 22+30 indices, and endpoint integer.
checks=0
for r in range(3,106,2):
 N=pell(r)[0]
 for j in range(1,r):
  d=gcd(r,j); u=pell(d)[0]; q=N//u
  A,B=pell(2*j); a,b=(1-A)//u,-B//u
  assert (1-A)%u==B%u==0 and gcd(a*a-2*b*b,q)==1
  c=-b*pow(2*(a*a-2*b*b),-1,q)%q
  A,B=pell(2*(r-j)); a,b=(1-A)//u,-B//u
  cc=-b*pow(2*(a*a-2*b*b),-1,q)%q
  assert (c+cc)%q==0
  checks+=1
print('exact all-period inverses and antisymmetry',checks)
score=sum(a*(6*k*k+3*l*l-8*k*l)*(-1 if k%2 else 1) for (k,l),(a,b) in modes.items() if l)
assert score==F(288,4000) and score/16==F(9,2000)
print('endpoint coefficient',score/16)
