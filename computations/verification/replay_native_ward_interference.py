#!/usr/bin/env python3
"""Exact finite controls for shift-interference packing and balanced twists."""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial, prod
from random import Random
import json


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def stencil(m,k):
    c=Counter()
    for j,w in ((-1,1),(0,-6),(1,1)):
        c[j%m]+=w
        c[(j+k)%m]-=w
    return {i:a for i,a in sorted(c.items()) if a}


def geometry(m,k):
    c=stencil(m,k)
    d=1 if k in {(-1)%m,(-2)%m} else -1
    need(c.get(d%m)==1,"one common coefficient +1 pivot")
    enlarged={j%m for j in (*range(-2,3),*range(k-1,k+2))}
    need(set(c)<=enlarged,"actual stencil contained in its enlarged support")
    broad={(i-j)%m for i in enlarged for j in enlarged}
    formula={i%m for i in range(-4,5)}
    formula|={(s*k+j)%m for s in (-1,1) for j in range(-3,4)}
    need(broad==formula and len(broad)<=23,"exact enlarged closed neighborhood")
    delta={(j-d)%m for j in c}
    direct={0,1,m-1}|delta|{(-j)%m for j in delta}
    thin={j%m for j in range(-2,3)}
    thin|={(k+j-d)%m for j in range(-1,2)}
    thin|={(-k-j+d)%m for j in range(-1,2)}
    need(direct<=thin and len(direct)<=11,"direct dependence and adjacency neighborhood")
    return c,d,enlarged,broad,direct


def greedy(J,closed,m):
    left=set(J)
    out=[]
    while left:
        i=min(left)
        out.append(i)
        left.difference_update((i+x)%m for x in closed)
    need(len(out)*len(closed)>=len(J),"greedy packing denominator")
    return out


def audit_selected(m,c,d,S,enlarged=None):
    pivots=[(i+d)%m for i in S]
    need(len(set(pivots))==len(pivots),"distinct pivots")
    for p in pivots:
        need((p-1)%m not in pivots and (p+1)%m not in pivots,
             "no adjacent pivot deletions")
    for i,p in zip(S,pivots):
        supp={(i+j)%m for j in c}
        need(supp.intersection(pivots)=={p},"no other eliminated variable in a chosen row")
    if enlarged is not None:
        sets=[{(i+j)%m for j in enlarged} for i in S]
        need(sum(map(len,sets))==len(set().union(*sets)),
             "enlarged supports of selected vertices are disjoint")


def graph_audit():
    rows=0
    target_checks=0
    maxima=[(0,None),(0,None)]
    max_picked=[0,0]
    for m in range(5,73):
        for k in range(1,m):
            c,d,E,H,h=geometry(m,k)
            for i in range(m):
                raw=Counter()
                for j,w in (((i-1)%m,1),(i,-6),((i+1)%m,1)):
                    raw[j]+=w
                    raw[(j+k)%m]-=w
                need(raw[(i+d)%m]==1
                     and {z:a for z,a in raw.items() if a}=={(i+z)%m:a for z,a in c.items()},
                     "all translated rows agree with raw difference operator")
                rows+=1
            if len(H)>maxima[0][0]:
                maxima[0]=(len(H),(m,k))
            if len(h)>maxima[1][0]:
                maxima[1]=(len(h),(m,k))
            if m<=10:
                JJ=[[i for i in range(m) if bit>>i&1] for bit in range(1<<m)]
            else:
                JJ=[list(range(m)),list(range(0,m,2)),list(range(1,m,2)),
                    list(range(k%3,m,3)),[i for i in range(m) if (11*i+5*k)%17<8]]
            for J in JJ:
                A=greedy(J,H,m)
                B=greedy(J,h,m)
                need(23*len(A)>=len(J) and 27*len(A)>=len(J)
                     and 11*len(B)>=len(J),"two uniform greedy bounds")
                audit_selected(m,c,d,A,E)
                audit_selected(m,c,d,B)
                max_picked[0]=max(max_picked[0],len(A))
                max_picked[1]=max(max_picked[1],len(B))
                target_checks+=1
    bad=stencil(4,2)
    need(bad.get(1,0)==bad.get(3,0)==0,"m=4 k=2 pivot exception")
    return dict(translated_row_coefficients=rows,independent_target_set_controls=target_checks,
                largest_closed_enlarged_neighborhood=maxima[0][0],
                enlarged_neighborhood_witness_m_k=maxima[0][1],
                largest_direct_closed_neighborhood=maxima[1][0],
                direct_neighborhood_witness_m_k=maxima[1][1],
                max_greedy_picks_observed_enlarged_direct=max_picked,
                excluded_m4_k2_coefficients=bad)


