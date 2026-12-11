#!/usr/bin/env python3
"""Exact partial affine pivot, congruence, and Cauchy-fibre controls."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod
from random import Random
import json


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def build(m,sig,eps,offset):
    I={i for i in range(m) if sig[i]>=0}
    inv={sig[i]:i for i in I}
    need(len(inv)==len(I),"partial injection")
    rows={}
    closed={}
    for i in I:
        local={(i-1)%m,i,(i+1)%m}
        if not local<=I or (sig[i]==i and eps[i]==1):
            continue
        row=Counter()
        c=0
        for j,w in (((i-1)%m,1),(i,-6),((i+1)%m,1)):
            row[j]+=w
            row[sig[j]]-=w*eps[j]
            c-=w*offset[j]
        row={j:w for j,w in row.items() if w}
        expect=(-12 if sig[i]==i else
                -6-(eps[inv[i]] if i in inv and inv[i] in local else 0))
        need(row[i]==expect and expect in {-12,-7,-6,-5},
             "clean affine pivot coefficient has the stated four possibilities")
        rows[i]=row,c
        rev=set()
        if i in inv:
            a=inv[i]
            rev={(a-1)%m,a,(a+1)%m}
        closed[i]=local|{sig[j] for j in local}|rev
        need(i in closed[i] and len(closed[i])<=9,
             "structural closed dependency neighborhood has size at most nine")
    for i in rows:
        L=rows[i][0]
        for j in rows:
            K=rows[j][0]
            need((j in closed[i]) == (i in closed[j]),
                 "structural conflict is symmetric on the clean region")
            if j in L or i in K or j in {(i-1)%m,i,(i+1)%m}:
                need(j in closed[i],"all actual conflicts are excluded")
    return rows,closed


def greedy(J,rows,closed,m):
    left=set(J)
    out=[]
    while left:
        i=min(left)
        out.append(i)
        left.difference_update(closed[i])
    need(9*len(out)>=len(J),"greedy retains at least a ninth")
    for i in out:
        need(set(rows[i][0]).intersection(out)=={i},
             "selected pivot is not present in any other selected row")
        need((i-1)%m not in out and (i+1)%m not in out,
             "nonadjacent pivots")
    return out


def affine_control():
    count=Counter()
    coefficients=Counter()
    max_neighborhood=(0,None)
    rng=Random(1701)

    def verify(m,sig,eps,offset,exhaust,word):
        nonlocal max_neighborhood
        rows,closed=build(m,sig,eps,offset)
        count["partial_affine_cases"]+=1
        count["eligible_center_controls"]+=len(rows)
        if rows:
            i=max(closed,key=lambda j:len(closed[j]))
            if len(closed[i])>max_neighborhood[0]:
                max_neighborhood=(len(closed[i]),dict(m=m,center=i,sigma=sig,epsilon=eps,
                                                     neighbors=sorted(closed[i])))
        for i,(r,c) in rows.items():
            coefficients[r[i]]+=1
            L=sum(w*(word[j]-eps[j]*word[sig[j]]-offset[j])
                  for j,w in (((i-1)%m,1),(i,-6),((i+1)%m,1)))
            need(L==c+sum(w*word[j] for j,w in r.items()),"literal affine stencil, including offsets")
        keys=sorted(rows)
        if exhaust:
            tests=[S for k in range(len(keys)+1) for S in combinations(keys,k)]
        else:
            tests=[keys,keys[::2],keys[1::2],[i for i in keys if (5*i+2)%7<5]]
        for J in tests:
            S=greedy(J,rows,closed,m)
            count["target_subsets_packed"]+=1
            for i,j in combinations(S,2):
                if (set(rows[i][0])&set(rows[j][0]))-set(S):
                    count["selected_pairs_sharing_exterior_labels"]+=1

    for m in (3,4,5):
        for k in range(m+1):
            for I in combinations(range(m),k):
                for image in permutations(range(m),k):
                    sig=[-1]*m
                    for i,j in zip(I,image):
                        sig[i]=j
                    for signs in product((-1,1),repeat=k):
                        eps=[1]*m
                        for i,s in zip(I,signs):
                            eps[i]=s
                        offset=[13*i-3*j+7*s for i,(j,s) in enumerate(zip(sig,eps))]
                        word=tuple((13*i*i+7*i+11)%29-14 for i in range(m))
                        verify(m,sig,eps,offset,True,word)
                        count["fully_enumerated_small_partial_injections_with_signs"]+=1
    for m in (6,7,8,9,10,12,17,29):
        for _ in range(160):
            k=rng.randrange(max(1,m//2),m+1)
            I=rng.sample(range(m),k)
            img=rng.sample(range(m),k)
            sig=[-1]*m
            for i,j in zip(I,img):
                sig[i]=j
            eps=[rng.choice((-1,1)) for _ in range(m)]
            offset=[rng.randint(-80,120) for _ in range(m)]
            word=[rng.randint(-50,90) for _ in range(m)]
            verify(m,sig,eps,offset,False,word)
    need(set(coefficients)=={-12,-7,-6,-5},"all attainable pivot coefficients exercised")
    need(max_neighborhood[0]==9 and count["selected_pairs_sharing_exterior_labels"]>0,
         "sharp structural neighborhood and exterior-label overlap exercised")
    return dict(counts=count, exact_pivot_coefficient_histogram=coefficients,
                maximum_closed_neighborhood=max_neighborhood[0],
                maximum_closed_neighborhood_witness=max_neighborhood[1])


def dist(z,n):
    x=z%n
    return min(x,n-x)


def congruence_control():
    count=0
    noncoprime=0
    maximum_slack_actual=-100
    maximum_slack_generic=-100
    witness=None
    ns=[n for n in range(9,124,2) if any(n%p==0 for p in range(3,isqrt(n)+1,2))]
    for n in ns:
        for c in (*range(-12,-4),*range(5,13)):
            g=gcd(c,n)
            actual=abs(c) in {5,6,7,12}
            for B in range(n):
                hist=[0]*((n+1)//2)
                for z in range(n):
                    hist[dist(c*z+B,n)]+=1
                seen=0
                for D,h in enumerate(hist):
                    seen+=h
                    exact=g*sum((x-B)%g==0 for x in range(-D,D+1))
                    need(seen==exact and seen<=min(n,2*D+g)<=2*D+12,
                         "exact modular fiber count and additive allowance")
                    count+=1
                    if g>1:
                        noncoprime+=1
                    maximum_slack_generic=max(maximum_slack_generic,seen-2*D)
                    if actual and seen-2*D>maximum_slack_actual:
                        maximum_slack_actual=seen-2*D
                        witness=dict(N=n,c=c,B=B,integer_radius=D,solutions=seen)
            if actual:
                need(g<=7,"sharper odd-modulus allowance for attainable pivot coefficients")
    need(maximum_slack_actual==7 and maximum_slack_generic==11,"sharp additive slacks")
    return dict(odd_composite_moduli=ns, congruence_count_controls=count,
                noncoprime_coefficient_controls=noncoprime,
                maximum_slack_on_abs_c_between_5_and_12=maximum_slack_generic,
                maximum_slack_on_attainable_pivots=maximum_slack_actual,
                attainable_slack_witness=witness)


UNITS=((1,0),(0,1),(-1,0),(0,-1))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0],-a[1]


def pfixture(n,m,sig,eps,offset,J,D):
    rows,closed=build(m,sig,eps,offset)
    need(set(J)<=set(rows),"fixture target is clean")
    S=greedy(J,rows,closed,m)
    I=[i for i in range(m) if sig[i]>=0]
    unassigned=[i for i in range(m) if i not in I]
    q=len(unassigned)
    residues=range(n)
    ext=list(product(residues,repeat=q))
    need(len(ext)==n**q,"unassigned coordinates")
    # Use genuine Gaussian integers with integral magnitudes and constant
    # row sums of their squared magnitudes. Both words share this matrix.
    A=[[(lambda a,u:(a*u[0],a*u[1]))(1+((b-a)%n)%3,UNITS[(a+2*b)%4])
        for b in residues] for a in residues]
    H=[[a*a+b*b for a,b in row] for row in A]
    L=sum(H[0])
    need(all(sum(row)==L for row in H),"integer constant row sum of P numerator")
    Hmax=max(map(max,H))
    states={}
    for x in product(residues,repeat=m):
        norm=1
        value=(1,0)
        for i,a in enumerate(x):
            b=x[(i+1)%m]
            norm*=1+((b-a)%n)%3
            value=mul(value,A[a][b])
        need(norm*norm==value[0]**2+value[1]**2,"Gaussian integer path modulus")
        states[x]=norm,value
    raw_selected=0
    raw_target=0
    Wleft=0
    Wright=0
    absolute=0
    signed=(0,0)
    y_project=set()
    all_y=Counter()
    actual_pairs=0
    selected_pairs=0
    admitted_x=0

    def accepts(word,i):
        r,b=rows[i]
        return dist(b+sum(c*word[j] for j,c in r.items()),n)<=D

    for x,(a,av) in states.items():
        selected=all(accepts(x,i) for i in S)
        target=selected and all(accepts(x,i) for i in J)
        if selected:
            raw_selected+=a*a
        if target:
            raw_target+=a*a
            admitted_x+=1
        y=[0]*m
        for i in I:
            y[i]=(eps[i]*x[sig[i]]+offset[i])%n
        for t in ext:
            for i,v in zip(unassigned,t):
                y[i]=v
            y0=tuple(y)
            all_y[y0]+=1
            actual_pairs+=1
            if target:
                z,zv=states[y0]
                y_project.add(y0)
                Wleft+=a*a
                Wright+=z*z
                absolute+=a*z
                signed=add(signed,mul(av,conj(zv)))
                selected_pairs+=1
    need(len(all_y)==n**m and set(all_y.values())=={n**q}
         and actual_pairs==n**(m+q),"exact both-way fibers N^q under partial affine relation")
    projected_right=sum(states[y][0]**2 for y in y_project)
    total_right=sum(a*a for a,_ in states.values())
    need(Wleft==n**q*raw_target and Wright<=n**q*projected_right
         and selected_pairs==admitted_x*n**q,"precise Cauchy marginal multiplicities")
    need(signed[0]**2+signed[1]**2<=absolute**2<=Wleft*Wright
         <=n**(2*q)*raw_target*projected_right,"Cauchy with N^q outside, exact integer squares")

    s=len(S)
    rest=[j for j in range(m) if j not in S]
    remaining_edges=[(j,(j+1)%m) for j in rest if (j+1)%m in rest]
    need(s>0 and len(remaining_edges)==m-2*s,"nonadjacent retained/erased chain count")
    gmax=max(gcd(rows[i][0][i],n) for i in S)
    delta=min(n,2*D+gmax)*Hmax**2
    conditional=chains=controls=0
    for ext_x in product(residues,repeat=len(rest)):
        w=[0]*m
        for j,a in zip(rest,ext_x):
            w[j]=a
        f=prod(H[w[i]][w[j]] for i,j in remaining_edges)
        chains+=f
        for i in S:
            aa,bb=w[(i-1)%m],w[(i+1)%m]
            local=k=0
            for z in residues:
                w[i]=z
                if accepts(w,i):
                    k+=1
                    local+=H[aa][z]*H[z][bb]
            w[i]=0
            need(k<=min(n,2*D+gcd(rows[i][0][i],n)) and local<=delta,
                 "conditional original two-edge positive replacement")
            f*=local
            controls+=1
        conditional+=f
    bound=N_chain=n**s * L**(m-2*s)
    need(chains==bound,"exact stochastic chain factors N^s")
    pbound=N_chain*delta**s
    need(raw_target<=raw_selected==conditional<=pbound,
         "positive x coordinate bound holds even with shared retained labels")
    need(absolute**2<=n**(2*q)*pbound*total_right,
         "positive elimination and Cauchy combine with only N^q free factors")
    overlap=[(i,j,sorted((set(rows[i][0])&set(rows[j][0]))-set(S)))
             for i,j in combinations(S,2) if (set(rows[i][0])&set(rows[j][0]))-set(S)]
    return dict(N=n,m=m,sigma=sig,epsilon=eps,offset=offset,target_indices=J,
                independent_centers=S,selected_center_exterior_overlaps=overlap,
                pivot_coefficients=[rows[i][0][i] for i in S],integer_radius=D,
                unmatched_q=q,both_way_fiber_size=n**q,all_partial_affine_pairs=actual_pairs,
                target_pairs=selected_pairs,conditioned_original_pair_factors=controls,
                common_normalizing_denominator=L**m,
                target_x_weight_numerator=raw_target,selected_x_weight_numerator=raw_selected,
                x_positivity_upper_numerator=pbound,cauchy_first_marginal_numerator=Wleft,
                cauchy_second_marginal_numerator=Wright,absolute_pair_weight_numerator=absolute,
                coherent_gaussian_pair_numerator=signed)


def main():
    positive=[pfixture(*a) for a in (
        (5,6,(0,1,2,3,4,-1),(1,-1,-1,-1,1,1),(-3,4,2,-1,1,0),(1,3),0),
        (5,5,(2,0,3,1,-1),(-1,1,1,-1,1),(1,-1,2,4,0),(1,2),1),
        (9,5,(2,0,3,1,-1),(-1,1,-1,1,1),(-2,3,7,-4,0),(1,2),1),
        (21,3,(1,2,0),(1,1,1),(0,0,0),(1,),0),
    )]
    need(any(x["selected_center_exterior_overlaps"] and x["unmatched_q"] for x in positive),
         "shared exterior labels and free coordinates coexist in exact test")
    need(any(x["unmatched_q"]==1 and x["both_way_fiber_size"]>1 for x in positive),
         "nontrivial free-position factor exercised")
    print(json.dumps(dict(partial_affine_geometry=affine_control(),
                          exact_composite_congruences=congruence_control(),
                          exact_positivity_and_cauchy_fixtures=positive,
                          scope="Exact finite tests of clean partial affine pivots; not the native analytical form-factor limit."),
                     indent=2,sort_keys=True))


if __name__=="__main__":
    main()
