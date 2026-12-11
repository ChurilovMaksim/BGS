#!/usr/bin/env python3
"""Finite exact arithmetic interfaces for analytic sections and LW relations."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd
import json

from replay_native_adaptive_cutoff import (
    T, ZERO, act, add, affine_grid, deck, det, neg, root_reduce, trp,
)
from replay_native_anisotropic_force import (
    abs2, balanced, le, mul, qpair, scale, sub,
)
from replay_native_fgr_graph import alias, point_weyl

TI=(3,-2,-4,3)


def need(x,reason):
    if not x:
        raise ArithmeticError(reason)


def aq(x,y):
    return x[0]+y[0],x[1]+y[1]


def weight_controls():
    lam=qpair(3,2); inv=qpair(3,-2)
    need(mul(lam,inv)==qpair(1) and le(inv,qpair(Q(1,5))) and le(qpair(5),lam),
         "Pell hyperbolicity constants")
    shifts=0; inverse=0
    for v in product(range(-18,19),repeat=2):
        u,s=balanced(*v)
        U,S=balanced(*act(T,v))
        U0,S0=balanced(*act(TI,v))
        need(U==mul(lam,u) and S==mul(inv,s) and U0==mul(inv,u) and S0==mul(lam,s),
             "exact forward versus inverse Fourier eigencoordinates")
        u,s,U,S,U0,S0=map(abs2,(u,s,U,S,U0,S0))
        for a,b in ((4,1),(3,2),(11,3)):
            wp=lambda x,y:sub(scale(y,a),scale(x,b))
            wm=lambda x,y:sub(scale(x,a),scale(y,b))
            lf=sub(wp(U,S),wp(u,s))
            lb=sub(wm(U0,S0),wm(u,s))
            need(lf==aq(mul(scale(sub(inv,qpair(1)),a),s),
                        mul(scale(sub(qpair(1),lam),b),u)), "forward log undershoot identity")
            need(lb==aq(mul(scale(sub(inv,qpair(1)),a),u),
                        mul(scale(sub(qpair(1),lam),b),s)), "inverse log undershoot identity")
            bound=qpair(-min(Q(4,5)*a,4*b)*max(map(abs,v)))
            need(le(lf,bound) and le(lb,bound),"uniform summable Fourier carrier derivative")
            need(aq(wp(u,s),wm(u,s))==scale(aq(u,s),a-b),"complementary weights yield analytic norm")
            inverse+=1
        for n in ((0,1),(1,0),(7,-1),(-9,0),(4,-4)):
            nu,ns=map(abs2,balanced(*n))
            vu,vs=map(abs2,balanced(*add(v,n)))
            need(le(abs2(sub(sub(scale(vs,4),vu),sub(scale(s,4),u))),aq(scale(ns,4),nu))
                 and le(abs2(sub(sub(scale(vu,4),vs),sub(scale(u,4),s))),aq(scale(nu,4),ns)),
                 "both anisotropic multiplication bounds")
            shifts+=1
    return dict(cone_identities=inverse,weight_shift_checks=shifts,
                forward_and_inverse_original_departure_exponent_at_least=3,
                common_norm_exponent="3(|u|+|s|)/2 for a=4,b=1")


# Algebraic exponents a+b sqrt(2), coefficient field Q (projectors below
# happen rational). This is a true grouped additive group algebra, with
# exponent pairs exact rather than floating eigenvalue sums.
X=(1,0); Y=(0,1)
one={ZERO:Q(1)}
zero={}


def clean(A):
    return {f:Q(a) for f,a in A.items() if a}


def gp(*As):
    C=Counter()
    for A in As:
        C.update(A)
    return clean(C)


def gs(A,c):
    return clean({f:c*a for f,a in A.items()})


def gm(A,B):
    C=Counter()
    for f,a in A.items():
        for g,b in B.items():
            C[add(f,g)]+=a*b
    return clean(C)


def gprod(*As):
    W=one
    for A in As:
        W=gm(W,A)
    return W


def gpower(A,n):
    return gprod(*(A for _ in range(n)))


def embed(A):
    return tuple(tuple(gs(one,x) for x in row) for row in A)


def gn(A,B):
    return tuple(tuple(gp(*(gm(x,y) for x,y in zip(row,col))) for col in zip(*B))
                 for row in A)


def gtrace(A):
    return gp(*(x[i] for i,x in enumerate(A)))


def gdet(A):
    p={}
    for s in permutations(range(len(A))):
        inv=sum(s[i]>s[j] for i in range(len(s)) for j in range(i+1,len(s)))
        p=gp(p,gs(gprod(*(row[s[i]] for i,row in enumerate(A))),(-1)**inv))
    return p


def disc3(A):
    b=gs(gtrace(A),-1)
    c=gs(gp(gpower(gtrace(A),2),gs(gtrace(gn(A,A)),-1)),Q(1,2))
    d=gs(gdet(A),-1)
    return gp(gprod(gpower(b,2),gpower(c,2)),gs(gpower(c,3),-4),
              gs(gprod(gpower(b,3),d),-4),gs(gpower(d,2),-27),
              gs(gprod(b,c,d),18))


def spectral_exponential_controls():
    # A0=diag(1,1,sqrt2) is Hermitian with a repeated eigenvalue.
    # A1=O A0 O^t uses a nontrivial rational orthogonal mixing on two sites.
    O=embed(((Q(3,5),0,-Q(4,5)),(0,1,0),(Q(4,5),0,Q(3,5))))
    Ot=tuple(zip(*O))
    I=embed(((1,0,0),(0,1,0),(0,0,1)))
    P2=embed(((1,0,0),(0,1,0),(0,0,0)))
    P1=embed(((0,0,0),(0,0,0),(0,0,1)))
    need(gn(Ot,O)==I and gn(P1,P2)==embed(((0,0,0),(0,0,0),(0,0,0))),
         "orthogonal rank-two plus rank-one exact spectral projectors")
    need(gn(P1,P1)==P1 and gn(P2,P2)==P2,"group repeated eigenvalue into one projector")
    E=lambda x,y: (({x:Q(1)},zero,zero),(zero,{x:Q(1)},zero),(zero,zero,{y:Q(1)}))
    A=E(X,Y)
    B=gn(gn(O,A),Ot)
    need(gn(gn(gn(B,O),E(neg(X),neg(Y))),Ot)==I,
         "formal inverse regrouping cancels all distinct algebraic exponent classes")
    # At t=0 both exponent letters are one. With two kicks and a bare
    # cycle, the defining discriminant is a nonzero grouped class polynomial.
    C=embed(((0,1,0),(0,0,1),(1,0,0)))
    V=gn(gn(B,A),C)
    d=disc3(V)
    need(bool(d) and sum(d.values())==-27,"generic proper relation remains nonzero after grouping")
    need(not disc3(A),"exact persistent repeated-eigenvalue condition")
    S=gn(A,C)
    p=gn(gn(S,S),S)
    candidate=tuple(tuple(gprod({X:Q(1)},{X:Q(1)},{Y:Q(1)}) if i==j else zero
                           for j in range(3)) for i in range(3))
    need(p==candidate,"monomial Weyl cycle forces a projective cubic relation")
    # Symmetric Laurent P_(1,-1,0)=-discriminant/det² on the diagonal.
    v=(X,Y,(0,-1)); lhs=one
    for i,j in permutations(range(3),2):
        lhs=gm(lhs,gp({add(v[i],neg(v[j])):Q(1)},gs(one,-1)))
    diagA=tuple(tuple({v[i]:Q(1)} if i==j else zero for j in range(3)) for i in range(3))
    mu=neg(add(add(v[0],v[1]),v[2]))
    need(lhs==gm(gs(disc3(diagA),-1),{add(mu,mu):Q(1)}),
         "negative powers eliminated by determinant on repeated-safe symmetric class polynomial")
    return dict(example_dimension=3,spectral_projector_ranks=[2,1],
                nonzero_grouped_discriminant_terms=len(d),
                exponent_pairs_and_coefficients=[(k,str(val)) for k,val in sorted(d.items())],
                repeated_case_discriminant_zero=True,proper_class_laurent_check_terms=len(lhs),
                formal_scalar_cubic_monomial_return=True)


def proper_relations():
    tested=[]
    for a in ((1,-1,0),(2,-2,0),(3,-1,-2),(0,7,-7,0),(1,1,-1,-1),(7,0,0,-1,-6)):
        n=len(a)
        need(sum(a)==0 and any(a),"projective and nontrivial relation")
        P=1+2*max(map(abs,a))
        w=tuple(P**i for i in range(n))
        D=[sum(a[j]*w[s[j]] for j in range(n)) for s in permutations(range(n))]
        need(all(D),"one generic univariate diagonal disjoint from all relation factors")
        # Laurent leading term no cancellation; projective scalar shift
        # adds zero to every factor exponent, for every permutation.
        need(all(sum(a[j]*(w[s[j]]+19) for j in range(n))==d
                 for s,d in zip(permutations(range(n)),D)),"projective invariance of all factors")
        lead=sum(max(0,d) for d in D)
        k=(-1)**sum(d<0 for d in D)
        if n<=4:
            W=one
            for d in D:
                W=gm(W,{(d,0):Q(1),ZERO:Q(-1)})
            need(max(f[0] for f in W)==lead and W[lead,0]==k,"exact symmetrized Laurent leading term")
        tested.append(dict(a=a,permutation_factors=len(D),nonzero_leading_coefficient=k,
                           specialized_highest_exponent=lead))
    return tested


def weyl_cycles():
    rows=[]
    for N,v in ((3,(0,1)),(5,(1,1)),(9,(3,3)),(9,(0,3)),(15,(5,10)),(21,(7,14)),
                (15,(3,6)),(15,(0,0))):
        k,c=v
        d=N//gcd(N,gcd(k,c))
        _,eps=alias((d*k,d*c),N)
        q=2*N
        for j in range(1,d+1):
            P=Counter()
            for a in range(N):
                b,e=point_weyl((j*k,j*c),a,N)
                if a==b:P[e]+=1
            expected={0:eps*N} if j==d else {}
            need(root_reduce(P,q)==root_reduce(expected,q),"ordinary finite Weyl power trace cycle")
        K,C=act(T,v)
        need(N//gcd(N,gcd(K,C))==d,"finite Weyl root-cycle length preserved by T")
        rows.append(dict(N=N,label=v,projective_order=d,distinct_roots=d,multiplicity_each=N//d,
                         repeated=N//d>1,ordinary_scalar_sign_of_full_power=eps))
    return rows


if __name__=="__main__":
    print(json.dumps(dict(
        scope="Exact arithmetic finite controls; neither Lindemann-Weierstrass nor any infinite-clock analytic theorem is formalized.",
        forward_backward_weight_controls=weight_controls(),
        grouped_algebraic_spectral_return=spectral_exponential_controls(),
        proper_symmetric_projective_relations=proper_relations(),
        finite_ordinary_Weyl_root_cycles=weyl_cycles(),
    ),indent=2,sort_keys=True))
