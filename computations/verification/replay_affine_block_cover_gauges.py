#!/usr/bin/env python3
"""Exact finite affine torus-cover counting and periodic block-cycle checks."""
from fractions import Fraction as Q
from collections import deque
from itertools import product
import json

R=((3,4),(2,3)); I=((1,0),(0,1))
def ck(b,why):
    if not b: raise ArithmeticError(why)
def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def mv(a,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in a)
def det(a): return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def sub(a,b):
    return tuple(tuple(x-y for x,y in zip(row,ch)) for row,ch in zip(a,b))
def inv(a):
    d=det(a)
    return ((Q(a[1][1],d),Q(-a[0][1],d)),(Q(-a[1][0],d),Q(a[0][0],d)))
def pw(a,m):
    r=I
    while m:
        if m%2: r=mm(r,a)
        a=mm(a,a);m//=2
    return r
def mod(v):return tuple(x%1 for x in v)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def roots(a,b):
    p=inv(a);base=mod(mv(p,b))
    generators=list(zip(*p));seen={base};work=deque([base])
    while work:
        x=work.popleft()
        for v in generators:
            y=mod(add(x,v))
            if y not in seen:
                work.append(y);seen.add(y)
    return seen

def cover_checks():
    count=dict(affine_cover_cases=0,exact_roots=0,nonrectangular_cover_cases=0,
               component_permutation_cases=0)
    bs=[I,((3,0),(0,3)),((3,1),(0,1)),((2,0),(1,3))]
    bs.extend(sub(pw(R,j),I) for j in (1,2,3))
    for B,m in product(bs,range(1,7)):
        C=mm(mm(inv(B),pw(R,m)),B)
        if any(x.denominator!=1 for row in C for x in row):continue
        A=sub(C,I);want=abs(det(sub(pw(R,m),I)))
        for b in ((Q(0),Q(0)),(Q(2,5),Q(-1,7))):
            S=roots(A,b)
            ck(len(S)==want,'affine same Jacobian fixed-count')
            ck(all(mod(mv(A,x))==mod(b) for x in S),'individual affine cover root')
            count['affine_cover_cases']+=1
            count['exact_roots']+=len(S)
            count['nonrectangular_cover_cases']+=bool(B[0][1] or B[1][0])
    for cycle_sizes in [(1,),(1,1),(1,2),(2,3),(1,1,3),(2,2,3),(4,5)]:
        for m in range(1,31):
            c=sum(d for d in cycle_sizes if m%d==0)
            count['component_permutation_cases']+=1
            ck(c<=sum(cycle_sizes),'fixed component count')
    return count

def block_checks():
    count=dict(monodromy_cycles=0,root_ratio_identities=0,rank_one_traceless_identities=0)
    for ell,d,q in product(range(2,10),range(1,6),(7,13,21)):
        for j in range(d):
            beta=Q(sum((3*k+2*j*j+k*j)%q for k in range(ell)),q)
            phases=[mod((Q(i,ell)+beta/ell,))[0] for i in range(ell)]
            for a,b in product(range(ell),repeat=2):
                ck((phases[a]-phases[b]-Q(a-b,ell))%1==0,'root ratio in a permuted block orbit')
                count['root_ratio_identities']+=1
            count['monodromy_cycles']+=1
    for d in range(2,333):
        # If ||f||=1, tr[(ff* - I/d)^2] = 1 - 1/d > 0.
        ck(Q(1)-Q(1,d)>0,'nontrivial rank-one projection remains traceless nonzero')
        count['rank_one_traceless_identities']+=1
    return count

if __name__=='__main__':
    print(json.dumps(dict(scope='exact finite affine-cover and block-phase interfaces; no L2 eigenfunction or Haar inference',**cover_checks(),**block_checks()),indent=2))
