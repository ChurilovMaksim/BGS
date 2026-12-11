#!/usr/bin/env python3
"""Independent exact check: no trajectory floating point, no native checkout dependency."""
from itertools import product
from collections import defaultdict, Counter
from functools import lru_cache, reduce
from fractions import Fraction as F
from math import gcd
import random,json

def yes(x,w):
    if not x:raise ArithmeticError(w)
@lru_cache(None)
def cyc(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            b=cyc(d); q=[0]*(len(a)-len(b)+1)
            for i in reversed(range(len(q))):
                q[i]=a[i+len(b)-1]
                for j,v in enumerate(b):a[i+j]-=q[i]*v
            yes(not any(a),'exact cyclotomic division');a=q
    return tuple(a)
def red(x,n):
    d=len(cyc(n))-1;a=list(x)
    for i in reversed(range(d,len(a))):
        q=a[i]
        for j,v in enumerate(cyc(n)):a[i-d+j]-=q*v
    return tuple(a[:d])
def matrix_mod(A,n):return tuple(tuple(v%n for v in x) for x in A)
def mm(X,Y):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*Y)) for row in X)
def mv(X,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in X)
I=((1,0),(0,1))
def matpow(M,k):
    A=I
    while k:
        if k&1:A=mm(A,M)
        k//=2
        if k:M=mm(M,M)
    return A
