#!/usr/bin/env python3
"""Exact finite mixed cyclic-mask, product-grid, and source-square accounting."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools
import json
import math
import random

ZERO=(0,0)
ONE=(1,0)

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def neg(a):
    return -a[0],-a[1]

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

def conj(a):
    return a[0],-a[1]

def norm2(a):
    return a[0]*a[0]+a[1]*a[1]

def sumg(a):
    z=ZERO
    for x in a:z=add(z,x)
    return z

def prodg(a):
    z=ONE
    for x in a:z=mul(z,x)
    return z

def scale(a,k):
    return a[0]*k,a[1]*k

def cyclic_distance(i,j,d):
    k=(i-j)%d
    return min(k,d-k)

def accept(t,d,l,B):
    if any(cyclic_distance(t[a],t[b],d)<l for a in range(len(t)) for b in range(a+1,len(t))):
        return False
    return not B or all((t[1]-t[0])%d < (t[j]-t[0])%d for j in range(2,len(t)))

def original_library(p,r,q,s,d,k,l):
    A=[];B=[];bins=[]
    for i in range(d):
        if p[i]==r[i]==ZERO:
            continue
        for js in itertools.combinations(range(d),k-1):
            t=(i,)+js
            if not accept(t,d,l,False):continue
            if any(q[j]==s[j]==ZERO for j in js):continue
            first=min(js,key=lambda j:(j-i)%d)
            A.append(prodg([r[i]]+[q[j] for j in js]))
            B.append(prodg([p[i]]+[s[j] if j==first else q[j] for j in js]))
            bins.append((sum((j-i)%d for j in js)+i)%8)
    return A,B,bins

def check_grid(p,r,q,s,d,k,l,J,B,truth):
    marks=([p,s]+[q]*(k-2)) if B else ([r]+[q]*(k-1))
    cells=[[] for _ in range(J)]
    for i in range(d):
        cells[i*J//d].append(i)
    good_sum=ZERO
    ambiguous_sum=ZERO
    ambiguous=0
    direct=ZERO
    for ci in itertools.product(range(J),repeat=k):
        ranges=[cells[j] for j in ci]
        flags=[False,False]
        subtotal=ZERO
        for t in itertools.product(*ranges):
            ok=accept(t,d,l,B)
            flags[ok]=True
            if ok:
                subtotal=add(subtotal,prodg(marks[i][t[i]] for i in range(k)))
        direct=add(direct,subtotal)
        if all(flags):
            ambiguous+=1
            ambiguous_sum=add(ambiguous_sum,subtotal)
        elif flags[1]:
            factored=prodg(sumg(marks[i][j] for j in ranges[i]) for i in range(k))
            assert factored==subtotal
            good_sum=add(good_sum,factored)
        else:
            assert subtotal==ZERO
    assert add(good_sum,ambiguous_sum)==direct
    assert direct==scale(truth,math.factorial(k-2 if B else k-1))
    # Explicit slack numeric finite budget for cyclic pair proximity surfaces.
    assert ambiguous<=20*math.comb(k,2)*J**(k-1)
    return ambiguous

def distinct_square(z):
    return sumg(mul(x,conj(y)) for i,x in enumerate(z) for j,y in enumerate(z) if i!=j)

def cross_square(a,b):
    return sumg(add(mul(x,conj(y)),mul(y,conj(x))) for x in a for y in b)

def check_square(A,B,bins):
    aa,bb,ab=distinct_square(A),distinct_square(B),cross_square(A,B)
    assert aa==(norm2(sumg(A))-sum(map(norm2,A)),0)
    assert bb==(norm2(sumg(B))-sum(map(norm2,B)),0)
    assert ab==(2*mul(sumg(A),conj(sumg(B)))[0],0)
    union=add(add(aa,bb),ab)
    assert union==(norm2(add(sumg(A),sumg(B)))-sum(map(norm2,A+B)),0)
    selected=ZERO
    for l in range(8):
        a=[x for x,b in zip(A,bins) if b==l]
        b=[x for x,t in zip(B,bins) if t==l]
        selected=add(selected,add(add(distinct_square(a),distinct_square(b)),cross_square(a,b)))
    aa_cross=sumg(mul(x,conj(y)) for i,x in enumerate(A)
                  for j,y in enumerate(A) if i!=j and bins[i]!=bins[j])
    bb_cross=sumg(mul(x,conj(y)) for i,x in enumerate(B)
                  for j,y in enumerate(B) if i!=j and bins[i]!=bins[j])
    ab_cross=sumg(add(mul(x,conj(y)),mul(y,conj(x))) for i,x in enumerate(A)
                  for j,y in enumerate(B) if bins[i]!=bins[j])
    assert union==add(selected,add(add(aa_cross,bb_cross),ab_cross))

def main():
    rng=random.Random(778891)
    cfg=grids=amb=roots=0
    for d in (9,13,17,21):
        for k in (2,3,4):
            for l in (1,max(1,d//(3*k))):
                p=[];r=[];q=[];s=[]
                for j in range(d):
                    a=rng.randrange(3)
                    val=lambda: (rng.randrange(-3,4),rng.randrange(-3,4))
                    p.append(val() if a==0 else ZERO)
                    r.append(val() if a==0 else ZERO)
                    q.append(val() if a==1 else ZERO)
                    s.append(val() if a==1 else ZERO)
                A,B,bins=original_library(p,r,q,s,d,k,l)
                ta,tb=sumg(A),sumg(B)
                for shift in (1,d//2,d-1):
                    moved=[x[shift:]+x[:shift] for x in (p,r,q,s)]
                    a,b,_=original_library(*moved,d,k,l)
                    assert sumg(a)==ta and sumg(b)==tb
                    roots+=1
                check_square(A,B,bins)
                for J in (2,3,5):
                    for family,truth in ((False,ta),(True,tb)):
                        amb+=check_grid(p,r,q,s,d,k,l,J,family,truth)
                        grids+=1
                cfg+=1
    print(json.dumps({"mixed_configurations":cfg,"exact_root_shifts":roots,
                      "exact_product_grid_checks":grids,"ambiguous_cells_covered":amb,
                      "scope":"Gaussian-integer finite mask and grouped-square checks only"},
                      sort_keys=True))
if __name__=="__main__":
    main()
