#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter
from random import Random
r=Random(19651968); counts=Counter()
def ck(k,v):
    if not v: raise ArithmeticError(k)
    counts[k]+=1
def ga(a,b): return a[0]+b[0],a[1]+b[1]
def gn(a): return -a[0],-a[1]
def gm(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gc(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def gs(xs):
    v=(0,0)
    for x in xs:v=ga(v,x)
    return v
def gp(a,k):
    t=(1,0)
    for j in range(k):t=gm(t,a)
    return t
def rg():return r.randint(-9,9),r.randint(-9,9)
unit=[(1,0),(0,1),(-1,0),(0,-1)]
zs=unit+[(F(3,5),F(4,5)),(F(-2,5),F(1,5)),(F(0),F(0)),(F(-1,2),F(1,3))]
for n in range(1,11):
 for _ in range(70):
    x=[rg() for i in range(n)]; B=[r.randrange(2) for i in x]; H=[r.randrange(2) for i in x]; z=r.choice(zs)
    y=[v if b else gm(z,v) if h else (0,0) for v,b,h in zip(x,B,H)]
    loss=sum(n2(v)-n2(u) for v,u in zip(x,y)); bad=sum(n2(v) for v,b in zip(x,B) if not b)
    ck('softloss_exact',loss==sum(0 if b else (1-n2(z))*n2(v) if h else n2(v) for v,b,h in zip(x,B,H)))
    ck('softloss_range',(1-n2(z))*bad<=loss<=bad)
    ck('soft_movement',sum(n2(ga(v,gn(u))) for v,u in zip(y,x))<=4*bad)
    ell=[F(r.randrange(-8,9),7) for i in x]
    ck('movement_count',sum(ell)**2<=n*sum(t*t for t in ell))
for a,b,c in product(range(-8,9),repeat=3):ck('triple_budget',(a+b)**2+(a+2*b+c)**2<=8*(a*a+b*b+c*c))
for k in range(100):
    delta=F(k,41); L=delta/(8+2*delta);ck('nonzero_witness',delta*(1-2*L)==8*L)
    ck('half_disk_geom',sum(2**j for j in range(k+1))==2**(k+1)-1)
for n in range(1,7):
  for _ in range(36):
    rows=[[r.choice((-1,0,1)) for i in range(n)] for j in range(3)]
    sig=list(zip(*rows)); bits=[tuple((x==1,x==-1) for x in z) for z in sig]
    for i,j in product(range(n),repeat=2):ck('signed_atom_bits',(sig[i]==sig[j])==(bits[i]==bits[j]))
    x=[r.randrange(-6,7) for i in range(n)]
    for row in rows:
      ck('reversal',sum(-a*b for a,b in zip(row,x))==-sum(a*b for a,b in zip(row,x)))
    for a,b in product(range(n),repeat=2):
      for eta in (-1,1):
        ck('pair_row',sum(((i==a)-eta*(i==b))*x[i] for i in range(n))==x[a]-eta*x[b])
    for p in permutations(range(n)):
      if all(sig[i]==sig[p[i]] for i in range(n)):
        ck('singleton',all(p[i]==i for i in range(n) if sig.count(sig[i])==1))
      if n>=3:
        S,T={0,1},{0,2}
        if {p[i] for i in S}==S and {p[i] for i in T}==T:ck('overlapping_pair',p[0]==0)
    z=r.choice(zs); mask=[r.randrange(2) for i in range(n)]; t=(1,0)
    for b in mask:t=gm(t,z if b else (1,0))
    ck('invariant_monomial',t==gp(z,sum(mask)))
def M(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def I():return [[F(1),F(0)],[F(0),F(1)]]
def mat():return [[F(r.randint(-3,3)) for j in range(2)] for i in range(2)]
def inv(A):
    a,b=A[0];c,d=A[1];D=a*d-b*c
    return [[d/D,-b/D],[-c/D,a/D]]
def seq(xs):
    y=I()
    for x in xs:y=M(x,y)
    return y
for n in range(1,8):
 for _ in range(40):
    G=[]
    for j in range(n+1):
      k=mat()
      while k[0][0]*k[1][1]==k[0][1]*k[1][0]:k=mat()
      G.append(k)
    H=list(map(inv,G)); A=[mat() for j in range(n)]
    B=[M(M(H[j+1],A[j]),G[j]) for j in range(n)]
    ck('gauge_chronological',seq(B)==M(M(H[-1],seq(A)),G[0]))
    for j in range(n-1):ck('gauge_pair',M(B[j+1],B[j])==M(M(M(H[j+2],A[j+1]),A[j]),G[j]))
for N in (3,5,7,9,15,21,27,41):
    pairs=list(product(range(N),repeat=2)); image=Counter(((4*a)%N,(3*a+b)%N) for a,b in pairs)
    ck('endpoint_uniform',len(image)==N*N and set(image.values())=={1})
    for x,y in pairs:
        a=pow(4,-1,N)*x%N;b=(y-3*a)%N
        ck('endpoint_reconstruct',(4*a%N,(3*a+b)%N)==(x,y))
# actual independent chronological weighted sums, noncommutative matrices
def sumM(xs):
    z=[[F(0),F(0)],[F(0),F(0)]]
    for x in xs:z=[[u+v for u,v in zip(a,b)] for a,b in zip(z,x)]
    return z
for _ in range(180):
    A=[mat() for i in range(3)];B=[mat() for j in range(4)]
    ck('product_law_order',sumM(M(b,a) for b in B for a in A)==M(sumM(B),sumM(A)))
for q,u in product(range(5),repeat=2):
  for _ in range(24):
    x,y=rg(),rg();g=r.choice(unit+[(F(3,5),F(4,5))])
    left=gm(gm(gp(gm(g,x),q+u),gp(gc(gm(g,x)),q)),gp(gc(gm(g,y)),u))
    right=gm(gm(gp(x,q+u),gp(gc(x),q)),gp(gc(y),u))
    ck('mixed_phase_strip',left==right)
    ck('radial',n2(gm(g,x))**q==n2(x)**q)
for n in range(1,9):
 for _ in range(48):
    W=[rg() for i in range(n)]; g=[r.choice(unit) for i in range(n)]
    ck('phase_robust',n2(gs(gm(a,b) for a,b in zip(g,W)))<=n*sum(map(n2,W)))
    b=[F(r.randrange(-7,8),5) for i in range(n)];V=F(3,7)
    ck('charge_var',sum(b[i]*b[j]*(V if i==j else 0) for i,j in product(range(n),repeat=2))==V*sum(t*t for t in b))
    if sum(b):ck('charge_nonzero',V*sum(t*t for t in b)>0)
# Negative controls: noncontractive z, even composite endpoint basis, wrong chron order, dropped shared phase.
ck('negative_expansive_phase',1-n2((2,0))<0)
ck('negative_nonunit_basis',len({(4*a%6,(3*a+b)%6) for a,b in product(range(6),repeat=2)})<36)
A=[[0,1],[0,0]];B=[[0,0],[1,0]]
ck('negative_order',M(A,B)!=M(B,A))
ck('negative_phase_unstripped',gm((0,1),(3,0))!=(3,0))
print('PASS exact finite independent cases',sum(counts.values()),sorted(counts.items()))
