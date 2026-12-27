if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial, comb
from itertools import permutations
n=0
def ck(v):
 global n
 assert v
 n+=1
def cyc(p):
 seen=set(); z=[]
 for i in range(len(p)):
  if i in seen:continue
  j=i;s=0
  while j not in seen:
   seen.add(j);s+=1;j=p[j]
  z.append(s)
 return sorted(z)
def comp(a,b):return tuple(a[j] for j in b)
def inv(a):return tuple(a.index(j) for j in range(len(a)))
# full-cycle counts and inclusion-exclusion, exact power sums from integer spectrum
for k in range(2,10):
 s=tuple(range(1,k))+(0,)
 powers={j:2**j+3**j for j in range(1,k+1)}
 counts={}; S=0; Sc=0
 for a in permutations(range(1,k)):
  seq=(0,)+a; p=[0]*k
  for i,j in zip(seq,seq[1:]+seq[:1]):p[i]=j
  r=cyc(comp(inv(s),p)); key=tuple(r);counts[key]=counts.get(key,0)+1
  val=1
  for j in r:val*=powers[j]
  S+=val
  if 1 not in r:Sc+=val
 ck(sum(counts.values())==factorial(k-1))
 if k%2==0:
  h=k//2
  ck(counts.get((h,h),0)>=F(factorial(k-1),2*h*h))
  ck(counts.get((2,)*h,0)==(factorial(k)//(2**h*factorial(h)*(h+1)) if h%2==0 else 0))
 if k==2:ck(Sc==0)
 if k==3:ck(Sc==powers[3])
 if k==4:ck(Sc==powers[2]**2)
# rational numerical margins
ck(F(99,100)*F(98,100)==F(9702,10000))
ck(F(101,100)*F(102,100)==F(10302,10000))
ck(F(28,10)+1/F(9702,10000)<F(3831,1000))
ck(F(402,100)<8)
ck(F(17,2500)*25*F(7,4)==F(119,400))
# upper rational exp(.51) via series/remainder
x=F(51,100); e=sum(x**i/factorial(i) for i in range(12))+x**12/factorial(12)/(1-x/13)
ck(F(119,400)*e<F(1,2))
ck(F(2,7)*F(281,100)+F(1,1000)*F(64,35)+F(1,100)+F(6,100)<F(88,100))
ck((2*F(98,100)-1)*F(98,100)*F(3,4)*F(135,100)==F(95256,100000))
for p in range(0,101):
 rho=F(p,100);r=F(1,3)
 P=(rho*r**3+rho**2*r**4)/(1-(rho*r)**2)
 ck(P/(1-r)**2<=F(1,8))
print('exact guards:',n)
