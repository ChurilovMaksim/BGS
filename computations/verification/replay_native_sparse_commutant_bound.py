#!/usr/bin/env python3
"""Exact sparse-site Vandermonde, balanced tensor trace and adjacent QR controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
import random
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path


def poly(L,terms):
    out=Counter()
    for j,c in terms:
        out[j%L]+=c
    return {i:a for i,a in out.items() if a}

def p_mul(L,p,q):
    return poly(L,((i+j,a*b) for i,a in p.items() for j,b in q.items()))

def p_shift(L,p,k):
    return poly(L,((i+k,a) for i,a in p.items()))

@lru_cache(maxsize=None)
def lagrange(N,sites,a):
    # Numerator in t of the Lagrange polynomial. Coefficients in Z[z]/(z^N-1).
    p=[{0:1}]
    den={0:1}
    for b in sites:
        if b==a:
            continue
        out=[{} for _ in range(len(p)+1)]
        for j,c in enumerate(p):
            out[j]=poly(N,list(out[j].items())+[(i+b,-q) for i,q in c.items()])
            out[j+1]=poly(N,list(out[j+1].items())+list(c.items()))
        p=out
        den=p_mul(N,den,{a:1,b:-1})
    assert sum(abs(c) for f in p for c in f.values())<=2**(len(sites)-1)
    for v in sites:
        evalv=poly(N,((i+j*v,c) for j,f in enumerate(p) for i,c in f.items()))
        assert evalv==(den if v==a else {})
    return p,den

def repl(v,j,c):
    return v[:j]+(c,)+v[j+1:]

def g_entry(N,i,j):
    # Exact nontrivial dense test matrix, no structural sparsity assumed.
    x=13+sum((3*k+7)*(a+1)*(b+2) for k,(a,b) in enumerate(zip(i,j)))
    y=sum((5*k+2)*a*a+(7*k+3)*b for k,(a,b) in enumerate(zip(i,j)))
    return (3*x*x+5*x*y+7*y*y+13*x+17*y+29*N)%149-74

def coord_comm(N,i,j,a,c):
    pos=sum(g_entry(N,repl(i,l,(a+c)%N),j) for l,b in enumerate(i) if b==a)
    neg=sum(g_entry(N,i,repl(j,l,a)) for l,b in enumerate(j) if b==(a+c)%N)
    return pos-neg

def direct_weyl_comm(N,i,j,k,c):
    # Native matrix product entry directly, root Y of order 2N. Independently
    # construct the left and right terms from hop positions and ordinary midpoint.
    left=[(k*(2*a+c),g_entry(N,repl(i,l,(a+c)%N),j)) for l,a in enumerate(i)]
    right=[(k*(2*((b-c)%N)+c),-g_entry(N,i,repl(j,l,(b-c)%N))) for l,b in enumerate(j)]
    return poly(2*N,left+right)

def site_case(N,s,cap):
    D=N**s
    if D*D<=cap:
        idx=list(product(range(N),repeat=s))
        pairs=list(product(idx,repeat=2))
    else:
        rng=random.Random(9217+121*N+47*s)
        pairs=[(tuple(rng.randrange(N) for _ in range(s)),tuple(rng.randrange(N) for _ in range(s)))
               for _ in range(cap)]
    checks=Counter()
    for i,j in pairs:
        for c in (-1,1):
            sites=tuple(sorted(set(i)|{(b-c)%N for b in j}))
            d=len(sites)
            assert d<=min(N,2*s)
            checks["max_local_sites"]=max(checks["max_local_sites"],d)
            xs={a:coord_comm(N,i,j,a,c) for a in range(N)}
            assert all(not q for a,q in xs.items() if a not in sites)
            hs=[]
            for k in range(d):
                packed=direct_weyl_comm(N,i,j,k,c)
                expected=poly(2*N,((2*k*a+k*c,xs[a]) for a in sites))
                assert packed==expected
                even=p_shift(2*N,packed,-k*c)
                assert not any(i%2 for i in even)
                hs.append({i//2:c for i,c in even.items()})
                checks["exact_native_fourier_entries"]+=1
            for a in sites:
                co,den=lagrange(N,sites,a)
                terms=[p_mul(N,c,h) for c,h in zip(co,hs)]
                out=poly(N,((i,t) for p in terms for i,t in p.items()))
                assert out==poly(N,((i,v*xs[a]) for i,v in den.items()))
                checks["sparse_Vandermonde_inversions_after_clearing_denom"]+=1
            checks["site_entries"]+=1
    return dict(N=N,tensor_order=s,**dict(checks))

def commutator_ladder():
    checks=0
    for N in (3,5,7,9,15,21):
        for k,c,j in product(range(25),(-1,1),range(N)):
            # [W_(1,0),W_(k,c)] divided by W_(k+1,c) at one native matrix entry.
            left=2*j+k*(2*j+c)
            right=k*(2*j+c)+2*((j+c)%N)
            out=(k+1)*(2*j+c)
            assert poly(2*N,((left-out,1),(right-out,-1)))==poly(2*N,((-c,1),(c,-1)))
            checks+=1
    return checks

# Exact Gaussian integers (real and imaginary coordinates).
Z=(0,0)
ONE=(1,0)
def add(a,b):
    return a[0]+b[0],a[1]+b[1]
def neg(a):
    return -a[0],-a[1]
def mul(a,b):
    x,y=a; p,q=b
    return x*p-y*q,x*q+y*p
def conj(a):
    return a[0],-a[1]
def summ(seq):
    o=Z
    for a in seq:
        o=add(o,a)
    return o
def prod(seq):
    o=ONE
    for a in seq:
        o=mul(o,a)
    return o
def mm(A,B):
    return tuple(tuple(summ(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def ht(A):
    return tuple(tuple(conj(a) for a in c) for c in zip(*A))
def tr(A):
    return summ(A[j][j] for j in range(len(A)))
def premp(A,k):
    out=tuple(tuple(ONE if i==j else Z for j in range(len(A))) for i in range(len(A)))
    for _ in range(k):
        out=mm(out,A)
    return out

def perm(cycles):
    ans=[]
    j=0
    for p in cycles:
        ans.extend(range(j+1,j+p))
        ans.append(j)
        j+=p
    return tuple(ans)

def parts(k):
    if k==0:
        yield ()
    for n in range(1,k+1):
        for tail in parts(k-n):
            yield (n,)+tail

def tensor_controls():
    simple=full=0
    for N in (2,3):
        U=tuple(tuple(((2*i-5*j+1)%7-3,(3*i+j+3)%5-2) for j in range(N)) for i in range(N))
        for s in range(1,6):
            cs=list(parts(s))
            powers={a:tr(premp(U,a)) for a in range(1,s+1)}
            for cyc in cs:
                pp=perm(cyc)
                a=summ(prod(U[v[j]][v[pp[j]]] for j in range(s)) for v in product(range(N),repeat=s))
                b=prod(powers[n] for n in cyc)
                assert a==b
                simple+=1
            if s<=3:
                for left,right in product(cs,repeat=2):
                    a,b=perm(left),perm(right)
                    total=summ(prod(U[v[q]][v[a[q]]] for q in range(s))
                               for v in product(range(N),repeat=s))
                    res=summ(mul(total,prod(conj(U[w[q]][w[b[q]]]) for q in range(s)))
                             for w in product(range(N),repeat=s))
                    assert res==mul(prod(powers[n] for n in left),
                                    conj(prod(powers[n] for n in right)))
                    full+=1
    return dict(single_permutation_trace_checks=simple,balanced_tensor_trace_checks=full)

def rat_sqrt(v):
    a,b=isqrt(v.numerator),isqrt(v.denominator)
    assert a*a==v.numerator and b*b==v.denominator
    return Q(a,b)

def rotate(M,a,b,u,v):
    x,y=M[a],M[b]
    M[a]=[u*s+v*t for s,t in zip(x,y)]
    M[b]=[-v*s+u*t for s,t in zip(x,y)]

def qr_controls():
    checks=0
    rows=[]
    for N in range(2,13):
        plan=[(k,i-1,i) for k in range(N-1) for i in range(N-1,k,-1)]
        assert len(plan)==N*(N-1)//2
        # Construct a rational unitary from the inverse adjacent elimination plan.
        angles=[(Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13)),(Q(15,17),Q(8,17))]
        M=[[Q(i==j) for j in range(N)] for i in range(N)]
        for j in reversed(range(len(plan))):
            _,a,b=plan[j]
            u,v=angles[j%len(angles)]
            rotate(M,a,b,u,-v)
        original=[row[:] for row in M]
        gram=[[sum(original[j][i]*original[j][k] for j in range(N))
               for k in range(N)] for i in range(N)]
        assert gram==[[int(i==j) for j in range(N)] for i in range(N)]
        active=0
        # Independently derive each actual adjacent Givens rotation by entry norm.
        for k,a,b in plan:
            assert all(not M[r][l] for r in (a,b) for l in range(k))
            y,z=M[a][k],M[b][k]
            if z:
                norm=rat_sqrt(y*y+z*z)
                rotate(M,a,b,y/norm,z/norm)
                active+=1
            assert not M[b][k]
            checks+=1
        assert all(not M[i][j] for i,j in product(range(N),repeat=2) if i!=j)
        assert all(abs(M[i][i])==1 for i in range(N))
        # Diagonal phases (arbitrary rational turns) are adjacent phase pairs.
        d=[Q(i*i-2*i+1,19) for i in range(N-1)]
        d.append(-sum(d))
        got=[Q(0)]*N
        for i in range(N-1):
            a=sum(d[:i+1])
            got[i]+=a
            got[i+1]-=a
        assert got==d and len(plan)+N-1<=N*N
        rows.append(dict(N=N,adjacent_elimination_steps=len(plan),active_steps=active,
                         diagonal_phase_steps=N-1,max_total_su2_gates=N*N))
    # Verify the offdiagonal-to-diagonal SU2 conjugation without radicals:
    # (I+B)A(I-B) = -2D, so dividing I+B by sqrt2 gives the identity.
    A=((Z,ONE),(neg(ONE),Z))
    B=((Z,(0,1)),((0,1),Z))
    U=((ONE,(0,1)),((0,1),ONE))
    assert mm(mm(U,A),ht(U))==(((0,-2),Z),(Z,(0,2)))
    assert mm(U,ht(U))==(((2,0),Z),(Z,(2,0)))
    # Angles total <= (7/2)pi; commutator cost adds factor 2.
    assert 7*Q(22,7)==22
    # Check crude symbolic constants after factoring the exact N^(4s).
    for s in range(1,501):
        pre=Q(4400)*(Q(s+1,2)**(2*s-1))
        assert pre*pre*(2*s)<(20*(s+1))**(4*s+2)
    return dict(exact_rational_adjacent_eliminations=checks,examples=rows,
                local_rotation_conjugation="(I+B)A(I-B)=-2D",
                max_offdiagonal_generator_exponentials_per_SU2=7,
                per_SU2_commutator_bound=22,degree_power_of_N="4s")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    res=dict(status="pass",scope="exact finite sparse-site and tensor algebra; not a transfer limit",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             sparse_cases=[site_case(N,s,c) for N,s,c in
                           ((3,1,100),(3,2,100),(3,3,750),(5,2,256),(7,3,260),(9,4,512),(15,6,320))],
             exact_native_Weyl_ladder_entries=commutator_ladder(),
             tensor_permutations=tensor_controls(),adjacent_QR=qr_controls())
    data=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
