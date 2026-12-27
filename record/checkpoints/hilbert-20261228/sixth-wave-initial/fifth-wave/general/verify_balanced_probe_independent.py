#!/usr/bin/env python3
"""Independent finite exact audit of fifth-wave balanced phase probe cumulants.
Two calculations: Laurent polynomial moments vs connected balanced partitions;
all cyclic Euler words vs their stated repeated-wire/figure-eight bounds."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use -O.")
from itertools import product, combinations
from functools import reduce
from fractions import Fraction
from math import comb, factorial
from collections import Counter

Z=(0,0);ONE=(1,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(c,a):return (c*a[0],c*a[1])
def zsum(xs):return reduce(add,xs,Z)
def zprod(xs):return reduce(mul,xs,ONE)
def norm2(a):return sum(x*x for x in a)
def realmat(H):return [[(x,0) for x in row] for row in H]
MATS=[
    ([[(2,0),(3,4)],[(3,-4),(2,0)]],49),
    ([[(0,0),(1,0),(0,1)],[(1,0),(0,0),(1,0)],[(0,-1),(1,0),(0,0)]],3),
    (realmat([[3,2,-1],[2,4,0],[-1,0,1]]),49), # row-sum 6 < chosen upper norm 7
]

def parts(xs):
    if not xs:yield ();return
    a,*rest=xs
    for p in parts(rest):
        yield ((a,),)+p
        for j in range(len(p)):
            yield p[:j]+((a,)+p[j],)+p[j+1:]

def assign(blocksizes,heads):
    if not blocksizes:yield ();return
    k,*remaining=blocksizes
    for group in combinations(heads,k):
        group_set=set(group)
        for t in assign(remaining,tuple(j for j in heads if j not in group_set)):
            yield (group,)+t

def steinhaus_block(k):
    # log(sum_{n>=0} x^n/(n!)²); derivative identity F'= (log F)' F
    c=[Fraction(0)]*(k+1)
    f=[Fraction(1,factorial(i)**2) for i in range(k+1)]
    for n in range(1,k+1):
        c[n]=f[n]-sum((j*c[j]*f[n-j] for j in range(1,n)),Fraction(0))/n
    vals=[c[n]*factorial(n)**2 for n in range(k+1)]
    assert all(v.denominator==1 for v in vals)
    return list(map(int,vals))

def graphvalue(H,edges,b):
    return zsum(zprod(H[x[a]][x[c]] for a,c in edges) for x in product(range(len(H)),repeat=b))

def connected(edges,b):
    seen={0}
    while True:
        t=seen|{x for a,c in edges for x,y in [(a,c),(c,a)] if y in seen}
        if t==seen:return len(t)==b
        seen=t

def cumulants_moments(H,K):
    n=len(H)
    # Independent Laurent polynomial in coordinate phases; keep constant coefficient.
    q={}
    zero=(0,)*n
    for a,c in product(range(n),repeat=2):
        v=[0]*n;v[a]-=1;v[c]+=1;v=tuple(v)
        q[v]=add(q.get(v,Z),H[a][c])
    p={zero:ONE};m=[1]
    for k in range(1,K+1):
        r={}
        for a,b in product(p,q):
            v=add(a,b)
            r[v]=add(r.get(v,Z),mul(p[a],q[b]))
        p=r
        b=p.get(zero,Z);assert b[1]==0;m.append(b[0])
    c=[0]
    for k in range(1,K+1):
        c.append(m[k]-sum(comb(k-1,j-1)*c[j]*m[k-j] for j in range(1,k)))
    return c

def partition_control():
    K=5;coeff=steinhaus_block(K);assert coeff[1:4]==[1,-1,4]
    counts=[0]*(K+1);cyclecounts=[0]*(K+1);graphs=[]
    for k in range(1,K+1):
        shelf=[]
        for ta in parts(tuple(range(k))):
            a=[None]*k
            for i,B in enumerate(ta):
                for j in B:a[j]=i
            for he in assign([len(B) for B in ta],tuple(range(k))):
                b=[None]*k
                for i,B in enumerate(he):
                    for j in B:b[j]=i
                edges=list(zip(a,b))
                if not connected(edges,len(ta)):continue
                weight=1
                for B in ta:weight*=coeff[len(B)]
                shelf.append((len(ta),edges,weight))
                counts[k]+=1
                if len(ta)==k:cyclecounts[k]+=1
        assert cyclecounts[k]==factorial(k-1)
        graphs.append(shelf)
    checks=0
    for H,_ in MATS:
        c=cumulants_moments(H,K)
        for k,g in enumerate(graphs,1):
            summ=zsum(scale(w,graphvalue(H,edges,b)) for b,edges,w in g)
            assert summ==(c[k],0)
            checks+=1
    print(f"Connected cumulant expansion: {sum(counts)} balanced connected partitions through order {K}; {checks} exact Laurent moment vs graph cumulants; cycle counts {cyclecounts[1:]}.")

def wire_control():
    checks=cases=Counter()
    for H,L2 in MATS:
        n=len(H)
        d=[sum(norm2(z) for z in row) for row in H]
        E=sum(d);dstar=max(d);hstar=max(abs(H[j][j][0]) for j in range(n))
        for k in range(3,8):
            for P in parts(tuple(range(k))):
                repeated=[B for B in P if len(B)>1]
                if not repeated:continue
                w=[None]*k
                for j,B in enumerate(P):
                    for i in B:w[i]=j
                edges=list(zip(w,w[1:]+w[:1]))
                val=graphvalue(H,edges,len(P));q=norm2(val)
                if k==3:
                    assert q<=(hstar*E)**2
                    cases["third"]+=1
                elif len(repeated)>1:
                    assert q<=L2**(k-4)*(dstar*E)**2
                    cases["interlaced or multiple repeated"]+=1
                elif len(repeated[0])>=3:
                    assert q<=L2**(k-4)*(dstar*E)**2
                    cases["one multiply repeated"]+=1
                else:
                    a,b=sorted(repeated[0])
                    if min(b-a,k-b+a)>=2:
                        assert q<=L2**(k-4)*(dstar*E)**2
                        cases["figure eight"]+=1
                    else:
                        assert q<=L2**(k-3)*(hstar*E)**2
                        cases["one-loop excursion"]+=1
    print(f"Repeated-wire bounds: {sum(cases.values())} exact Hermitian Euler contractions through order 7; cases {dict(cases)}.")

if __name__=="__main__":
    partition_control();wire_control()
