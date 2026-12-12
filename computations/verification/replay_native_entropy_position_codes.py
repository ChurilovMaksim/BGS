"""Independent exact linear comparator for boundary count, not the nonlinear proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


from fractions import Fraction as Q
import json
from itertools import combinations
from math import isqrt

L=(3,-4,-2,3)
INV=(3,4,2,3)
I=(1,0,0,1)

def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def powers(A,n):
 out=[I]
 for j in range(1,n):out.append(mul(A,out[-1]))
 return out

def apply(A,x,y):
 a,b,c,d=A
 return ((a*x+b*y)%1,(c*x+d*y)%1)

def prime(x):
 return x>1 and all(x%k for k in range(2,isqrt(x)+1))

def control(h):
 f=powers(L,h);g=powers(INV,h)
 p=1+14*abs(f[-1][1]);primes=[]
 while len(primes)<h:
  if prime(p):primes.append(p)
  p+=1
 levels=[[Q(2*k+1,14)+Q(1,p) for k in range(7)] for p in primes]
 answers=set();V=0
 for i,j in combinations(range(h),2):
  a,b,*_=f[j-i];B=abs(b)
  for c,d in ((x,y) for x in levels[i] for y in levels[j]):
   for k in range(B):
    y=((d-a*c+k)/b)%1
    x0,y0=apply(g[i],c,y)
    assert a*c+b*y-d==int(a*c+b*y-d)
    assert apply(f[i],x0,y0)[0]==c and apply(f[j],x0,y0)[0]==d
    assert (x0,y0) not in answers
    answers.add((x0,y0));V+=1
 assert V==49*sum((h-r)*abs(f[r][1]) for r in range(1,h))
 assert V<=49*Q(25,16)*abs(f[-1][1])
 return dict(h=h,primes=primes,distinct_exact_vertices=V,max_closed_words_by_1_plus_9V_plus_21h=1+9*V+21*h)

if __name__=='__main__':
 powers100=powers(L,101)
 for r in range(1,100):
  assert abs(powers100[r+1][1])>=5*abs(powers100[r][1])
  assert powers100[r+1][1]==6*powers100[r][1]-powers100[r-1][1]
 print(json.dumps(dict(cases=[control(h) for h in (2,3,4,5)],checked_integer_growth_steps=99),indent=2))