def integer_matrix(n,kind):
    if kind=="uniform":
        return [[1]*n for _ in range(n)]
    if kind=="circulant":
        w=[1+(3*j*j+2*j+1)%7 for j in range(n)]
        return [[w[(b-a)%n] for b in range(n)] for a in range(n)]
    if kind=="noncolumn":
        M=[[1]*n for _ in range(n)]
        for a,row in enumerate(M):
            row[0]+=2
            row[(a+2)%n]+=3
        need(len({sum(col) for col in zip(*M)})>1,"not column-stochastic after scaling")
        return M
    if kind=="zeros":
        M=[[0]*n for _ in range(n)]
        for a,row in enumerate(M):
            row[a]=4
            row[(a+1)%n]=2
            row[(2*a+1)%n]+=1
        return M
    raise AssertionError(kind)


def near_zero_mod(r,n,D):
    r%=n
    return min(r,n-r)<=D


def positivity_fixture(n,m,k,D,kind,which,method):
    mat=integer_matrix(n,kind)
    L=sum(mat[0])
    need(L and all(sum(row)==L for row in mat),"constant integer row sum")
    u=max(map(max,mat))
    c,d,E,H,h=geometry(m,k)
    J=[i for i in range(m) if which=="all" or (i+k)%3!=0]
    S=greedy(J,H if method=="broad" else h,m)
    audit_selected(m,c,d,S,E if method=="broad" else None)
    pivots=[(i+d)%m for i in S]
    rows={i:tuple(((i+j)%m,a) for j,a in c.items()) for i in J}
    retained=[i for i in range(m) if i not in pivots]
    edges=[(i,(i+1)%m) for i in retained if (i+1)%m in retained]
    count=min(n,2*D+1)
    local_upper=count*u*u

    def accepts(word,row):
        return near_zero_mod(sum(a*word[j] for j,a in row),n,D)

    full_mass=0
    selected_mass=0
    full_words=0
    for word in product(range(n),repeat=m):
        if not all(accepts(word,rows[i]) for i in S):
            continue
        a=prod(mat[word[i]][word[(i+1)%m]] for i in range(m))
        selected_mass+=a
        if all(accepts(word,rows[i]) for i in J):
            full_mass+=a
            full_words+=1

    conditional=0
    chains=0
    local_rows=0
    max_local=0
    for values in product(range(n),repeat=len(retained)):
        word=[0]*m
        for i,v in zip(retained,values):
            word[i]=v
        outer=prod(mat[word[i]][word[j]] for i,j in edges)
        chains+=outer
        local=[]
        for i,z in zip(S,pivots):
            A=word[(z-1)%m]
            B=word[(z+1)%m]
            q=w=0
            for x in range(n):
                word[z]=x
                if accepts(word,rows[i]):
                    q+=1
                    w+=mat[A][x]*mat[x][B]
            word[z]=0
            need(q==count and w<=local_upper,
                 "one conditioned pivot factor bounded by residue count times sup squared")
            max_local=max(max_local,w)
            local_rows+=1
            local.append(w)
        conditional+=outer*prod(local)
    s=len(S)
    need(s>0 and len(edges)==m-2*s,"non-adjacent deletions leave s directed chain fragments")
    need(chains==n**s*L**(m-2*s),"row-stochastic chain-fragment mass including isolated vertices")
    bound=(n*local_upper)**s * L**(m-2*s)
    stated_bound=(n*(2*D+1)*u*u)**s * L**(m-2*s)
    need(full_mass<=selected_mass==conditional<=bound<=stated_bound,
         "positivity replacement yields full exact event bound")
    if kind=="uniform":
        need(selected_mass==bound,"uniform selected event attains the stated local bound")
    return dict(N=n,m=m,k=k,D=D,matrix_kind=kind,selector=method,target_indices=J,
                independent_constraint_indices=S,eliminated_positions=pivots,
                integer_matrix=mat,normalizing_denominator=L**m,
                target_event_numerator=full_mass,selected_event_numerator=selected_mass,
                positivity_bound_numerator=stated_bound,target_words=full_words,
                conditioned_local_products=local_rows,max_conditioned_local_product=max_local,
                corresponding_local_upper=local_upper,remaining_chain_numerator=chains)


