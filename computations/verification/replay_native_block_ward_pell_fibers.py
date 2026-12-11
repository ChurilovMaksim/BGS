#!/usr/bin/env python3
"""Independent exact Pell-fiber and double-selection replay. Standard library only.
Finite Gauss sums are integer class vectors modulo the full cyclotomic polynomial,
never approximated with floats. No previously produced replay is imported."""
from itertools import product
from math import gcd
from collections import defaultdict, Counter
from functools import reduce, lru_cache
import random,json

def yes(x,why):
    if not x: raise ArithmeticError(why)
def mm(X,Y):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*Y)) for row in X)
def mv(X,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in X)
I=((1,0),(0,1)); B=((6,-1),(1,0)); Bi=((0,1),(-1,6))
def matpow(M,k):
    A=I
    while k:
        if k&1:A=mm(A,M)
        k//=2
        if k:M=mm(M,M)
    return A
def minus(X,Y):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(X,Y))
def times(s,X):return tuple(tuple(s*x for x in row) for row in X)
def det(X):return X[0][0]*X[1][1]-X[0][1]*X[1][0]
def tm(m):
    if m%2:
        tr0,tr1=2,6; acc=1
        for _ in range(m//2):acc+=tr1;tr0,tr1=tr1,6*tr1-tr0
        return acc
    u0,u1=0,1
    for _ in range(m//2):u0,u1=u1,6*u1-u0
    return u0
def L(x,n):return tuple((x[i-1]-6*v+x[(i+1)%len(x)])%n for i,v in enumerate(x))
def rhs(x,n):
    a=b=0
    for hi in x:a,b=(6*a-b+hi)%n,a
    return a,b
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def gauss_arguments(x,n):return dot(x,L(x,n))*pow(8,-1,n)%n
def divpoly(A,B):
    A=list(A);q=[0]*(len(A)-len(B)+1);yes(B[-1]==1,'monic')
    for j in reversed(range(len(q))):
        q[j]=A[j+len(B)-1]
        for k,b in enumerate(B):A[j+k]-=q[j]*b
    yes(not any(A),'cyclotomic exact division');return q
@lru_cache(None)
def cyc(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:p=divpoly(p,cyc(d))
    return p
def red(h,n):
    p=cyc(n);a=list(h); d=len(p)-1
    for i in reversed(range(d,len(a))):
        v=a[i]
        for j,c in enumerate(p): a[i-d+j]-=v*c
    return tuple(a[:d])
def mulconj(a,b):
    n=len(a)
    return [sum(a[(r+s)%n]*b[s] for s in range(n)) for r in range(n)]
def rot(a,j):
    n=len(a)
    return [a[(i-j)%n] for i in range(n)]
def single_hist(V,Q,h,n):
    a=[0]*n;i4=pow(4,-1,n)
    for x,q in zip(V,Q):a[(q+i4*dot(x,h))%n]+=1
    return a

smith=0; nontrivial_smith=0
for m in range(1,151):
    H=minus(matpow(B,m),I);s=tm(m); k=m//2
    C=mm(matpow(B,k),minus(B,I) if m%2 else minus(B,Bi))
    yes(H==times(s,C) and det(C)==(-4 if m%2 else -32),'integer Pell decomposition')
    a=reduce(gcd,(abs(u) for row in H for u in row));b=abs(det(H))//a
    yes(b%a==0,'Smith divisibilities')
    for n in range(3,202,2):
        g=gcd(n,s);yes(gcd(n,a)*gcd(n,b)==g*g,'odd Smith mass')
        smith+=1;nontrivial_smith+=g>1

rows=[]; totalpairs=0; partialfails=0;cyclosingles=0
# Includes two noninvertible 7-resonances, an odd prime power and a composite with
# gcd=3<N. Bigger dimensions are tested by direct 2d periodic recurrences below.
for n,m in [(3,1),(5,2),(7,3),(9,2),(3,4),(3,5),(21,3),(5,4)]:
    V=list(product(range(n),repeat=m)); g=gcd(n,tm(m));K=g*g
    fibers=defaultdict(list); Q=[]
    for x in V:
        fibers[L(x,n)].append(x);Q.append(gauss_arguments(x,n))
    yes(set(map(len,fibers.values()))=={K},'all nonempty recurrence fibers')
    for h in V:
        yes((h in fibers)==all(r%g==0 for r in rhs(h,n)),'both Pell source equations')
    # Test all single-source histories when affordable; larger V uses deterministic sampling.
    rng=random.Random(n*9871213+m); H=V if len(V)<=800 else list(dict.fromkeys([(0,)*m,*rng.sample(V,59),*rng.sample(list(fibers),min(len(fibers),59))]))
    hist={}; zero=single_hist(V,Q,(0,)*m,n)
    yes(red(mulconj(zero,zero),n)==red([len(V)*K]+[0]*(n-1),n),'exact bare trace squared')
    for h in H:
        val=single_hist(V,Q,h,n);hist[h]=val
        expect=rot(zero,-gauss_arguments(fibers[h][0],n)) if h in fibers else [0]*n
        yes(red(val,n)==red(expect,n),'exact occupied single Gauss sector');cyclosingles+=1
    if len(H)<=60: pairs=list(product(H,repeat=2))
    else:
        pairs=[(rng.choice(H),rng.choice(H)) for _ in range(350)]
        pairs.extend((h,h) for h in H[:99]);pairs.extend((h,(0,)*m) for h in H[:90])
    passed=0; killed=0; fail=0
    for a,b in pairs:
        t=tuple((v-u)%n for u,v in zip(a,b));ds=fibers.get(t,())
        orbit=[0]*n
        for d in ds:orbit[(gauss_arguments(d,n)+pow(4,-1,n)*dot(a,d))%n]+=1
        # The full product of two independently constructed cyclotomic Gauss sums.
        yes(red(mulconj(hist[a],hist[b]),n)==red([len(V)*z for z in orbit],n),'pair orbit vs direct full trace product')
        if a in fibers and b in fibers:
            yes(len(ds)==K and max(orbit)==K,'each independent source passes, all phases coherent');passed+=1
        else:
            yes(not any(red(orbit,n)),'missing individual source kills complete fiber')
            killed+=1
            if ds:fail+=1
    totalpairs+=len(pairs);partialfails+=fail
    rows.append(dict(N=n,m=m,word_count=len(V),g=g,fibers=len(fibers),single_sources=len(H),
                 double_checks=len(pairs),both_admissible=passed,killed=killed,difference_only_false_positives=fail))
# Direct periodic-source enumeration in the initial two-difference state, independent
# of the word-space enumeration. Includes 9, 15,21,25 at their own periods.
periodic=0;nontri=0;selected=[]
rng=random.Random(47908)
for n in [7,9,15,21,25,27,35,49]:
    for m in [3,6,9,12,15,18,21,24,28,30,36,49,60]:
        g=gcd(n,tm(m));h=(tuple(rng.randrange(n) for _ in range(m)))
        hhit=tuple(L(tuple((i*i+i)%n for i in range(m)),n))
        for test in (h,hhit,tuple([0]*m)):
            r=rhs(test,n);count=0
            for z0,z1 in product(range(n),repeat=2):
                a,b=z0,z1
                for h_i in test:a,b=(6*a-b-h_i)%n,a
                count+=(a,b)==(z0,z1)
            want=g*g if all(x%g==0 for x in r) else 0
            yes(count==want,'direct 2-d closed state count');periodic+=1;nontri+=bool(count and g>1)
        if g>1 and len(selected)<12:selected.append([n,m,g*g])
# Necessity of force-only scope in the second selection.
seven=(1,0,0)
yes(any(x%7 for x in rhs(seven,7)) and L((0,0,0),7)==(0,0,0),'second-selection counterexample')
# Literal tail bound without floating round-off, using e<3.
from fractions import Fraction
delta=Fraction(1,10**75); tau=Fraction(1,10**80)
yes(delta/36-2*3*52*tau>delta/50,'strict literal exponential margin')
print(json.dumps(dict(scope='exact integer and cyclotomic Ward/Pell algebra, no long-time numerical extrapolation',
    integer_smith_comparisons=smith,nontrivial_smith_comparisons=nontrivial_smith,
    cyclotomic_single_source_controls=cyclosingles,cyclotomic_double_orbit_controls=totalpairs,
    inadmissible_individual_but_admissible_difference_pairs=partialfails,
    independent_two_dimensional_periodic_source_controls=periodic,nontrivial_2d_periodic=nontri,
    nontrivial_examples_N_m_K=selected,low_clock_exact=rows,
    partial_fiber_scope_counterexample={'N':7,'m':3,'h_plus':list(seven),'h_minus':list(seven),'force_zero_full':0,'d_zero_singleton':1}),indent=2))