def minus(X,Y):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(X,Y))
def smith2(X):
    a=reduce(gcd,(abs(u) for row in X for u in row))
    return (0,0) if a==0 else (a,abs(X[0][0]*X[1][1]-X[0][1]*X[1][0])//a)
# Cubic phases on the untouched edges explicitly test that they are never expanded
# in the finite support argument. Their row phases multiply exact unitaries.
A=(2,1,1,1); At=(1,1,1,2); B=(-2,1,1,-1); C=(1,2,1,3); D=(3,-4,-2,3); E=(1,1,0,1)
def case(n,m,openchain,seq,neg,S,seed):
    rr=random.Random(seed); V=m+int(openchain); S=tuple(S)
    plus=[seq[j%len(seq)] for j in range(m)];minus=[neg[j%len(neg)] for j in range(m)]
    yes(all(a*d-b*c==1 and gcd(n,b)==1 for a,b,c,d in plus+minus),'unitary sampling assumptions')
    homogeneous=all(x==plus[0] for x in plus) and all(x==minus[0] for x in minus)
    def nxt(i):return i+1 if openchain else (i+1)%m
    scal=[]
    for i in range(V):
        if homogeneous:scal.append(plus[0][1])
        elif openchain and i==0:scal.append(plus[0][1])
        elif openchain and i==m:scal.append(plus[-1][1])
        else:scal.append(plus[(i-1)%m][1]*plus[i%m][1])
    touch={j for j in range(m) if j in S or nxt(j) in S}
    hs=[];tables=[];untouched=0
    for sign,mat in enumerate((plus,minus)):
        h=[0]*V;tab=[]
        for j,(aa,bb,cc,dd) in enumerate(mat):
            if j in touch:
                modes=[(rr.randint(-7,7),rr.randint(-3,3)) for _ in range(1+((j+sign)%3))]
                for k,l in modes:
                    h[j]+=(scal[j]//bb)*(bb*k+dd*l)
                    h[nxt(j)]-=(scal[nxt(j)]//bb)*l
            else:modes=[];untouched+=1
            L=[]
            for x in range(n):
                row=[]
                for y in range(n):
                    pos=x;ph=0
                    for k,l in modes:
                        ph+=k*(pos+pow(2,-1,n)*l);pos+=l
                    # (-1)^(kl) in each term is coordinate-independent and
                    # multiplies every bin identically. Strip this common sign.
                    ph+=pow(2*bb,-1,n)*(dd*pos*pos-2*pos*y+aa*y*y)
                    if j not in touch:ph+=(j+1+sign)*x**3+(2*sign-j)*x
                    row.append(ph%n)
                L.append(row)
            tab.append(L)
        hs.append(h);tables.append(tab)
    forced=tuple((hs[1][j]-hs[0][j])%n for j in S)
    words=list(product(range(n),repeat=V))
    def precompute(tab):
        return [(sum(tab[j][w[j]][w[nxt(j)]] for j in range(m))%n) for w in words]
    Wp,Wm=map(precompute,tables)
    # positive and negative bare symbols coincide at all interior sites after
    # the chosen scalings, even in the optional distinct-same-trace case.
    def bare(w):
        ret=[]
        for i in S:
            bp=plus[(i-1)%m][1];bq=plus[i%m][1];a0=plus[(i-1)%m][0];d0=plus[i%m][3]
            ret.append((((scal[i]//bq)*d0+(scal[i]//bp)*a0)*w[i]
                        -(scal[i]//bp)*w[(i-1)%V]-(scal[i]//bq)*w[(i+1)%V])%n)
        return tuple(ret)
    bwords=list(map(bare,words))
    def hist():return [0]*n
    bins=defaultdict(hist); allh=defaultdict(hist)
    for i,x in enumerate(words):
        for j,y in enumerate(words):
            endpoint=(x[0],y[0],x[-1],y[-1]) if openchain else ()
            nu=tuple((a-b)%n for a,b in zip(bwords[i],bwords[j]))
            ph=(Wp[i]-Wm[j])%n
            bins[endpoint,nu][ph]+=1;allh[endpoint][ph]+=1
    killed=0;surv=0;notzero=0
    for (ends,nu),v in bins.items():
        cmp=allh[ends] if nu==forced else [0]*n
        yes(red(v,n)==red(cmp,n),'all but force-exclusive bin vanish and surviving bin equals full')
        if nu==forced:surv+=1;notzero+=any(red(v,n))
        else:killed+=1
    for end,val in allh.items():
        yes(red(val,n)==red(bins[end,forced],n),'surviving tuple including absent fibers')
    return dict(N=n,edges=m,open=openchain,staggered=not homogeneous,
        distinct_same_trace=plus!=minus,interior_S=S,untouched_color_edges=untouched,
        double_words=len(words)**2,actual_forced_tuple=forced,endpoint_matrices=len(allh),
        impossible_cyclotomic_bins=killed,resonant_entries_checked=surv,nonzero_resonant_entries=notzero)
cases=[
 (3,3,False,[A],[A],[0,2],442),(5,3,False,[A],[At],[1],19),
 (5,4,False,[B],[B],[0,2],12),(3,3,True,[C],[C],[1],965),
 (3,4,True,[A,C,D],[A,C,D],[1,3],133),(5,3,True,[A],[At],[1,2],337),
 (5,2,True,[B],[B],[1],47),(5,3,False,[A,C,D],[A,C,D],[0,1,2],113),
 (7,2,False,[C],[C],[0,1],11),(5,2,False,[E],[E],[0,1],133),
 (3,1,False,[D],[D],[0],75),(3,2,True,[A],[At],[],919)]
rows=[case(*args) for args in cases]
# Direct state-space fixed points versus the complete Smith factors, including
# nontrivial odd prime powers, composite moduli, parabolic and identity powers.
counts=0; nonsquare=0; ranks=[0,0,0];sharp=None
from math import isqrt
for t,n,m in product(range(-7,8),[3,5,7,9,15,21],range(1,15)):
    M=minus(matpow(((t,-1),(1,0)),m),I);s1,s2=smith2(M)
    count=sum(1 for x in product(range(n),repeat=2) if all(i%n==0 for i in mv(M,x)))
    yes(count==gcd(n,s1)*gcd(n,s2),'all-rank Smith')
    counts+=1;nonsquare+=isqrt(count)**2!=count;ranks[bool(s1)+bool(s2)]+=1
    if (t,n,m)==(3,5,2):sharp=(s1,s2,count)
yes(sharp==(1,5,5),'genuine nonsquare resonance')
def inv(A):
    n=len(A); Q=[[F(v) for v in x]+[F(i==j) for j in range(n)] for i,x in enumerate(A)]
    for h in range(n):
        k=next(k for k in range(h,n) if Q[k][h]);Q[h],Q[k]=Q[k],Q[h]
        p=Q[h][h];Q[h]=[z/p for z in Q[h]]
        for k in range(n):
            if k!=h:
                f=Q[k][h];Q[k]=[x-f*y for x,y in zip(Q[k],Q[h])]
    return [x[n:] for x in Q]
ninv=0
for t,m,period in product([-7,-5,-3,3,4,8],range(1,12),[0,1]):
    M=[[0]*m for j in range(m)]
    for j in range(m):
        M[j][j]+=t
        if j>0 or period:M[j][(j-1)%m]-=1
        if j+1<m or period:M[j][(j+1)%m]-=1
    K=inv(M);op=max(sum(map(abs,row)) for row in K)
    yes(op<=F(1,abs(t)-2),'periodic/Dirichlet inverse')
    if period and t>2:yes(op==F(1,t-2),'positive trace sharp norm')
    ninv+=1
print(json.dumps(dict(scope='exact finite source-bin exclusivity in cyclotomic rings, staggered/time-dependent interfaces and rank-degenerate Smith; not an asymptotic simulation',
    doubled_words=sum(x['double_words'] for x in rows),impossible_cyclotomic_bins=sum(x['impossible_cyclotomic_bins'] for x in rows),
    open_or_closed_endpoint_checks=sum(x['endpoint_matrices'] for x in rows),staggered_cases=sum(x['staggered'] for x in rows),
    distinct_bare_same_trace_cases=sum(x['distinct_same_trace'] for x in rows),all_rank_smith_tests=counts,
    integer_smith_rank_counts=ranks,genuine_nonsquare_masses=nonsquare,native_nonuniversal_square_counterexample=sharp,
    periodic_dirichlet_inverse_tests=ninv,cases=rows),indent=2))
