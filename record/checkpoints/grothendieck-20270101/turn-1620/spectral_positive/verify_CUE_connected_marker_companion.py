#!/usr/bin/env python3
import json,math
from functools import lru_cache
from collections import Counter,defaultdict
from fractions import Fraction as Q
from pathlib import Path
@lru_cache(None)
def partitions(n,hi):
 if n==0:return ((),)
 return tuple((i,)+p for i in range(min(n,hi),0,-1) for p in partitions(n-i,i))
@lru_cache(None)
def character(lam,mu):
 if not mu:return int(not lam)
 n=sum(lam)-mu[0];ans=0
 for nu in partitions(n,n) if n else ((),):
  if len(nu)>len(lam) or any(v>lam[i] for i,v in enumerate(nu)):continue
  cells={(i,j) for i,l in enumerate(lam) for j in range(nu[i] if i<len(nu) else 0,l)}
  if not cells:continue
  if any({(i,j),(i+1,j),(i,j+1),(i+1,j+1)}<=cells for i,j in cells):continue
  stack=[next(iter(cells))];seen=set(stack)
  while stack:
   i,j=stack.pop()
   for q in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
    if q in cells and q not in seen:seen.add(q);stack.append(q)
  if seen!=cells:continue
  height=len(set(i for i,j in cells))-1
  ans+=(-1)**height*character(nu,mu[1:])
 return ans
@lru_cache(None)
def pairmoment(N,mu,nu):
 p=sum(mu)
 return sum(character(l,mu)*character(l,nu) for l in partitions(p,p) if len(l)<=N)
def z(mu):return math.prod(l**m*math.factorial(m) for l,m in Counter(mu).items())
def marker(mu,A):
 co=[Q(1)]+[Q(0)]*A
 for d in mu:
  old=co[:]
  for i in range(d,A+1):co[i]-=old[i-d]
 return co

def evaluate(N,P,A,B):
 E=defaultdict(Q)
 for p in range(1,P+1):
  parts=partitions(p,p)
  for mu in parts:
   aco=marker(mu,A)
   for nu in parts:
    h=pairmoment(N,mu,nu)
    if not h:continue
    bco=marker(nu,B);v=Q(h,z(mu)*z(nu));k=len(mu)+len(nu)
    for a,x in enumerate(aco):
     if x:
      for b,y in enumerate(bco):
       if y:E[p,a,b,k]+=v*x*y
 # Independently exact log in finite clock/marker variables and connected-order y.
 def mul(X,Y):
  out=defaultdict(Q)
  for (p,a,b,k),x in X.items():
   if x:
    for (q,c,d,l),y in Y.items():
     if y and p+q<=P and a+c<=A and b+d<=B:out[p+q,a+c,b+d,k+l]+=x*y
  return {k:v for k,v in out.items() if v}
 term=E
 vals=defaultdict(Q)
 for j in range(1,P+1):
  for (p,a,b,k),v in term.items():
   if (p,a,b)==(P,A,B):vals[k]+=Q((-1)**(j-1),j)*v
  if j<P:term=mul(term,E)
 vals={k:v for k,v in vals.items() if v}
 expected=-Q(max(0,A+B+N-P),A*(P-A)*B*(P-B))
 assert vals.get(4,0)==expected,(N,P,A,B,vals,expected)
 assert all(k>=4 for k in vals) and sum(vals.values())==0
 # Evaluate E at t=1 order variable and independently verify Haar hook ratio.
 for p in range(1,P+1):
  for a in range(A+1):
   for b in range(B+1):
    exp=sum(((-1)**(i+j)) for r in range(min(p,N)) for i in (0,1) for j in (0,1) if r+i==a and r+j==b)
    actual=sum(v for (q,c,d,k),v in E.items() if (q,c,d)==(p,a,b))
    assert actual==exp,(N,p,a,b,actual,exp)
 return {'N':N,'p':P,'a':A,'b':B,'connected_coefficients_by_order':{str(k):str(v) for k,v in sorted(vals.items())},'higher_complete_companion':str(sum(v for k,v in vals.items() if k>=5))}
cases=[evaluate(5,8,2,2),evaluate(5,9,2,3),evaluate(6,10,3,3)]
out={'status':'PASS','independent_Murnaghan_Nakayama_trace_moment_log_controls':cases,'scope':'exact Haar finite companion sum, no native bound'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
