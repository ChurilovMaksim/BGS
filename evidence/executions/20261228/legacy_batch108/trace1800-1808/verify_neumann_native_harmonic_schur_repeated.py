#!/usr/bin/env python3
"""Exact finite repeated/mismatched completion and positive modulus controls.
Synthetic dependent-tilt arithmetic, not physical spectral numerics.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter,defaultdict
from itertools import product,permutations
from math import comb,factorial,ceil
from fractions import Fraction as F
import sympy as sp

def inv(p):return tuple(p.index(i)for i in range(len(p)))
def compose(p,q):return tuple(p[q[i]]for i in range(len(p)))
def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i in seen:continue
  k=0;j=i
  while j not in seen:seen.add(j);k+=1;j=p[j]
  out.append(k)
 return out
def leng(p):return len(p)-len(cycles(p))
def p0(p):
 z=1
 for n in cycles(p):z*=comb(2*(n-1),n-1)//n
 return z

def matches(a,b):
 aa=defaultdict(list);bb=defaultdict(list)
 for i,x in enumerate(a):aa[x].append(i)
 for i,x in enumerate(b):bb[x].append(i)
 if set(aa)!=set(bb)or any(len(aa[x])!=len(bb[x])for x in aa):return []
 out=[];keys=list(aa)
 for choices in product(*(permutations(bb[x])for x in keys)):
  p=[0]*len(a)
  for x,ls in zip(keys,choices):
   for i,j in zip(aa[x],ls):p[i]=j
  out.append(tuple(p))
 return out

def defect(a,b):return len(a)-sum((Counter(a)&Counter(b)).values())
def discrepancy(a,b):return {x:Counter(a)[x]-Counter(b)[x]for x in set(a)|set(b)}
def complete(a,b,sigma):
 r=len(a);R=len(sigma);al=[None]*r
 for i in range(r):
  if sigma[i]<r:assert a[i]==b[sigma[i]];al[i]=sigma[i]
 P=[i for i in range(r)if al[i] is None];Q=[j for j in range(r)if j not in al];assert len(P)==len(Q)<=R-r
 D=discrepancy(a,b);res=discrepancy([a[i]for i in P],[b[j]for j in Q]);assert all(res.get(x,0)==v for x,v in D.items())
 for x in sorted(set(a)|set(b)):
  left=[i for i in P if a[i]==x];right=[j for j in Q if b[j]==x]
  for i,j in zip(left,right):al[i]=j;P.remove(i);Q.remove(j)
 for i,j in zip(P,Q):assert a[i]!=b[j];al[i]=j
 al=tuple(al);assert sorted(al)==list(range(r))
 assert sum(a[i]!=b[al[i]]for i in range(r))==defect(a,b)
 assert sum(i!=j for i,j in zip(sigma,al+tuple(range(r,R))))<=2*(R-r)
 return al

# Full exhaustive repeated/mismatched rows (binary through r=4,d=2; ternary r≤2).
cases=augmented=unmatched=forbidden=fibres=0
for alphabet,rmax in ((2,4),(3,2)):
 for r in range(1,rmax+1):
  for d in range(1,min(2,r)+1):
   R=r+d
   for labels in product(range(alphabet),repeat=2*R):
    a,b=labels[:r],labels[r:2*r];u,v=labels[2*r:2*r+d],labels[2*r+d:]
    sigmas=matches(a+u,b+v);D=defect(a,b);cases+=1
    if D>d:assert not sigmas;forbidden+=1
    counts=Counter()
    for sigma in sigmas:
     al=complete(a,b,sigma);counts[al]+=1;augmented+=1
     if D:unmatched+=1
    assert all(n<=R**(4*d)for n in counts.values());fibres+=len(counts)
print('original/aux label cases',cases,'augmented assignments',augmented,'unmatched assignments',unmatched,'defect-forbidden',forbidden,'completion fibers',fibres)

# Stabilizer pairs for all row/column partition label patterns through k=5.
def partitions(k):
 out=[(0,)]
 for _ in range(k-1):out=[s+(j,)for s in out for j in range(max(s)+2)]
 return out
paircases=cosets=0;haar_cases=0
for k in range(1,6):
 pp=list(permutations(range(k)));parts=partitions(k);groups={a:[p for p in pp if all(a[i]==a[p[i]]for i in range(k))]for a in parts}
 N=257
 if k<=3:
  G=sp.Matrix(len(pp),len(pp),lambda i,j:N**len(cycles(compose(inv(pp[i]),pp[j]))));WG=G.inv();wg={p:F(WG[0,i])for i,p in enumerate(pp)}
 for a,b in product(parts,repeat=2):
  A,B=groups[a],groups[b];h=len(set(A)&set(B));expect=1
  for n in Counter(zip(a,b)).values():expect*=factorial(n)
  assert h==expect
  count=Counter(compose(inv(x),y)for x in A for y in B)
  assert set(count.values())=={h} and count[tuple(range(k))]==h
  absolute=sum((F(n*p0(pi),N**(k+leng(pi)))for pi,n in count.items()),F(0));base=F(h,N**k)
  assert base<=absolute<=base/(1-F(4*k*k,N))
  paircases+=1;cosets+=len(count)
  if k<=3:
   moment=sum((n*wg[pi]for pi,n in count.items()),F(0));assert moment>0
   # Finite direct exact Haar positive-moment leading check with generous margin.
   assert abs(moment/base-1)<=F(20*k*k,N)
   haar_cases+=1
print('stabilizer row-column partition cases',paircases,'attainable cosets',cosets,'exact Haar factorial cases',haar_cases)

# Correlated synthetic common-scale mixture of exponentials. Its mixed moments
# are factorial times E Y^K; verify adjacent ratio variance, not independence.
ratio_cases=0
for r in (100,200,500):
 ys=(1-F(1,10*r),1+F(1,10*r))
 def scale(K):return (ys[0]**K+ys[1]**K)/2
 eps=max(abs(scale(K)-1)for K in range(r+1));assert eps<F(1,2)
 for ks in ((5,10),(10,20,30),(25,30,35),(30,40)):
  K=sum(ks)
  if K+2>r:continue
  for k in ks:
   m1=(k+1)*scale(K+1)/scale(K);m2=(k+1)*(k+2)*scale(K+2)/scale(K)
   variance=m2-2*(k+1)*m1+(k+1)**2
   assert 0<=variance<=k+1+12*eps*(k+1)**2
   assert abs(m1/(k+1)-1)<=4*eps
   assert abs(m2/((k+1)*(k+2))-1)<=4*eps
   ratio_cases+=1
# Exact rounding and joint degree budget examples (strict margin eta=1/10).
rounding=0
for d in (1,2,4,8):
 for t in (40,80,160):
  ts=[F(t+i,1)+F(i,3)for i in range(d)];delta=F(1,5);S=sum(ts);r=ceil(2*S);ks=[ceil((1+delta)*x)for x in ts]
  assert S<=F(9,10)*r and sum(ks)+2<=r
  for k,x in zip(ks,ts):
   assert x<=k+1-delta*x/2 and k+1+delta*x/2<=(1+2*delta)*x
   assert F(k,1)/((1+2*delta)*x)>=(1+delta)/(1+2*delta)
   rounding+=1
print('dependent tilt exact moment-ratio guards',ratio_cases,'joint rounding guards',rounding)
