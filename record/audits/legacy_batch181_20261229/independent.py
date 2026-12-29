"""Exact independent finite controls. No native sampling or limiting theorem inferred."""
from itertools import product
from fractions import Fraction as F
from math import prod
n=0
def ck(x):
 global n
 if not x:raise RuntimeError('guard')
 n+=1
# Exact Gaussian integer four-phase moments (nonreal inputs as well).
phases=[(1,0),(0,1),(-1,0),(0,-1)]
def cmul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def abs2(x):return x[0]**2+x[1]**2
for d in range(2,6):
 for seed in range(20):
  u=[((seed+2*i)%5-2,(seed*3+i)%7-3) for i in range(d)]
  norm=sum(map(abs2,u)); fourth=sum(abs2(v)**2 for v in u)
  sum2=sum4=0
  for z in product(phases,repeat=d):
   re=im=0
   for a,b in zip(u,z):
    x,y=cmul(a,b);re+=x;im+=y
   a=re*re+im*im;sum2+=a;sum4+=a*a
  ck(F(sum2,4**d)==norm)
  ck(F(sum4,4**d)==2*norm**2-fourth)
# Scalar ramp contraction on exact finite real families.
b=F(1,4);L=2/b
def ramp(x):return min(F(1),max(F(0),L*(abs(x)-b/2)))
for a,v,x,y in product(range(-2,3),repeat=4):
 x=F(x,8);y=F(y,8);a=F(a,3);v=F(v,3)
 lhs=max(a+ramp(x),v+ramp(y))+max(a-ramp(x),v-ramp(y))
 rhs=max(a+L*x,v+L*y)+max(a-L*x,v-L*y)
 ck(lhs<=rhs)
ck((F(1,4)-b*b)**2/3>F(1,100))
# Laurent sum, threshold precision and coarse cluster filter tail.
def conv(a,b):
 c={}
 for i,x in a.items():
  for j,y in b.items():c[i+j]=c.get(i+j,0)+x*y
 return c
for l,s in product(range(2,15),range(1,12)):
 base={i:F(l-abs(i),l*l) for i in range(1-l,l)}
 c={0:F(1)}
 for _ in range(s):c=conv(c,base)
 ck(sum(c.values())==1 and max(map(abs,c))<=s*(l-1))
 f=conv(c,{-1:F(1,2),0:F(-1,3),1:F(1,2)})
 ck(max(map(abs,f))<=s*(l-1)+1 and sum(abs(v) for v in f.values())<=2)
# Multiplicity quantile bounds: use inner box lower density, exact rational cumulative.
for N in range(3,18):
 ell=F(1,N**2);eta=F(1,N**4)
 locations=[F(2+i//3) for i in range(N)]
 def cum(x,d):
  return sum(min(2*d,max(F(0),x-(y-d))) for y in locations)/ell
 d=ell/2
 ck(2*N*eta/ell==F(2,N))
 for j,x in enumerate(locations,1):
  ck(cum(x-d,d)<=j-1)
  if N>=5:ck(cum(x+d,d-eta)>F(j)-F(1,2))
# Heisenberg central extension with nontrivial section; exact exponent cocycle/gauge tests.
def group(g,h):
 a,b,c=g;x,y,z=h
 return a+x,b+y,c+z+a*y
def inv(g):
 a,b,c=g;return -a,-b,-c+a*b
def sec(a,mode):
 x,y=a;return x,y,0 if mode==0 else x*x-y+3*x*y
def coc(g,a,mode):
 b=(g[0]+a[0],g[1]+a[1])
 z=group(inv(sec(b,mode)),group(g,sec(a,mode)))
 ck(z[:2]==(0,0))
 return z[2]
G=list(product(range(-2,3),repeat=3));A=list(product(range(-2,3),repeat=2))
for g in G:
 for h in G[::7]:
  for a in A[::3]:
   b=(h[0]+a[0],h[1]+a[1]);c=(g[0]+b[0],g[1]+b[1])
   ck(coc(group(g,h),a,0)==coc(g,b,0)+coc(h,a,0))
   ck(coc(group(g,h),a,1)==coc(g,b,1)+coc(h,a,1))
   ck(coc(g,b,1)==coc(g,b,0)+sec(b,1)[2]-sec(c,1)[2])
# Shift conjugation orientation on bare cat charges + Følner finite boundary.
for r,a in product(range(-25,26),repeat=2):
 b=r+a;ck(-b+r==-a)
for L,r in product(range(2,80),range(-10,11)):
 F0=set(range(-L,L+1));shift={x+r for x in F0}
 ck(len(F0^shift)==2*min(abs(r),len(F0)))
# Nonsplit extension cannot replace ordered product by abelian shifts.
ck(group((1,0,0),(0,1,0))!=group((0,1,0),(1,0,0)))
print(f'PASS {n} exact independent guards; scope: four-phase moments, contraction, filter/quantile, induced cocycle/section and Følner arithmetic')
