from itertools import product,combinations,permutations
from fractions import Fraction as F
from math import factorial
from collections import Counter
import random
rng=random.Random(1712014)
counts=Counter()
def check(q,k):
 if not q: raise ArithmeticError(k)
 counts[k]+=1
def packs(n,d):
 ans=[]
 for k in range(n//d+1):
  for m in combinations(range(n),k):
   occupied=[(j+i)%n for j in m for i in range(d)]
   if len(occupied)==len(set(occupied)): ans.append(m)
 return ans
def two_cost(w,m):return sum(w[j] for j in m),sum(w[(j+1)%len(w)] for j in m)
for n in range(3,12):
 ms=packs(n,2)
 ws=list(product((1,2,4),repeat=n)) if n<=5 else [tuple(rng.randrange(1,20) for _ in range(n)) for _ in range(130)]
 for w in ws:
  S=sum(w);cs=[two_cost(w,m) for m in ms];rev=tuple(w[-i%n] for i in range(n))
  for i,m in enumerate(ms):
   check(two_cost(rev,tuple((-j-1)%n for j in m))==cs[i][::-1],'2013 exact reversal')
  # Every integral budget and fractional midpoint, including wrap.
  for t2 in range(1,2*S):
   t=F(t2,2);b=min(t,S-t)
   i=max((i for i,(l,r) in enumerate(cs) if l<=b),key=lambda i:len(ms[i]))
   M=ms[i];k=len(M);fixed=max(len(m) for m,(l,r) in zip(ms,cs) if l<=t and r<=S-t)
   check(0<=k-fixed<=2,'2013 exact two-site bound')
   check(fixed>=max(0,n*b//S-2),'2013 minimax')
   if t>S/2 or k<=2:continue
   l,r=cs[i]
   if r<=S-t:continue
   # Verify actual construction, not merely its budget optimum.
   seq=[l]
   for j in M:seq.append(seq[-1]-w[j]+w[(j+1)%n])
   p=next(i for i in range(k) if min(seq[i],seq[i+1])<=t<=max(seq[i],seq[i+1]))
   lam=F(t-seq[p],seq[p+1]-seq[p]) if seq[p]!=seq[p+1] else F(1,2)
   coeff=[F(0)]*n
   for i,j in enumerate(M):
    coeff[j]=F(i>p)+(1-lam if i==p else 0)
    coeff[(j+1)%n]=F(i<p)+(lam if i==p else 0)
   check(sum(x*g for x,g in zip(coeff,w))==t,'2013 transition exact budget')
   keep=tuple((j+int(i<p))%n for i,j in enumerate(M) if i not in {p,(p-1)%k})
   check(len(keep)==k-2 and len(set(keep))==len(keep),'2013 erase two')
   check(all(coeff[j]==1 and coeff[(j+1)%n]==0 for j in keep),'2013 support disjointness')
   kl,kr=two_cost(w,keep)
   check(kl<=t and kr<=S-t,'2013 converted budget')
   # Complete array of displacements, exact residual budget.
   free=set(range(n))-{k for j in keep for k in (j,(j+1)%n)}
   cap=S-kl-kr;rho=F(t-kl,cap) if cap else F(0)
   ds=[F(0)]*n
   for j in keep:ds[j]=w[j]
   for j in free:ds[j]=rho*w[j]
   check(sum(ds)==t and all(0<=x<=g for x,g in zip(ds,w)),'2013 realizable lift budget')
   eps=F(1,7);strict=[(1-eps)*x+eps*(t/S)*g for x,g in zip(ds,w)]
   check(sum(strict)==t and all(0<x<g for x,g in zip(strict,w)),'2013 strict regularization')
# 2014 independent terminal sum construction, cycle conflict and pressure.
for n in range(2,15):
 for d in range(2,n+1):
  ms=packs(n,d);K=n//d
  vertices={j:set((j+i)%n for i in range(d)) for j in range(n)}
  if n>=2*d:
   for m in ms:
    for j in range(n):
     check(sum(bool(vertices[j]&vertices[k]) for k in m)<=2,'2014 conflict degree')
  for _ in range(35):
   w=tuple(rng.randrange(1,15) for _ in range(n));S=sum(w)
   c=[sum(sum(w[(j+k)%n] for k in range(i,d-1)) for i in range(d-1)) for j in range(n)]
   check(c==[sum((k+1)*w[(j+k)%n] for k in range(d-1)) for j in range(n)],'2014 terminal price')
   costs=[min(sum(c[j] for j in m) for m in ms if len(m)==k) for k in range(K+1)]
   slopes=[costs[k+1]-costs[k] for k in range(K)]
   check(slopes[-1]>0 and all(0<x<=y for x,y in zip(slopes,slopes[1:])),'2014 convex conflict exchange')
   # Cost units chosen so total circumference S. Scan budget, including fractional.
   for q in (F(j,2) for j in range(0,2*S,3)):
    k=max(i for i,v in enumerate(costs) if v<=q)
    check(k>=min(K,(n*q//S)//(d*(d-1)//2)),'2014 minimax')
    t=F(0) if k==K else 1/F(slopes[k])
    pressure=max(len(m)-t*sum(c[j] for j in m) for m in ms)
    target=k if k==K else k+(q-costs[k])/slopes[k]
    check(t*q+pressure==target and k<=target<k+1,'2014 pressure dual')
# Exact Fourier Taylor determinant in gap variables for d=2,3,4 using
# sparse rational polynomials and simplex monomial integral (factor pi omitted).
def pmul(a,b):
 out={}
 for p,x in a.items():
  for q,y in b.items():
   r=tuple(i+j for i,j in zip(p,q));out[r]=out.get(r,F(0))+x*y
 return {k:v for k,v in out.items() if v}
def add(a,b,s=1):
 c=dict(a)
 for k,v in b.items():c[k]=c.get(k,F(0))+s*v
 return {k:v for k,v in c.items() if v}
def parity(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
for d in (2,3,4):
 r=d-1;m=d*r;maxpow=m+2
 # indices (z power, gap powers); y_i=sum gap_j,j<i.
 zero=(0,)*(r+1);det={}
 for p in permutations(range(d)):
  pol={zero:F(1)}
  for i,j in enumerate(p):
   base={}
   for k in range(min(i,j),max(i,j)):
    exp=[0]*(r+1);exp[0]=1;exp[k+1]=1;base[tuple(exp)]=F(1)
   term={zero:F(1)};power={zero:F(1)}
   for k in range(2,maxpow+1,2):
    power=pmul(pmul(power,base),base)
    term=add(term,power,F((-1)**(k//2),factorial(k+1)))
   pol={k:v for k,v in pmul(pol,term).items() if k[0]<=maxpow}
  det=add(det,pol,parity(p))
 check(all(k[0]>=m for k in det),'2014 determinant vanishing powers')
 def integral(deg):
  val=F(0)
  for k,v in det.items():
   if k[0]!=deg:continue
   a=k[1:];num=factorial(0);den=factorial(sum(a)+r)
   for j,p in enumerate(a):num*=factorial(p);den*=(j+1)**(p+1)
   val+=v*F(num,den)
  return val
 A,E=integral(m),integral(m+2)
 check(A>0 and E<0,'2014 determinant integral signs')
 if d==2:check((A,E)==(F(1,9),-F(2,225)),'2014 d2 coefficients')
 if d==3:check(A==F(1,453600),'2014 d3 leading coefficient')
 nu=d*d-1;C0=F(nu,nu+1)*A;C2=F(nu+2,nu+3)*E;v=-C2/((nu+1)*C0)
 check(E-C2==E+A*nu*v==E/(nu+3),'2014 optimization coefficient')
 print('d',d,'A / pi^m',A,'E / pi^(m+2)',E)
print(dict(sorted(counts.items())))
print('TOTAL',sum(counts.values()))
