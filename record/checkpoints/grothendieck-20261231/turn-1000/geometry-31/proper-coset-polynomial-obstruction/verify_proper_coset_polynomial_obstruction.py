#!/usr/bin/env python3
"""Finite exact group, counting, quadratic aggregation, and decoupling controls.
No claim that these finite checks establish native asymptotic phase estimates.
"""
from collections import Counter, defaultdict
import json, math, random
from itertools import product

L=(3,-4,-2,3)
I=(1,0,0,1)
def matmul(a,b):
 return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def mpow(a,n):
 r=I
 for _ in range(n):r=matmul(r,a)
 return r
def msub(a,b):return tuple(x-y for x,y in zip(a,b))
def app(a,x,D):return ((a[0]*x[0]+a[1]*x[1])%D,(a[2]*x[0]+a[3]*x[1])%D)
def add(x,y,D):return ((x[0]+y[0])%D,(x[1]+y[1])%D)
def sub(x,y,D):return ((x[0]-y[0])%D,(x[1]-y[1])%D)
def det(a):return a[0]*a[3]-a[1]*a[2]
def group(m):
 a=msub(mpow(L,m),I);D=abs(det(a));gens=((a[3]%D,-a[2]%D),(-a[1]%D,a[0]%D))
 seen={(0,0)};stack=[(0,0)]
 while stack:
  x=stack.pop()
  for y in gens:
   z=add(x,y,D)
   if z not in seen:seen.add(z);stack.append(z)
 assert len(seen)==D and all(app(a,x,D)==(0,0) for x in seen)
 return D,sorted(seen)
def divs(m):return [d for d in range(1,m) if m%d==0]
def roots_at(d,D,pts):return [x for x in pts if app(msub(mpow(L,d),I),x,D)==(0,0)]
def zmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zconj(a):return (a[0],-a[1])
def zadd(a,b):return (a[0]+b[0],a[1]+b[1])
def zsum(xs):
 s=(0,0)
 for x in xs:s=zadd(s,x)
 return s
def zab2(a):return a[0]*a[0]+a[1]*a[1]

def main():
 rng=random.Random(31012026)
 counts=Counter(); largest=0
 for m in range(2,8):
  D,pts=group(m);sp={h:roots_at(h,D,pts) for h in divs(m)}
  for h,hs in sp.items():
   Ah=msub(mpow(L,h),I)
   assert len(hs)==abs(det(Ah))
   labels={app(Ah,x,D) for x in pts};assert len(labels)*len(hs)==D
   for j in range(1,m):
    g=math.gcd(m,j);Aj=msub(mpow(L,j),I)
    Q=matmul(Ah,Aj);fib=Counter(app(Q,x,D) for x in pts)
    assert len(set(fib.values()))==1
    mx=max(fib.values());bg=len(hs)*len(sp[g])
    if h==g==m//2 and m%2==0:
     assert j==h
     Ahplus=tuple(x+y for x,y in zip(mpow(L,h),I))
     assert all(app(Ah,app(Ahplus,x,D),D)==(0,0) for x in pts)
     quot2=Counter(((-2*z[0])%D,(-2*z[1])%D) for z in labels)
     assert max(quot2.values())<=4 and mx==max(quot2.values())*len(hs)
     assert mx<=4*len(hs)
     counts['special_half_kernel']+=1
     if any(app(Q,x,D)!=app(matmul(Ah,tuple(-2*a for a in I)),x,D) for x in pts):raise AssertionError('wrong -2 quotient action')
     if any(app(Q,x,D)!=app(matmul(Ah,tuple(2*a for a in I)),x,D) for x in pts):counts['wrong_plus_two_rejected']+=1
     largest=max(largest,bg//mx)
    else:assert mx<=bg
    counts['affine_fiber_tests']+=len(fib)
   if m<=5:
    # Partition roots into exact L orbits, then create cyclic gauge coefficients.
    remaining=set(pts);orbit={};orbits=[];b={};marks={}
    for x in pts:
     if x not in remaining:continue
     cur=x;O=[]
     while True:
      O.append(cur);remaining.remove(cur);cur=app(L,cur,D)
      if cur==x:break
     i=len(orbits);orbits.append(O);marks[i]=rng.choice(((1,0),(0,1),(-1,0),(0,-1)))
     a=(rng.randrange(-3,4),rng.randrange(-3,4))
     for y in O:orbit[y]=i;b[y]=a
    # Select both cosets that meet G_h and adversarial translates that do not.
    sample=[(0,0)]+rng.sample(pts,min(5,len(pts)))
    for u in sample:
     vs={add(u,v,D) for v in hs}-{(0,0)}
     M=defaultdict(lambda:(0,0));pairsq=0;direct=(0,0);same=(0,0);primitive=(0,0);cross=(0,0);repeat=(0,0)
     # explicit finite root pairs; exact integer arithmetic in Z[i]
     for x in pts:
      i=orbit[x];pi=len(orbits[i])==m
      for v in vs:
       y=add(x,v,D);j=orbit[y];pj=len(orbits[j])==m
       t=zmul(b[y],zconj(b[x]));actual=zmul(t,zmul(marks[j],zconj(marks[i])))
       direct=zadd(direct,actual)
       if i==j:same=zadd(same,actual)
       elif pi and pj:
        primitive=zadd(primitive,actual);M[j,i]=zadd(M[j,i],t);pairsq+=zab2(t)
       elif pi!=pj:cross=zadd(cross,actual)
       else:repeat=zadd(repeat,actual)
     got=zsum(zmul(v,zmul(marks[j],zconj(marks[i]))) for (j,i),v in M.items())
     assert got==primitive and zsum((same,primitive,cross,repeat))==direct
     assert sum(zab2(x) for x in M.values())<=m*m*pairsq
     # exact formula (3), independently restricted solely to G_h
     hset=set(hs);ghsum=zsum(zmul(b[x],marks[orbit[x]]) for x in hs)
     h_pairs=(0,0)
     for x in hs:
      for v in vs:
       y=add(x,v,D)
       if y in hset:h_pairs=zadd(h_pairs,zmul(zmul(b[y],marks[orbit[y]]),zconj(zmul(b[x],marks[orbit[x]]))))
     ref=(zab2(ghsum)-sum(zab2(b[x]) for x in hs),0) if u in hset else (0,0)
     assert h_pairs==ref
     counts['exact_complex_coset_decompositions']+=1
     counts['frobenius_aggregation_checks']+=1
     counts['repeat_complete_square_checks']+=1
 for n in range(2,7):
  for _ in range(9):
   M=[[rng.randrange(-5,6) if i!=j else 0 for j in range(n)] for i in range(n)]
   x=[rng.randrange(-3,4) for _ in range(n)]
   full=sum(M[i][j]*x[i]*x[j] for i in range(n) for j in range(n))
   cross=sum(sum(M[i][j]*x[i]*x[j] for i in range(n) if (s>>i)&1 for j in range(n) if not ((s>>j)&1)) for s in range(1<<n))
   assert 4*cross==(1<<n)*full
   counts['exact_decoupling_masks']+=1<<n
 assert counts['wrong_plus_two_rejected']>=1 and largest>1
 print(json.dumps({**counts,'largest_naive_fiber_overcount_factor':largest,'status':'PASS'},sort_keys=True))
if __name__=='__main__':main()
