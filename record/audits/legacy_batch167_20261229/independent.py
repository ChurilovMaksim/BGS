"""Exact finite controls for weighted Fourier normalization and depth deletion.
No numerical assertion about the fixed pin or the asymptotic quantum gap."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random

def need(b):
    if not b:
        raise ValueError("finite algebra control failed")
count=Counter()
for K,b,a,k in product((9,25,41,81),range(-8,9),range(1,8),range(-42,43)):
    if not b: continue
    q=7*a
    for sign in (-1,1):
        r=(b*k-sign*q)%K
        hist=Counter((r*l)%K for l in range(K))
        # Every nontrivial cyclic subgroup character sum is zero, with multiplicity gcd.
        d=__import__('math').gcd(r,K)
        need(len(hist)==K//d and set(hist.values())=={d})
        if b*k==sign*q:
            for j in (2,3,8,9):
                need(F(b**(j+1)*k**j,q**j)==b*sign**j)
                count['normalization']+=1
        count['filter']+=1
for N,a in product((9,25,41,81),range(-12,13)):
    if not a: continue
    rng=random.Random(920349+N)
    for _ in range(12):
        marks=[rng.randrange(N) for _ in range(14)]
        # determinant-one C and v, construct base and scaled gauge independently
        states=[(0,0)]; scaled=[(0,0)]
        gamma=0; ga=0; half=pow(2,-1,N)
        for m in marks:
            x,y=states[-1]; X,Y=scaled[-1]
            cx,cy=(2*x+y)%N,(x+y)%N
            cX,cY=(2*X+Y)%N,(X+Y)%N
            gamma=(gamma+cy*m*half)%N
            ga=(ga+cY*(a*m%N)*half)%N
            states.append(((cx+m)%N,cy))
            scaled.append(((cX+a*m)%N,cY))
            need(scaled[-1]==tuple(a*z%N for z in states[-1]))
            need(ga==a*a*gamma%N)
            count['gauge']+=1
for p,n in product((3,5,7,41),range(1,8)):
    N=p**n
    T=5*p**(n-1)
    # exact sparse spacing geometry: selected j, both signs, tiny nonzero offset
    for r in range(n):
        spacing=p**r
        grid=T//spacing
        for j in {0,1,T//2,T-1,spacing//2,spacing, max(0,T//2-1)}:
            for eps in (F(1,100),-F(1,100),F(1,3),-F(1,3)):
                # distance to consecutive source-grid representatives around cut
                x=F(j)+eps
                nearest=int(x//spacing)
                dists=sorted(min(abs(x-(nearest+k)*spacing+z*T) for z in (-1,0,1)) for k in range(-min(grid//2,3),min((grid-1)//2,3)+1))
                need(not dists[1:] or dists[1]>=F(spacing,2))
                count['sparse']+=1
    # M_r p^-r <= geometric bounds; cube both sides to avoid radicals.
    for r in range(n):
        e= -6*r-2*max(n-2*r,0)
        if 2*r<=n: need(e==-2*n-2*r)
        else: need(e==-6*r and e<=-2*n-2*r)
        count['depth']+=1
for k in range(2,65):
    a=F(1,3)+F(1,6*k)
    need(2*k*a==1+F(2,3)*(k-1))
    need(a<=F(5,12) and a<F(1,2) and 6*a-3<=-F(1,2))
    count['exponent']+=1
rng=random.Random(2004)
for k in range(2,9):
    for _ in range(500):
        d=[rng.randrange(0,100) for _ in range(rng.randrange(1,12))]
        need(sum(x**k for x in d)<=max(d)**(k-1)*sum(d))
        count['max_mean']+=1
print('PASS exact independent finite identities:',dict(count),'total',sum(count.values()))
