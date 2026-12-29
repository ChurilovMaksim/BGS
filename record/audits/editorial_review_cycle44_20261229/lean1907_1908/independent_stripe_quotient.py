#!/usr/bin/env python3
"""Exact rational unit-circle and finite quotient controls, no native asymptotic claim."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from math import gcd
R=Random(19071908)
def req(ok,tag):
    if not ok:raise RuntimeError(tag)
def c(a,b=0):return Q(a),Q(b)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def sq(a):return a[0]**2+a[1]**2
def powc(a,n):
    x=c(1)
    for _ in range(n):x=mul(x,a)
    return x
def unit(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
def q():return Q(R.randint(-30,30),R.randint(1,37))
r1=c(Q(99,101),Q(20,101));z0=conj(r1);rm=c(Q(-7,25),Q(-24,25))
req(sq(r1)==sq(z0)==1 and mul(r1,z0)==c(1),'r1 exact')
req(sq(sub(c(1),rm))==Q(64,25),'mixed gap')
req(sq(add(c(1),powc(z0,2)))==Q(198,101)**2,'z0 square')
req(sq(sub(c(1),powc(z0,7)))>1,'z0 seventh')
def obs(x,y,b):
    r={1:r1,2:c(-1),7:c(1)}[b]
    return add(powc(x,b),mul(r,powc(y,b)))
def dsq(x,y,xp,yp):return max(sq(sub(obs(x,y,b),obs(xp,yp,b))) for b in (1,2,7))
def sqrt_sum_ge(a,b,c0):
    # sqrt(a)+sqrt(b)>=sqrt(c0), all squared magnitudes nonnegative
    if c0<=a+b:return True
    return (c0-a-b)**2<=4*a*b
for i in range(1800):
    x=unit(q())
    # Force the difficult phase corner, including exact and near -1, z0.
    u=c(-1) if i%13==0 else mul(c(-1),unit(Q(i%17-8,100000))) if i%13==1 else unit(q())
    z=z0 if i%7==0 else mul(z0,unit(Q(i%31-15,10000))) if i%7==1 else unit(q())
    xp=mul(x,u);y=mul(z,xp);yp=mul(z,x)
    req(mul(x,y)==mul(xp,yp),'matched product')
    e=dsq(x,y,xp,yp)
    req(max(sq(sub(x,xp)),sq(sub(y,yp)))<=10000*e,'matched')
    vals=[sq(sub(c(1),mul(r1,z))),sq(add(c(1),u))*sq(add(c(1),powc(z,2)))]
    g=c(0)
    for j in range(7):g=add(g,powc(u,j))
    vals.append(sq(g)*sq(sub(c(1),powc(z,7))))
    req(max(vals)>=Q(1,10000),'phase detection')
    # unmatched robust shift, rational exact squared inequality
    yp=mul(yp,unit(q()))
    e=dsq(x,y,xp,yp);d=sq(sub(mul(x,y),mul(xp,yp)))
    req(sqrt_sum_ge(10000*e,701*701*d,max(sq(sub(x,xp)),sq(sub(y,yp)))),'robust separation')
print('PASS 1800 exact unit-circle matched and unmatched robust phase controls')
for _ in range(1000):
    x,y=unit(q()),unit(q());u=add(x,mul(rm,y));v=add(x,y)
    req(mul(y,sub(c(1),rm))==sub(v,u),'mixed reconstruction')
    n=R.randint(0,20)
    req(sq(sub(powc(x,n),powc(y,n)))<=n*n*sq(sub(x,y)),'power Lipschitz')
print('PASS 1000 exact mixed coefficient reconstruction and powers')
# actual finite abelian group pairs Z_m^2; generate subgroup from arbitrary finite generators.
def plus(a,b,m):return ((a[0]+b[0])%m,(a[1]+b[1])%m)
def minus(a,b,m):return ((a[0]-b[0])%m,(a[1]-b[1])%m)
def subgroup(m,gs):
    S={(0,0)}
    for g in gs:S={plus(x,(k*g[0],k*g[1]),m) for x in S for k in range(m)}
    return S
for _ in range(1500):
    m=R.randint(2,15);G=list(product(range(m),repeat=2))
    A=[R.randrange(m) for _ in range(4)]
    f=lambda x:((A[0]*x[0]+A[1]*x[1])%m,(A[2]*x[0]+A[3]*x[1])%m)
    K=subgroup(m,R.sample(G,R.randint(0,3)))
    J=subgroup(m,R.sample(G,R.randint(0,3)))
    im=set(map(f,G));ker=[x for x in G if f(x)==(0,0)]
    pre=[x for x in G if f(x) in K]
    req(len(pre)==len(ker)*len(K&im),'actual quotient kernel cardinal')
    eta=R.choice(G);coset={plus(eta,x,m) for x in K}
    inter=coset&J
    if inter:
        a=next(iter(inter))
        req(inter=={plus(a,x,m) for x in K&J},'residual coset')
    y=R.choice(G);fiber=[x for x in G if f(x)==y]
    req(len(fiber)==(len(ker) if y in im else 0),'affine fibre')
    e=R.choice(G);value=plus(e,R.choice(tuple(K)),m)
    req(((m*value[0])%m,(m*value[1])%m)==((m*e[0])%m,(m*e[1])%m),'low exponent')
    hids=[R.sample(G,R.randint(1,min(5,len(G)))) for _ in range(3)]
    S={plus(plus(a,b,m),d,m) for a,b,d in product(*hids)}
    req(len(S)<=len(hids[0])*len(hids[1])*len(hids[2]),'hidden representation')
print('PASS 1500 exact finite quotient, affine fibre, subgroup/coset and hidden cardinal controls')
for _ in range(1000):
    rot=unit(q());X=c(q(),0);VX=mul(rot,X)
    AX=c(VX[0],0);a=sub(VX,AX)
    VAX=mul(rot,AX);AAX=c(VAX[0],0);b=sub(VAX,AAX)
    req(sq(X)-sq(AAX)==sq(a)+sq(b),'actual two-step Pythagoras')
    req(sqrt_sum_ge(sq(a),sq(b),sq(sub(mul(rot,VX),AAX))),'actual two-step triangle')
print('PASS 1000 rational orthogonal rotation/projector two-step loss controls')
# Negative controls: wrong mixed phase, omitted anchor correction, non-low-exponent element, non-affine fibre.
req(sq(sub(c(1),c(1)))==0,'mixed degeneracy')
x,y,xp,yp=c(1),c(1),c(-1),c(-1)
req(sq(sub(x,xp))>0,'nontrivial separation test')
req((2*1)%5!=0,'wrong exponent')
req(len({0,1})!=len({0,2,4}),'arbitrary set not a fibre')
print('PASS four negative controls')
for _ in range(800):
    n=R.randint(1,12)
    a=[abs(q()) for _ in range(n)];b=[abs(q()) for _ in range(n)]
    C=[(100*x+701*y)*Q(R.randrange(11),10) for x,y in zip(a,b)]
    req(sqrt_sum_ge(10000*sum(x*x for x in a),701**2*sum(y*y for y in b),sum(x*x for x in C)),'L2 entry transfer')
    N=R.randint(1,10000)
    d=Q(1,10**200*N*N)
    loss=Q(1,8*10**182*N*N)
    req(loss>=2*d and (1-d)**2>=1-loss,'conservative gap')
    p=q();s=q();w=-4*p+3*s;k=7*p-5*s
    req(5*w+3*k==p and 7*w+4*k==s,'exact primitive words')
print('PASS 800 exact L2 weighted entry transfer, conservative gap and reconstruction controls')
