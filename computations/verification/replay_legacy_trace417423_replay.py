#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import isqrt,comb
from collections import defaultdict

# TRACE417 independent homoclinic integer difference and strict plateau margin.
A=(3,-4,-2,3);S=(3,4,2,3)
def Mv(M,x):return (M[0]*x[0]+M[1]*x[1],M[2]*x[0]+M[3]*x[1])
def ap(M,x,n):
    for _ in range(n):x=Mv(M,x)
    return x
y=(F(1,4),F(1,8))
assert ap(A,y,2)[0]%1==y[0] and ap(A,y,2)[1]%1==y[1]
n=tuple(a-b for a,b in zip(ap(A,y,16),ap(S,y,16)))
assert all(z.denominator==1 for z in n) and n==(-313506783024,-313506783024)
l0=3+2*F(1414213562,10**9)
assert F(84)/l0**4<F(75,1000)
assert F(153,400)+F(1414213562,10**9)/6400-F(6,10**61)>F(38,100)
assert F(1,4)*(1+2/(1-l0**-32))<1
# TRACE418/419: reconstruct ordinary physical Fourier coefficients in exact rational arithmetic.
def mul(f,g):
 out={}
 for (k,l),(a,b) in f.items():
  for (u,v),(c,d) in g.items():
   key=(k+u,l+v);p,q=out.get(key,(0,0));out[key]=(p+a*c-b*d,q+a*d+b*c)
 return out
def plus(*ff):
 out={}
 for f in ff:
  for key,(a,b) in f.items():
   p,q=out.get(key,(0,0));out[key]=(p+a,q+b)
 return {k:z for k,z in out.items() if z!=(0,0)}
def scale(s,f):return {k:(s*a,s*b) for k,(a,b) in f.items()}
C=lambda m:{(m,0):(F(1,2),0),(-m,0):(F(1,2),0)}
one={(0,0):(1,0)}
R=mul(plus(one,scale(-1,C(7))),plus(one,C(1)))
Rs={(k,l):((-1 if k%2 else 1)*a,(-1 if k%2 else 1)*b) for (k,l),(a,b) in R.items()}
G=plus(C(7),scale(F(1,10),R),scale(F(1,100),mul(R,{(1,0):(0,F(-1,2)),(-1,0):(0,F(1,2))})),scale(F(1,100),mul(Rs,{(0,1):(F(-3,10),F(-2,5)),(0,-1):(F(-3,10),F(2,5))})),scale(F(-1,10),one))
assert len(G)==32 and (0,0) not in G
T=(3,2,4,3);Ti=(3,-2,-4,3)
rot=lambda p,j:ap(T,p,j) if j>=0 else ap(Ti,p,-j)
dot=lambda z,w:z[0]*w[0]+z[1]*w[1]
cm=lambda z,w:(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
v=sum(dot(z,z) for z in G.values())+2*sum(dot(z,G[rot(p,1)]) for p,z in G.items() if rot(p,1) in G)
assert v==F(1650797,4000000)
assert sum(dot(z,z) for z in G.values())==F(66033,160000)
hits=0; tot=(0,0)
# anchored full signed lag enumeration distinct from sorted-gap implementation.
for i,j in product(range(-4,5),repeat=2):
  for u,w in product(G,repeat=2):
    a,b=rot(u,i),rot(w,j);p=(-a[0]-b[0],-a[1]-b[1])
    if p in G:
      z=cm(G[p],cm(G[u],G[w]));tot=(tot[0]+z[0],tot[1]+z[1]);hits+=1
assert hits==630 and tot==(F(-141993,10000000),0)
# Fresh Cauchy margins at physical tau.
tau=F(1,10**80);R0=F(1,10**19);z=tau/R0
assert F(12,100)*10**22*z/(1-z)<F(13,10**41)
assert F(36,100)*10**33*z/(1-z)<F(4,10**29)
# Pell 105 finite exclusion margins.
h,v=1,0
for i in range(105):h,v=h+2*v,h+v
assert h==7769927470067109254612252866121474934193
assert 210*h*tau<F(164,10**40) and F(10500,h*h)<F(2,10**76)
assert (F(94,1000)*9*F(355,113)/2+F(164,10**40))**2<F(18,10)
# TRACE420 visitor count uniform-origin discrete exact counterpart, arbitrary multiple winding spans.
visits=0
for n in range(1,25):
 for a in range(-3,4):
  for b in range(a,a+2*n+2):
    for w in range(1,5):
      # integer origin, half-open visited interval [−b,w−a); image intervals overlap permitted
      assert sum(sum(-b<=m*n-x<w-a for m in range(-10,11)) for x in range(n))==w+b-a
      visits+=1
# TRACE422 discrete tent momentum and Cauchy bounds, bare grid example.
tent=0
for N in range(3,602,2):
    L=isqrt(N)
    u=[max(L-abs(x),0) for x in range(-N//2+1,N//2+1)]
    sq=sum(x*x for x in u);diff=sum((u[(i+1)%N]-u[i])**2 for i in range(N))
    assert diff==2*L and 3*sq==2*L**3+L
    assert F(diff,sq)<=F(3,L*L)
    tent+=1
assert ap(Ti,(1,0),3)==(99,-140)
assert F(24,100)*z**3/(1-z)<F(25,10**185)
assert F(2)*F(6,100)*16*z**3/(1-z)<F(21,10**184)
# TRACE423 exact quadratic risk identity with classical diagonal POVM, varying probabilities and outcomes.
riskcases=0
for t0,t1,y0,y1 in product([F(-1),F(0),F(3,2)],repeat=4):
 for p0,p1 in product([F(0),F(1,3),F(1)],repeat=2):
    # normalized trace on two eigenvalues, each row conditional probabilities.
    riskm=-2*F(1,2)*(t0*(p0*y0+(1-p0)*y1)+t1*(p1*y0+(1-p1)*y1))+F(1,2)*(p0*y0*y0+(1-p0)*y1*y1+p1*y0*y0+(1-p1)*y1*y1)
    cost=F(1,2)*(p0*(t0-y0)**2+(1-p0)*(t0-y1)**2+p1*(t1-y0)**2+(1-p1)*(t1-y1)**2)
    assert riskm==-F(1,2)*(t0*t0+t1*t1)+cost
    riskcases+=1
print(dict(homoclinic_integer=(-313506783024,-313506783024),third_cumulant_triples=hits,visitor_cases=visits,tent_cases=tent,quadratic_risk_cases=riskcases,cauchy_margins='strict'))
