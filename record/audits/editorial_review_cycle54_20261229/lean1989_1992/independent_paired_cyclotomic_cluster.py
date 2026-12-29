#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
from random import Random
from math import gcd
r=Random(19891992);counts=Counter()
def ck(k,v):
    if not v:raise ArithmeticError(k)
    counts[k]+=1
def rg():return r.randint(-9,9),r.randint(-9,9)
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gn(a):return -a[0],-a[1]
def T(x):return 3*x[0]+2*x[1],4*x[0]+3*x[1]
def Tp(x,n):
    for j in range(n):x=T(x)
    return x
def diff(x):return ga(T(x),gn(x))
def gs(xs):
    v=(0,0)
    for x in xs:v=ga(v,x)
    return v
def geom(x,n):return gs(Tp(x,j) for j in range(n))
for _ in range(1800):
    c,d,a,b,ap,bp=[r.randrange(-100,101) for i in range(6)]
    ck('pair_phase',b*(2*c+a)+bp*(2*(c+d)-ap)==(b+bp)*(2*c+a)+bp*(2*d-a-ap))
    ck('position', ((c+a),(c+d-ap)-(c+a))==(c+a,d-a-ap))
    cp,cq,dp,dq,np,nq,jp,jq=[r.randrange(-100,101) for i in range(8)]
    ck('center_relative',(np-jp)*(cp-dp)+(nq-jq)*cq+jp*(-dp)+jq*(cq+dq)==(np-jp)*cp+nq*cq-np*dp+jq*dq)
    h=r.randrange(-9,10)
    ck('carrier_parallel',(a+h*c)*d-(b+h*d)*c==a*d-b*c)
    x,y,u,v=[r.randrange(-8,9) for i in range(4)]
    ck('split',x*u+y*v==x*(u+v)+(y-x)*v)
    ck('cubic',(c-d)**3+d**3==c*(c*c-3*c*d+3*d*d))
    n=r.randrange(8)
    ck('odd_factor',(c-d)**(2*n+1)+d**(2*n+1)==0 if c==0 else ((c-d)**(2*n+1)+d**(2*n+1))%c==0)
    ck('two_signed_sine_polynomial',(-a)*d-b*c==-(a*d+b*c))
for N in (3,5,9,15,21,41):
    G=list(product(range(N),repeat=2));mod=lambda a:tuple(v%N for v in a)
    for x in G:
      if mod(T(x))==x:
       for n in range(5):
        ck('fixed_geometric',mod(geom(x,n))==mod((n*x[0],n*x[1])))
    # exact affine fibres of arbitrary mod N linear map via translated kernel
    for _ in range(30):
      a,b,c,d=[r.randrange(N) for i in range(4)]
      A=lambda x:((a*x[0]+b*x[1])%N,(c*x[0]+d*x[1])%N)
      x0=r.choice(G);ker=[x for x in G if A(x)==(0,0)];fib=[x for x in G if A(x)==A(x0)]
      translated={mod(ga(x,x0)) for x in ker}
      ck('affine_fibre',translated==set(fib))
for n in range(1,12):
 for _ in range(60):
    w=[rg() for j in range(n)];ex=[r.randrange(9) for j in w]
    q=gs(geom(x,j) for x,j in zip(w,ex));ss=gs(w);total=gs(Tp(x,j) for x,j in zip(w,ex))
    ck('winding_range',diff(q)==ga(total,gn(ss)))
for k in range(1,9):
    sigma=tuple((i+1)%k for i in range(k))
    C=[p for p in permutations(range(k)) if all(p[sigma[i]]==sigma[p[i]] for i in range(k))]
    ck('cyclic_pedestal',len(C)==k)
    ck('base_image_bijective',sorted(p[0] for p in C)==list(range(k)))
for j in range(1,20):ck('bare_even_power_witness',41**(4*j)>41**(2*j))
for p in (2,3,5,7,41):
 for n in range(1,5):
  if p**n>20000:continue
  for m in range(n+1):
   for l in range(m,n+1):
    for _ in range(5):
       d=r.randrange(p**n);N=p**n
       actual=sum(x%p**l==0 and (x+d)%p**m==0 for x in range(N))
       ck('joint_tower_count',actual==(p**(n-l) if d%p**m==0 else 0))
       ck('divisibility_count',sum(x%p**l==0 for x in range(N))==p**(n-l))
for n in range(0,18):
 for q in (F(1,41),F(1,3),F(-1,2),F(1),F(2)):
    S=sum(q**max(i,j) for i,j in product(range(n),repeat=2))
    ck('geometric_max_closed',(1-q)**2*S==1+q-q**n*((2*n+1)-(2*n-1)*q))
    ck('geometric_max_recurrence',sum(q**max(i,j) for i,j in product(range(n+1),repeat=2))==S+(2*n+1)*q**n)
 ck('geometric_tail',40*sum(41**j for j in range(n))==41**n-1)
for m,n in product(range(51),repeat=2):ck('pair_multiplicity',(m+n)*(m+n-1)==m*(m-1)+n*(n-1)+2*m*n)
# hostile alternatives: wrong transpose sign and independent tooth assumption
ck('negative_transpose_phase',2*(1+2)-3!=2*(1+2)+3)
ck('negative_ignoring_center',(-4)**3+4**3==0 and (-4+1)**3+4**3!=0)
ck('negative_independent_tooth',sum(x%3==0 and (x+1)%3==0 for x in range(9))==0)
ck('negative_pedestal_factorial',6!=3)
print('PASS exact finite independent cases',sum(counts.values()),sorted(counts.items()))
