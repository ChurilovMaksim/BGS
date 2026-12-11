#!/usr/bin/env python3
"""Exact finite abstract block covers, deck gauges and cyclic monodromy spectra."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from collections import Counter, deque
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path


I=(1,0,0,1)
R=(3,4,2,3)

def det(A):
    return A[0]*A[3]-A[1]*A[2]

def inv(A):
    a,b,c,d=A
    z=det(A)
    return Q(d,z),Q(-b,z),Q(-c,z),Q(a,z)

def mv(A,x):
    return A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1]

def mm(A,B):
    a,b,c,d=A
    p,q,r,s=B
    return a*p+b*r,a*q+b*s,c*p+d*r,c*q+d*s

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def sub(x,y):
    return x[0]-y[0],x[1]-y[1]

def mul(a,x):
    return a*x[0],a*x[1]

def mod(x):
    return x[0]%1,x[1]%1

def floor2(x):
    return x[0]//1,x[1]//1

def minusi(A):
    return A[0]-1,A[1],A[2],A[3]-1

@lru_cache(maxsize=None)
def power(m):
    if not m:
        return I
    a=power(m//2)
    b=mm(a,a)
    return mm(R,b) if m%2 else b

def cosets(B):
    """Integer representatives for Z²/B Z², indexed by B⁻¹v mod 1."""
    Bi=inv(B)
    root=(0,0)
    res={mod(mv(Bi,root)):root}
    todo=deque([root])
    while todo:
        v=todo.popleft()
        for d in ((1,0),(0,1)):
            w=add(v,d)
            key=mod(mv(Bi,w))
            if key not in res:
                res[key]=w
                todo.append(w)
    assert len(res)==abs(det(B))
    return res

def roots(A,b):
    """Exact roots of A x=b on ordinary torus, via independent quotient reps."""
    Ai=inv(A)
    res={mod(mv(Ai,add(b,v))) for v in cosets(A).values()}
    assert len(res)==abs(det(A)) and all(mod(mv(A,x))==mod(b) for x in res)
    return res

def orbit(m,i,p,c):
    total=(0,0)
    for _ in range(m):
        total=add(mv(R,total),c[i])
        i=p[i]
    return i,total

def cover_case(name,Bs,p,cs,offsets,M):
    """Component i uses universal coordinate y, with theta=y+offset_i mod 1.

    F_i(y)=R y+ R offset_i-offset_{p(i)} + c_i. Integer c_i is a sheet
    shift and C_i=B_{p(i)}^{-1} R B_i is the actual torus-coordinate shear.
    """
    assert sorted(p)==list(range(len(Bs)))
    Bs_inv=tuple(inv(B) for B in Bs)
    reps=tuple(cosets(B) for B in Bs)
    shear=[]
    for i,B in enumerate(Bs):
        C=mm(mm(Bs_inv[p[i]],R),B)
        assert det(C)==1 and all(q.denominator==1 for q in C)
        for v in reps[i].values():
            # F acts over R on the base, even in translated gauges.
            y=add(mv(B,(Q(2,7),Q(-3,11))),v)
            fy=add(add(mv(R,y),sub(mv(R,offsets[i]),offsets[p[i]])),cs[i])
            assert mod(add(fy,offsets[p[i]]))==mod(mv(R,add(y,offsets[i])))
        shear.append(tuple(map(int,C)))
    cnt=Counter()
    clocks=[]
    for m in range(1,M+1):
        Rm=power(m)
        A=minusi(Rm)
        theta=roots(A,(0,0))
        D=abs(det(A))
        assert D==len(theta)
        spins=[orbit(m,i,p,cs) for i in range(len(Bs))]
        expected=sum(i==j for i,(j,_) in enumerate(spins))
        by_comp=[set() for _ in Bs]
        for x in theta:
            a=mv(A,x)
            assert all(y.denominator==1 for y in a)
            for i,(j,c) in enumerate(spins):
                for key,v in reps[i].items():
                    target=add(add(mv(Rm,v),c),a)
                    target_key=mod(mv(Bs_inv[j],target))
                    assert target_key in reps[j]
                    # Gauge changes are allowed to depend on component and base root.
                    ni=(2+i+floor2(mul(x[0],(9,0)))[0],-3-i)
                    nj=(2+j+floor2(mul(x[0],(9,0)))[0],-3-j)
                    shifted_v=sub(v,ni)
                    shifted_a=add(a,sub(mv(Rm,ni),nj))
                    shifted_target=add(add(mv(Rm,shifted_v),c),shifted_a)
                    assert shifted_target==sub(target,nj)
                    assert mod(mv(Bs_inv[j],shifted_target))==mod(sub(target_key,mv(Bs_inv[j],nj)))
                    cnt["sheet_gauge_conjugacies"]+=1
                    if j==i and target_key==key:
                        by_comp[i].add((x,key))
        # Independently solve the full affine torus fixed point equation on each
        # preserved component, then project its roots to the (theta, sheet) pairs.
        for i,(j,c) in enumerate(spins):
            if i!=j:
                assert not by_comp[i]
                continue
            B=Bs[i]
            Bi=Bs_inv[i]
            C=mm(mm(Bi,Rm),B)
            t=mv(Bi,add(sub(mv(Rm,offsets[i]),offsets[i]),c))
            eq=minusi(C)
            fixed=roots(eq,mul(-1,t))
            assert abs(det(eq))==D and len(fixed)==D
            compare=set()
            for u in fixed:
                b=add(mv(B,u),offsets[i])
                x=mod(b)
                h=floor2(b)
                k=mod(mv(Bi,h))
                assert k in reps[i]
                compare.add((x,k))
            assert compare==by_comp[i]
            cnt["separately_solved_affine_roots"]+=len(fixed)
        count=sum(map(len,by_comp))
        assert count==D*expected
        clocks.append(dict(clock=m,base_fixed=D,preserved_components=expected,
                           fixed_sheets_over_every_base_root=count,
                           normalized_fixed_sheet_count=count//D))
    return dict(case=name,degrees=list(map(lambda B:abs(det(B)),Bs)),
                component_permutation=p,coordinate_integer_shears=shear,counts=dict(cnt),clocks=clocks)

def cycles(p):
    remain=set(range(len(p)))
    out=[]
    while remain:
        j=min(remain)
        ll=[]
        while j in remain:
            ll.append(j)
            remain.remove(j)
            j=p[j]
        assert j==ll[0]
        out.append(ll)
    return out

def monomial_spectrum(p,g,Qden):
    """Exact eigenangles of a monomial unitary by its disjoint cyclic words."""
    out=Counter()
    for B in cycles(p):
        total=sum(g[j] for j in B)
        out.update((Q(total,Qden*len(B))+Q(k,len(B)))%1 for k in range(len(B)))
    return out

def holonomy_cases():
    cnt=Counter()
    for ell,d,q in product(range(2,9),range(1,7),(9,15,21,49)):
        forwards=[]; phase=[]
        for i in range(ell):
            u=[(j+2*i+1)%d for j in range(d)]
            if i%2:
                u=u[::-1]
            assert sorted(u)==list(range(d))
            forwards.append(u)
            phase.append([(i*i+3*j*j+7*i*j+1)%q for j in range(d)])
        F=[((i+1)%ell)*d+forwards[i][j] for i,j in product(range(ell),range(d))]
        P=[phase[i][j] for i,j in product(range(ell),range(d))]
        exact=monomial_spectrum(F,P,q)
        block=[]; bp=[]
        for j in range(d):
            a=0
            start=j
            for i in range(ell):
                a+=phase[i][j]
                j=forwards[i][j]
            block.append(j)
            bp.append(a)
            assert ell*d>=start+1
        core=monomial_spectrum(block,bp,q)
        lifted=Counter()
        for a,k in core.items():
            for n in range(ell):
                lifted[(a+n)/ell%1]+=k
        assert lifted==exact
        for a,n in exact.items():
            for j in range(ell):
                assert exact[(a+Q(j,ell))%1]==n
                cnt["primitive_block_root_ratio_checks"]+=j==1
        cnt["monomial_block_holonomies"]+=1
        cnt["exact_holonomy_eigenvalues_with_multiplicity"]+=sum(exact.values())
    return dict(cnt)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    # Actual odd composite cover lattices; B49 and B63 are not rectangular.
    B49=(9,8,4,9)
    B63=(3,12,6,3)
    B25=(5,0,0,5)
    B9=(3,0,0,3)
    V=(1,1,0,1)
    o0=(Q(1,5),Q(-2,7))
    o1=(Q(2,9),Q(1,11))
    o2=(Q(-1,13),Q(3,5))
    fixtures=[
        cover_case("two degree-49 components swapped, degree-9 component fixed",
                   (B49,mm(B49,V),B9),(1,0,2),((1,-3),(2,5),(-1,4)),(o0,o1,o2),3),
        cover_case("degree-63 affine shear fixed, two labels swapped",
                   (B63,I,mm(I,V)),(0,2,1),((2,-5),(3,2),(-2,-3)),(o2,o1,o0),3),
        cover_case("connected degree-25 affine wrap",
                   (B25,),(0,),((3,-2),),(o0,),4),
        cover_case("two globally labeled sheets, nontrivial component permutation",
                   (I,I),(1,0),((1,-2),(-7,1)),(o0,o1),4)]
    counter=fixtures[-1]
    assert [r["normalized_fixed_sheet_count"] for r in counter["clocks"]]==[0,2,0,2]
    res=dict(status="pass",scope="synthetic exact finite covers/monomial holonomies; no native Haar inference",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             cover_fixtures=fixtures,holonomy=holonomy_cases(),
             subsequence_warning="all sheets fixed on all even clocks does not force the component permutation to be trivial")
    data=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
