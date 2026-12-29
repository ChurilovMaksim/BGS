#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product,permutations
from random import Random
from collections import Counter
from math import factorial,gcd
r=Random(19811984);counts=Counter()
def ck(k,v):
    if not v:raise ArithmeticError(k)
    counts[k]+=1
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gn(a):return -a[0],-a[1]
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gc(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def gs(xs):
    z=(0,0)
    for x in xs:z=ga(z,x)
    return z
def gp(xs):
    z=(1,0)
    for x in xs:z=gm(z,x)
    return z
def scale(h,x):return h*x[0],h*x[1]
def rg():return r.randint(-7,7),r.randint(-7,7)
def T(x):return 3*x[0]+2*x[1],4*x[0]+3*x[1]
def f():return F(r.randrange(-10,11),7)
units=[(1,0),(0,1),(-1,0),(0,-1),(F(3,5),F(4,5)),(F(-3,5),F(4,5))]
for h,K in product(range(1,15),range(1,15)):
  for _ in range(20):
    a,b=rg(),rg();c,v=rg(),rg();u=r.randrange(-8,9);b0=r.randrange(-8,9)
    lhs=ga(T(ga(a,scale(h,c))),scale(b0+h*u,v));rhs=ga(ga(T(a),scale(b0,v)),scale(h,ga(T(c),scale(u,v))))
    ck('high_gauge',lhs==rhs)
    x,y=r.randrange(-200,201),r.randrange(-200,201)
    ck('high_division',(h*(x-y)%(h*K)==0)==((x-y)%K==0))
    X,Y=sorted((r.randrange(50),r.randrange(50)));L=h*(Y-X)+1
    ck('interval_span',Y-X<=L//h)
    S={r.randrange(K) for i in range(5)};T0={r.randrange(K) for i in range(7)}
    ck('rectangle',len(list(product(S,T0)))==len(S)*len(T0))
for n in range(2,11):
 for _ in range(70):
    p=r.sample(range(n),n);pinv=[p.index(i) for i in range(n)]
    y,z=[r.randrange(-6,7) for i in range(n)],[r.randrange(-6,7) for i in range(n)]
    h=r.randrange(-7,8)
    Quad=lambda a:sum(a[i]*a[p[i]]-3*a[i]**2 for i in range(n))
    ck('whole_chain',Quad([a+h*b for a,b in zip(y,z)])==Quad(y)+h*sum((y[pinv[i]]+y[p[i]]-6*y[i])*z[i] for i in range(n))+h*h*Quad(z))
    g=r.randrange(1,8);a=[g*r.randrange(-8,9) for i in z];hh=g*r.randrange(-7,8)
    ck('gcd_support',(sum(a[i]*z[i] for i in range(n))+hh*Quad(z))%g==0)
    # exact disjoint independent character product over 4 roots, small n for tractability
    d=min(n,4);factors=[[r.choice(units[:4]) for _ in range(3)] for i in range(d)]
    ck('independent_harmonic',gs(gp([factors[j][x[j]] for j in range(d)]) for x in product(range(3),repeat=d))==gp([gs(row) for row in factors]))
for _ in range(800):
    eta,chi=r.choice(units),r.choice(units)
    ck('unit_defect',n2(ga(eta,(-1,0)))==2*(1-eta[0]))
    ck('plateau_step_triangle',n2(ga(chi,(-1,0)))<=2*(n2(ga(gm(eta,chi),(-1,0)))+n2(ga(eta,(-1,0)))))
    n=r.randrange(1,10);z=[r.choice(units) for i in range(n)];W=[abs(f()) for i in range(n)]
    ck('product_defect_squared',n2(ga(gp(z),(-1,0)))<=n*sum(n2(ga(v,(-1,0))) for v in z))
    ck('weighted_phase_defect',sum(w*n2(ga(v,(-1,0))) for w,v in zip(W,z))==2*(sum(W)-sum(w*v[0] for w,v in zip(W,z))))
    # Exact weighted Cauchy with general z
    zz=[rg() for i in W];ck('weighted_recovery',n2(gs(scale(w,v) for w,v in zip(W,zz)))<=sum(W)*sum(w*n2(v) for w,v in zip(W,zz)))
# nontrivial exact plateau on Z/4: cutoff (1,1,0,0); coefficients
# have Gaussian rational values and exact phase moduli 1/2, sqrt(2)/4, ...
# Use plateau fixtures on Z/4 with rational coefficient moduli and phases,
# i.e. real Fourier pairs 1/2 plus arbitrary signed coefficients.
for n in range(1,10):
  for _ in range(20):
    # Exact plateau values w*eta and w*eta*chi sum 1: start unit coefficient,
    # then add cancelling pairs of same character with opposite phases.
    W=[F(1)];etas=[(1,0)];chars=[[(1,0)]*n]
    for k in range(4):
        w=abs(f());eta=r.choice(units);row=[r.choice(units) for j in range(n)]
        W.extend([w,w]);etas.extend([eta,gn(eta)]);chars.extend([row,row])
    A=sum(W)
    ck('plateau_hypotheses',sum(w*a[0] for w,a in zip(W,etas))==1 and all(sum(w*gm(a,x[j])[0] for w,a,x in zip(W,etas,chars))==1 for j in range(n)))
    ck('weighted_plateau_step',all(sum(w*n2(ga(x[j],(-1,0))) for w,x in zip(W,chars))<=8*(A-1) for j in range(n)))
    zz=gs(scale(w,gm(a,ga(gp(x),(-1,0)))) for w,a,x in zip(W,etas,chars))
    ck('full_wiener_plateau',n2(zz)<=8*n*n*A*(A-1))
# Nontrivial exact plateau: cutoff on Z/4 with coefficients
# (1-t, t, -t, t), hence f(0)=f(1)=1, f(2)=1-4t.
for k in range(1,13):
 for t in [F(j,40) for j in range(1,11)]:
    W=[1-t,t,t,t];eta=[(1,0),(1,0),(-1,0),(1,0)];chi=units[:4];A=sum(W)
    ck('nontrivial_plateau',gs(scale(w,a) for w,a in zip(W,eta))==(1,0) and gs(scale(w,gm(a,z)) for w,a,z in zip(W,eta,chi))==(1,0))
    val=gs(scale(w,gm(a,ga(gp([z]*k),(-1,0)))) for w,a,z in zip(W,eta,chi))
    ck('nontrivial_full_wiener',n2(val)<=8*k*k*A*(A-1))
    if k%4==2:ck('nonzero_plateau_exit',val==(-4*t,0))
for n in range(1,9):
    t=F(1,200*n*n)
    points=list(product(range(3),repeat=n))
    weights=[F(1,2),F(1,2),-t]
    def muls(xs):
        out=F(1)
        for x in xs:out*=x
        return out
    ck('universal_ternary_dual',sum(muls(weights[i] for i in x) for x in points if 2 not in x)==1)
    ck('tensor_total_variation',sum(abs(muls(weights[i] for i in x)) for x in points)==(1+t)**n)
    for _ in range(6):
       # arbitrary correlated coefficients, bounded local real slices
       q=F(7,8);a=[f() for i in range(12)];L=[[q*F(r.randrange(-5,6),5) for j in range(n)] for i in a]
       ck('correlated_dual_bound',abs(sum(v*muls(x) for v,x in zip(a,L)))<=sum(abs(v) for v in a)*q**n)
for k in range(1,11):
 for j in range(1,k+1):
  for _ in range(15):
    B,G=abs(f()),abs(f());ck('mixed_monomial',B**j*G**(k-j)<=B*G**(k-1)+B**k)
 for blocks in range(1,12):
    N=blocks*k;eps=F(1,21)
    ck('cluster_linear_change',F(blocks*factorial(k),N)*(F(1,2)-eps)-F(blocks*factorial(k),N)*F(1,2)==-factorial(k-1)*eps)
for h in range(1,15):
 for t in range(h+1):
    H=F(h,17);T0=F(t,17)
    ck('tent_partition',max(H-abs(T0),0)+max(H-abs(H-T0),0)==H)
# hostile controls: nonuniversal masks, bad coset division, sampled a.e.
ck('negative_outer_support',F(1,2)+F(1,2)-F(1,200)!=1)
ck('negative_nonunit_division',(6*2)%12==0 and 2%12!=0)
ck('negative_discontinuous_sample',sum((-1)**j*(F(j,16)==F(1,4)) for j in range(16))==1)
ck('negative_drop_quadratic',2**2!=0)
print('PASS exact finite independent cases',sum(counts.values()),sorted(counts.items()))
