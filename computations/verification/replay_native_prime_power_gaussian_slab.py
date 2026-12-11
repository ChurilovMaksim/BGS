#!/usr/bin/env python3
"""Exact finite controls: prime-power native Gaussian slab and unit-charge constant."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd
import json


M = 5


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def divceil(a,b):
    return -(-a//b)


def totient(n):
    return sum(gcd(n,k)==1 for k in range(1,n+1))


def divisors(n,m):
    return [d for d in range(2,m+1) if n%d==0]


def partitions(n):
    # Restricted growth sequences enumerate each labelled partition once.
    def rec(word, k):
        if len(word)==n:
            yield word,k
            return
        for x in range(k+1):
            yield from rec(word+(x,),max(k,x+1))
    yield from rec((0,),1)


def block_charges(word,k,m):
    e=[0]*k
    for i,b in enumerate(word):
        e[b]+=1 if i<m else -1
    return e


def pattern_cuts(e):
    # Every unordered cut appears once, with block 0 in its complement.
    t=len(e)
    weights=Counter()
    for k in range(1,t):
        w=(-1)**(t-2)*factorial(k-1)*factorial(t-k-1)
        for B in combinations(e[1:],k):
            b=abs(sum(B))
            if b:
                weights[b]+=w
    return (-1)**(t-1)*factorial(t-1),weights


def eval_constant(cuts,n):
    a,B=cuts
    return a+sum(w*gcd(b,n) for b,w in B.items())


def enumerate_units(m):
    total=0
    eligible=Counter()
    direct_a=Counter()
    direct_b={}
    canon={}
    for word,t in partitions(2*m):
        total+=1
        e=block_charges(word,t,m)
        h=e.count(1)
        if not h or any(abs(z)>1 for z in e):
            continue
        need(e.count(-1)==h,"unit charge balance")
        s=t-2*h
        eligible[h,s]+=1
        if (h,s) not in canon:
            canon[h,s]=pattern_cuts([1]*h+[-1]*h+[0]*s)
        # Through m=4 compare each labelled pattern's own cuts, without
        # charge-canonical grouping, and audit the weight in aggregate.
        if m<=4:
            a,B=pattern_cuts(e)
            need((a,B)==canon[h,s],"charge-pattern cuts independent of order")
            direct_a[h]+=a
            direct_b.setdefault(h,Counter()).update(B)
    need(total=={2:15,3:203,4:4140,5:115975}[m],"Bell enumeration")
    return total,eligible,canon,direct_a,direct_b


def conv(a,b):
    z=[Q(0)]*(M+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:M+1-i]):
                if y:
                    z[i+j]+=x*y
    return z


ONE=[Q(1)]+[Q(0)]*M
T=[Q(0),Q(1)]+[Q(0)]*(M-1)


def plus(a,b):
    return [x+y for x,y in zip(a,b)]


def scale(a,k):
    return [k*x for x in a]


def powr(a,r):
    x=ONE.copy()
    for _ in range(r):
        x=conv(x,a)
    return x


def quotient(a,b):
    ans=[Q(0)]*(M+1)
    for n in range(M+1):
        ans[n]=(a[n]-sum(b[j]*ans[n-j] for j in range(1,n+1)))/b[0]
    return ans


def li2_power(W,d):
    z=[Q(0)]*(M+1)
    for j in range(1,M//d+1):
        z=plus(z,scale(powr(W,d*j),Q(1,j*j)))
    return z


def rhs_precompute():
    J=[Q(1,factorial(n)**2) for n in range(M+1)]
    Jd=[Q(n+1,factorial(n+1)**2) for n in range(M+1)]
    B=quotient(Jd,J)
    need(conv(B,J)==Jd,"formal J quotient")
    u=conv(T,conv(B,B))
    U=[powr(u,h) for h in range(M+1)]
    W=[Q(0)]+[Q(comb(2*h,h),h+1) for h in range(1,M+1)]
    need(W==conv(T,powr(plus(ONE,W),2)),"Catalan parameter formal identity")
    sqrt=quotient(plus(ONE,scale(W,-1)),plus(ONE,W))
    need(conv(sqrt,sqrt)==plus(ONE,scale(T,-4)),"square-root parametrization")
    G=[Q(0)]+[Q(comb(2*h,h),2*h)*(sum(Q(1,j) for j in range(1,h+1))-1)
                 for h in range(1,M+1)]
    corrections={d:scale(li2_power(W,d),Q(totient(d),d*d)) for d in range(2,M+1)}
    # Independently compare every positive cut weight with the relevant
    # coefficient of the W-power, not just the aggregate modal formula.
    exact_cut_identity_checks=0
    for h in range(1,M+1):
        for b in range(1,h+1):
            A=sum(comb(h,j+b)*comb(h,j)*factorial(2*j+b-1)
                  *factorial(2*h-2*j-b-1) for j in range(h-b+1))
            need(Q(A,factorial(h)**2)==powr(W,b)[h]/(b*b),
                 "positive oriented cut coefficient")
            exact_cut_identity_checks+=1
    return J,Jd,U,G,corrections,exact_cut_identity_checks


def native_action(word,n):
    inv8=pow(8,-1,n)
    return sum(-inv8*(3*x*x-2*x*y+3*y*y)
               for x,y in zip(word,word[1:]+word[:1]))%n


def native_numerator(word):
    return sum(3*x*x-2*x*y+3*y*y for x,y in zip(word,word[1:]+word[:1]))


def slab_controls(n,m):
    masks=[tuple(bool(i>>j&1) for j in range(m)) for i in range(1<<m)]
    data=Counter()
    for a,b in product(masks,repeat=2):
        charge=sum(a)-sum(b)
        g=gcd(charge,n)
        def polynomial(y,u):
            return (native_numerator(tuple(y+u*z for z in a))
                    -native_numerator(tuple(y+u*z for z in b)))
        c0,c2=polynomial(1,0),polynomial(0,1)
        off=polynomial(1,1)-c0-c2
        runs=sum(not a[i-1] and a[i] for i in range(m))-sum(
             not b[i-1] and b[i] for i in range(m))
        need(c0==0 and off==8*charge and c2==4*charge+2*runs,
             "integer native full cut quadratic in translation and difference")
        need(c0*c2-(off//2)**2==-16*charge*charge,
             "integer full-Hessian determinant and rank at a cut")
        data["exact_full_hessian_cut_controls"]+=1
        if not charge:
            data["zero_dipole_rank_at_most_one_controls"]+=1
            continue
        for v in range(0,n,n//g):
            plus=tuple(v if z else 0 for z in a)
            minus=tuple(v if z else 0 for z in b)
            q=(native_action(plus,n)-native_action(minus,n))%n
            need(charge*v%n==0 and v*v%n==0 and q==0,
                 "nonzero cut slab has no actual quadratic phase")
            data["exact_kernel_phase_controls"]+=1
            if g>1:
                data["nontrivial_gcd_kernel_controls"]+=1
    return dict(data)


def cyclotomic_reduce_p_power(hist,n,p):
    h=n//p
    d=n-h
    out=list(hist[:d])
    for v in range(h):
        c=hist[d+v]
        if c:
            for j in range(p-1):
                out[j*h+v]-=c
    return out


def shift_one(poly):
    # Coefficients of poly(1-w), in ascending order.
    return [(-1)**j*sum(c*comb(i,j) for i,c in enumerate(poly) if i>=j)
            for j in range(len(poly))]


def pi_valuation(poly, relation, p):
    # pi=1-zeta, and relation(pi)=0 with relation(0)=p.
    # An element is divisible by pi iff its constant coefficient is divisible
    # by p; divide by subtracting constant/p times the relation then shifting.
    need(relation[0]==p and len(relation)==len(poly)+1,"integral uniformizer relation")
    k=0
    while any(poly) and poly[0]%p==0:
        q=poly[0]//p
        poly=[(poly[i] if i<len(poly) else 0)-q*relation[i]
              for i in range(1,len(relation))]
        k+=1
    return k if any(poly) else None


def exact_pattern_tail(n,p,v,pos,neg):
    m=len(pos)
    need(n==p**v and n>=m*m and len(neg)==m,"prime-power pattern fixture")
    labels=set(pos+neg)
    t=len(labels)
    need(labels==set(range(t)),"consecutive block ids")
    e=block_charges(pos+neg,t,m)
    hist=[0]*n
    balanced=0
    for tail in product(range(1,n),repeat=t-1):
        if len(set(tail))!=t-1 or sum(x*b for x,b in zip(tail,e[1:]))%n:
            continue
        x=(0,)+tail
        q=(native_action(tuple(x[i] for i in pos),n)
           -native_action(tuple(x[i] for i in neg),n))%n
        hist[q]+=1
        balanced+=1
    cutoff=eval_constant(pattern_cuts(e),n)
    hist[0]-=cutoff
    residual=cyclotomic_reduce_p_power(hist,n,p)
    phi=n-n//p
    relation=shift_one([int(i%(n//p)==0) for i in range(phi+1)])
    k=pi_valuation(shift_one(residual),relation,p)
    threshold=divceil(v*phi,2)
    need(k is None or k>=threshold,"exact >=v/2 p-adic Gaussian tail filtration")
    return dict(N=n,p=p,v=v,m=m,positive_word=pos,negative_word=neg,
                block_charges=e, anchored_balanced_injections=balanced,
                integer_constant=cutoff,tail_zero=k is None,
                ramified_uniformizer_valuation=k,lower_bound_in_uniformizer_units=threshold)


def normalized_p_order(a,p):
    need(a != 0,"nonzero integer in p-adic valuation")
    k=0
    while a%p==0:
        k+=1
        a//=p
    return k


def main():
    J,Jd,U,G,C,coefs=rhs_precompute()
    allm={}
    specs=[(3,(3,1)),(9,(3,2)),(25,(5,2)),(27,(3,3)),(49,(7,2)),(77,None),
           (81,(3,4)),(125,(5,3)),(143,None),(243,(3,5)),(2187,(3,7)),
           (3125,(5,5)),(19683,(3,9))]
    fixtures=[]
    neutral_controls=0
    for m in range(2,M+1):
        total,counts,canon,direct_a,direct_b=enumerate_units(m)
        allm[m]=dict(set_partitions=total, all_unit_partitions=sum(counts.values()),
                     labelled_counts_by_h_s=[dict(h=h,s=s,patterns=q)
                                             for (h,s),q in sorted(counts.items())])
        for (h,s),count in counts.items():
            w=conv(powr(Jd,2*h),powr(plus(J,scale(ONE,-1)),s))[m-h]
            need(count==factorial(m)**2*w/(factorial(h)**2*factorial(s)),
                 "independent exact labelled-block EGF check")
            neutral_controls+=1
        for n,parameters in specs:
            if n<m*m:
                continue
            if parameters:
                p,v=parameters
                need(n==p**v,"prime-power family")
                fam=f"{p}^{v}"
            else:
                fam="rough "+{77:"7*11",143:"11*13"}[n]
            L=Counter()
            for (h,s),count in counts.items():
                L[h]+=count*eval_constant(canon[h,s],n)
            if m<=4:
                for h,x in L.items():
                    need(x==eval_constant((direct_a[h],direct_b[h]),n),
                         "individual-pattern weighted cut aggregation")
            corr=[Q(0)]*(M+1)
            for d in divisors(n,m):
                corr=plus(corr,C[d])
            htests=[]
            for h in range(1,m+1):
                mult=factorial(m)**2*U[h][m]
                baseline,increment=mult*G[h],mult*corr[h]
                need(baseline.denominator==increment.denominator==1,
                     "exact rational coefficient is integral")
                need(L[h]==baseline+increment,"per-charge generating formula")
                htests.append(dict(h=h,partition_cut_constant=L[h],
                                   baseline=int(baseline),correcting_increment=int(increment)))
            value=sum(L.values())
            need(value>=sum(x["baseline"] for x in htests)>0,
                 "aggregate nonnegative correction in checked clocks")
            certificate=None
            if parameters:
                w=normalized_p_order(value,p)
                certificate=dict(p=p,v=v,v_p_of_constant=w,
                                 valuation_obstruction_certifies_bare_nonzero=2*w<v)
            fixtures.append(dict(m=m,N=n,family=fam,relevant_divisors=divisors(n,m),
                                 integer_constant=value,by_h=htests,
                                 prime_power_valuation_check=certificate,**slab_controls(n,m)))
    tails=[
        exact_pattern_tail(9,3,2,(0,1,2),(3,4,5)),
        exact_pattern_tail(9,3,2,(0,1,2),(0,3,4)),
        exact_pattern_tail(25,5,2,(0,1,2,0,0),(0,3,4,0,0)),
        exact_pattern_tail(27,3,3,(1,1,1,2,0),(0,0,0,2,0)),
        exact_pattern_tail(27,3,3,(0,1,2,3),(0,2,1,3)),
        exact_pattern_tail(27,3,3,(0,1,2,0,0),(0,3,4,0,0)),
        exact_pattern_tail(81,3,4,(1,1,1,0),(2,2,0,3)),
    ]
    n,m,g=21,4,7
    a,b=(g,g,g,0),(0,0,0,0)
    z=(native_action(a,n)-native_action(b,n))%n
    need(n>=m*m and 3*g%n==0 and g*g%n!=0 and z==14,
         "nonrough composite slab counterexample")
    print(json.dumps(dict(
        fixture_scope="Exact finite prime-power and rough controls, not finite numerical Gaussian approximations.",
        rational_coefficient_cut_identity_checks=coefs,
        labelled_partition_and_species_counts=allm,
        neutral_labelled_EGF_controls=neutral_controls,
        fixtures=fixtures,
        exact_cyclotomic_tail_controls=tails,
        nonrough_composite_counterexample=dict(N=n,m=m,dipole_charge=3,chosen_kernel_label=g,
                                             native_phase_exponent=z,positive=a,negative=b)
    ),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
