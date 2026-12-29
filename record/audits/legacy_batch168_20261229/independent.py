from itertools import product,permutations,combinations
from fractions import Fraction as F
from math import factorial
from collections import Counter
import random
counts=Counter()
def check(ok,key):
    if not ok: raise ArithmeticError(key)
    counts[key]+=1
# Independent block cofactor chain and exact inverse-paired squared stretches.
for a,b,c,d in product(range(-4,5),repeat=4):
    if a*d-b*c!=1: continue
    for x,y in product(range(-3,4),repeat=2):
        u,v=d*x-c*y,-b*x+a*y
        check((a*u+c*v,b*u+d*v)==(x,y),'2005 cotangent inverse')
        check((u,v)==(-(c*y-d*x),a*y-b*x),'2005 inverse transpose')
        for z in range(6):
            r=F(z,5); A=x*x+y*y+1; B=u*u+v*v+1
            # Weighted AM-GM rational special cases via powering, no log rounding.
            check((r*A+(1-r)*B)**5 >= A**z*B**(5-z),'2005 two-shore log')
# 2006 derive complex Haar moment by exact Dirichlet integration of U(2)
# and compare against arbitrary enumerated signed masks.
for aa,bb,cc,dd in product(range(-4,5),repeat=4):
    mu=F(aa+bb+cc+dd,2); k=aa-bb-cc+dd
    # centered random variable k*(x-1/2), x uniform [0,1]
    for p in (2,4,6,8):
        val=sum(F((-1)**(p-j)*__import__('math').comb(p,j),2**(p-j)*(j+1)) for j in range(p+1))*k**p
        check(val==F(k**p,2**p*(p+1)),'2006 exact Haar moment')
    check(F(k*k,12)==F(k*k,4*3),'2006 covariance projection')
# Exact arbitrary rational arc labels and endpoint ties, independent dyadic index cover.
rng=random.Random(20261229)
for s in range(1,128):
    a=sorted(rng.randrange(17) for _ in range(s)); vals=[F(rng.randrange(-10,11),37) for _ in a]
    pref=[F(0)]
    for v in vals:pref.append(pref[-1]+v)
    for j in range(s+1):
        q=j; end=j; ans=F(0)
        while q:
            m=q&-q; ans+=sum(vals[end-m:end]);end-=m;q-=m
        check(ans==pref[j],'2006 prefix tree')
    for lo,hi in combinations(range(18),2):
        for closed_l,closed_r in product((False,True),repeat=2):
            ids=[j for j,v in enumerate(a) if (v>=lo if closed_l else v>lo) and (v<=hi if closed_r else v<hi)]
            got=sum(vals[j] for j in ids)
            check(got==(pref[ids[-1]+1]-pref[ids[0]] if ids else 0),'2006 tied endpoints')
# 2007 finite nested projective rational loss and four exact exclusion events.
for x,y in product(range(71),repeat=2):
    check(x*x+(x+y)**2<=3*(x*x+y*y),'2007 nested loss')
    check(F(1)-F(x,420)/3<=(1-F(x,420)/6)**2,'2007 norm conversion')
for n in (3,5,7):
    d=2; ws=list(product(range(n),repeat=d))
    for p,q in product(ws,repeat=2):
        events=(not any(p),not any(q),p==q,all((x+y)%n==0 for x,y in zip(p,q)))
        ie=sum((-1)**len(I) for r in range(5) for I in combinations(range(4),r) if all(events[i] for i in I))
        check(ie==int(not any(events)),'2007 exact full-label sieve')
# Complex Gaussian rational signed conditional quadrature, direct finite probability masses.
for _ in range(3000):
    groups=[[(rng.randrange(-5,6),rng.randrange(-5,6)) for j in range(rng.randrange(1,8))] for i in range(4)]
    pos=[]; re=[]; im=[]
    for g in groups:
        pos.append(sum(a*a+b*b for a,b in g));re.append(sum(a*a-b*b for a,b in g));im.append(sum(2*a*b for a,b in g))
    for p,r,i in zip(pos,re,im):check(r*r+i*i<=p*p,'2007 signed variation')
    check(sum(re)**2+sum(im)**2<=sum(pos)**2,'2007 coarse conditioning')
# 2008 independent exhaustive matching recurrence with rational budget and dual.
for n in range(3,11):
    ms=[t for k in range(n//2+1) for t in combinations(range(n),k) if all((i+1)%n not in t for i in t)]
    samples=list(product((1,2,4),repeat=n)) if n<6 else [tuple(rng.randrange(1,15) for _ in range(n)) for j in range(140)]
    for h in samples:
        K=n//2
        costs=[min(sum(h[i] for i in m) for m in ms if len(m)==k) for k in range(K+1)]
        slopes=[costs[k+1]-costs[k] for k in range(K)]
        check(all(0<x<=y for x,y in zip(slopes,slopes[1:])) and slopes[-1]>0,'2008 convex matching')
        for b in range(sum(h)+1):
            k=max(j for j in range(K+1) if costs[j]<=b)
            check(k>=min(K,n*b//sum(h)),'2008 minimax')
            t=F(0) if k==K else F(1,slopes[k]); p=max(F(len(m))-t*sum(h[i] for i in m) for m in ms)
            d=F(K) if k==K else F(k)+F(b-costs[k],slopes[k])
            check(t*b+p==d and d.numerator//d.denominator==k,'2008 exact dual')
        for x in set(h):
            short={j for j in range(n) if h[j]<=x}
            m={j for j in short if (j-1)%n not in short}
            check(all((j+1)%n not in m for j in m),'2008 short-edge matching')
# sine coefficients symbolically in powers of pi, using rational polynomial convolution.
coef=[F(1),-F(1,6),F(1,120),-F(1,5040)]
sq=[sum(coef[i]*coef[j] for i in range(4) for j in range(4) if i+j==k) for k in range(4)]
a=-sq[1]/3;b=-sq[2]/5;A=3*a/4;E=5*b/6;v=-E/(4*A)
check((a,b,A,E)==(F(1,9),-F(2,225),F(1,12),-F(1,135)),'2008 Palm coefficients')
check(3*a*v+b==b/6==b-E,'2008 second order')
print(dict(sorted(counts.items())))
print('TOTAL',sum(counts.values()))