ZERO=(0,0)
ONE=(1,0)
UNITS=((1,0),(0,1),(-1,0),(0,-1))


def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(a,k):
    return k*a[0], k*a[1]


def conj(a):
    return a[0],-a[1]


def sum_g(seq):
    a=ZERO
    for b in seq:
        a=add(a,b)
    return a


def twist_fixture(n,m,seed,self_product):
    rng=Random(seed)
    make=lambda: [[[tuple(rng.randint(-2,2) for _ in range(2))
                     for _ in range(n)] for _ in range(n)] for _ in range(m)]
    phase=lambda: [[UNITS[rng.randrange(4)] for _ in range(n)] for _ in range(m)]
    A,P=make(),phase()
    B,Q=(A,P) if self_product else (make(),phase())

    def amplitude(matrix,phases,x):
        a=ONE
        for i in range(m):
            a=mul(a,mul(phases[i][x[i]],matrix[i][x[i]][x[(i+1)%m]]))
        return a

    words=list(product(range(n),repeat=m))
    groups=defaultdict(list)
    for x in words:
        groups[tuple(x.count(a) for a in range(n))].append(x)
    a={x:amplitude(A,P,x) for x in words}
    b={x:conj(amplitude(B,Q,x)) for x in words}
    perm=list(permutations(range(m)))
    once=naive=simple=repeat=ZERO
    exact_pairs=0
    direct_permutation_terms=0
    factors=set()
    for occupation,X in groups.items():
        f=prod(factorial(k) for k in occupation)
        factors.add(f)
        fs=set(X)
        direct=sum_g(mul(a[x],b[y]) for x in X for y in X)
        need(direct==mul(sum_g(a[x] for x in X),sum_g(b[y] for y in X)),
             "complex amplitude grouping by exact occupation")
        exact_pairs+=len(X)**2
        per=ZERO
        for x in X:
            mult=Counter(tuple(x[j] for j in p) for p in perm)
            need(set(mult)==fs and set(mult.values())=={f},
                 "all time-permutation fibers have exactly the factorial multiplicity")
            direct_permutation_terms+=sum(mult.values())
            per=add(per,sum_g(scale(mul(a[x],b[y]),q) for y,q in mult.items()))
        need(per==scale(direct,f),"twisted permutation sum overcounts repeated occupations")
        need((per[0]%f,per[1]%f)==ZERO and (per[0]//f,per[1]//f)==direct,
             "division on each occupation class yields exact once-only Gaussian sum")
        once=add(once,direct)
        naive=add(naive,per)
        if f==1:
            simple=add(simple,direct)
        else:
            repeat=add(repeat,direct)
    need(add(simple,repeat)==once,"simple and repeated occupations partition the once-only sum")
    if self_product:
        need(once[1]==naive[1]==0 and 0<=once[0]<=naive[0],
             "same-twist balanced quadratic sum is real nonnegative")
    need(naive!=once,"fixture exhibits actual difference from factorial overcount")
    return dict(N=n,m=m,seed=seed,same_left_and_right_time_dependent_twist=self_product,
                occupations=len(groups),observed_factorial_factors=sorted(factors),
                balanced_rooted_pairs=exact_pairs,
                enumerated_permutation_word_terms=direct_permutation_terms,
                once_only_gaussian_total=once,unadjusted_permutation_gaussian_total=naive,
                once_only_simple_total=simple,once_only_repeated_total=repeat)


def main():
    graph=graph_audit()
    events=[positivity_fixture(*x) for x in (
        (3,5,1,0,"uniform","all","broad"),
        (3,7,3,0,"noncolumn","skip","direct"),
        (5,5,4,0,"circulant","all","broad"),
        (5,6,2,1,"zeros","all","direct"),
        (3,10,1,0,"uniform","all","broad"),
        (3,10,9,0,"circulant","all","broad"),
        (3,9,4,1,"noncolumn","skip","direct"),
    )]
    need(any(len(x["independent_constraint_indices"])>1 for x in events),
         "more than one independent eliminated pivot exercised")
    twists=[twist_fixture(*x) for x in (
        (2,4,711,True),(3,4,741,False),(3,5,773,True),(4,4,805,False),(3,6,853,False),
    )]
    print(json.dumps(dict(greedy_stencil_geometry=graph,
                          exact_positive_event_fixtures=events,
                          exact_twisted_occupation_fixtures=twists,
                          scope="Exact arithmetic finite controls, not a check of analytic native-unitary estimates."),
                     indent=2,sort_keys=True))


if __name__=="__main__":
    main()
