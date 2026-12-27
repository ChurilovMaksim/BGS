#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import random,itertools
def mul(a,b):
 return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pow_pair(k):
 p=(1,0)
 for _ in range(k):p=mul(p,(3,2))
 return p
def norm(a):return a[0]**2-2*a[1]**2
def exact_dvd(a,b):return b==0 if a==0 else b%a==0
powers=[pow_pair(k) for k in range(26)]
for x,y in powers:assert y%2==0 and norm((x,y))==1
def lag(s,n,f):return sum(n[i]*n[j]*f(abs(i-j)) for i in s for j in s)
def coords(s,n):return tuple(sum(n[i]*powers[i][k] for i in s) for k in (0,1))
def phase(s,n,h,c):return lag(s,n,lambda d:c*powers[d][0]-h*powers[d][1])
def check(s,n,v,h,c):
 a,b=coords(s,n),coords(s,v);d={i:n[i]-v[i] for i in s}
 assert norm(a)==lag(s,n,lambda k:powers[k][0])
 assert phase(s,n,h,c)==c*norm(a)-h*lag(s,n,lambda k:powers[k][1])
 assert exact_dvd(2*h,phase(s,n,h,c)-c*norm(a))
 assert norm(a)-norm(coords(s,d))+norm(b)==2*(a[0]*b[0]-2*a[1]*b[1])
 for j in s:
  half_trace=powers[j][0]*b[0]-2*powers[j][1]*b[1]
  assert half_trace==sum(v[i]*powers[abs(i-j)][0] for i in s)
  if exact_dvd(h,b[0]) and exact_dvd(h,b[1]):
   assert exact_dvd(2*h,c*2*half_trace)
 if exact_dvd(h,b[0]) and exact_dvd(h,b[1]):
  assert exact_dvd(2*h,phase(s,n,h,c)-phase(s,d,h,c)+phase(s,v,h,c))
def main():
 tests=0;coll=0
 for i,j in itertools.product(range(26),repeat=2):
  a,b=powers[i],powers[j]; assert a[0]*b[0]-2*a[1]*b[1]==powers[abs(i-j)][0];tests+=1
 rng=random.Random(212254)
 for _ in range(1200):
  s=sorted(rng.sample(range(26),rng.randrange(0,9)));h=rng.randrange(-15,16);c=rng.randrange(-70,71)
  n={i:rng.randrange(-15,16) for i in s}
  # Force a nontrivial collision class, plus arbitrary v.
  v={i:h*rng.randrange(-5,6) for i in s}
  check(s,n,v,h,c);coll+=1;tests+=1
  v={i:rng.randrange(-10,11) for i in s}
  check(s,n,v,h,c);tests+=1
 # For each original odd Pell h, noncomponentwise congruence collision
 # arises from x^2-6x+1, whose exact word is zero; add h e_i.
 for h in (7,41,239,1393,8119):
  for i in range(10):
   s=[i,i+1,i+2];n={j:rng.randrange(-10,11) for j in s};v={i:1+h,i+1:-6,i+2:1}
   assert all(x%h==0 for x in coords(s,v))
   check(s,n,v,h,3);coll+=1;tests+=1
 print(f'{tests} independent exact integer cases including {coll} forced collision words; PASS')
if __name__=='__main__':main()
