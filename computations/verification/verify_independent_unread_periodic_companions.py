"""Independent exact controls on one shared unread site, the clean badge, true thickened force tubes."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter
from itertools import product,combinations,permutations
from fractions import Fraction as F
from random import Random
from math import gcd,prod
import numpy as np
import json
from verify_native_cyclic_force_codes_finite import I,Z,roots,mats,house,nrm,mul,bar,sm,add,L,shift,period
S=Counter()
def ck(p,s):
    if not p:raise RuntimeError(s)
    S[s]+=1
def unread():
    rng=Random(84573)
    for n in (5,7,9,13,41):
        iv=pow(-8,-1,n)
        def ker(a,b):return (3*a*a-2*a*b+3*b*b)*iv
        for _ in range(120):
            a,c,am,dc,ap=[rng.randrange(n) for _ in range(5)];tups=[(rng.randrange(-3,4),rng.randrange(-4,5)) for _ in range(4)]
            edges=[(a,None),(None,c),(a+am,None),(None,c+ap)]
            def bare(u):
                return ker(a,u)+ker(u,c)-ker(a+am,u+dc)-ker(u+dc,c+ap)
            def kicked(u):
                q=0
                for j,((aa,bb),(ell,k)) in enumerate(zip(edges,tups)):
                    z0=(u+(dc if j>=2 else 0))%n
                    x=z0 if aa is None else aa;y=z0 if bb is None else bb
                    q+=(1 if j<2 else -1)*(k*x+ker(x+ell,y))
                return q
            r=(6*dc-am-ap)%n
            ck(all((bare(u+4)-bare(u))%n==r for u in range(n)),'literal_ramified_common_translation_pinned_four_bare_edges')
            A=[kicked(u)%n for u in range(n)];t=(A[1]-A[0])%n
            ck(all(z==(A[0]+t*j)%n for j,z in enumerate(A)),'fixed_ordered_weyl_history_single_exact_external_frequency')
            C=Counter(A);d=gcd(t,n)
            ck(all(v==d for v in C.values()) and len(C)==n//d,'finite_chain_exact_nonzero_phase_orthogonality')
        for a,b,z in product(range(n),repeat=3):
            if a==b or not z:continue
            u0=Counter((a,(b+z)%n));u1=Counter((b,(a+z)%n))
            ck(u0!=u1,'every_other_common_site_edit_forces_unequal_integer_histogram')
    # Fixed-exterior cut product for arbitrary temporal permutations.
    U,d=house((1,2,-1));V,e=house((1,1,2));A=[[roots[(i*i)%3] if i==j else Z for j in range(3)] for i in range(3)];U=mats(U,mats(A,V));dn=(d*e)**2
    P=[[nrm(z) for z in row] for row in U];n=3
    for m in (5,6):
        X=list(product(range(n),repeat=m))
        for i in range(m):
            def pos(w):return prod(P[w[j]][w[(j+1)%m]] for j in range(m) if j not in ((i-1)%m,i))
            for _ in range(3):
                pi=list(range(m));rng.shuffle(pi)
                p1=[pos(w) for w in X];p2=[pos(tuple(w[j] for j in pi)) for w in X]
                ck(sum(p1)==sum(p2)==n*n*dn**(m-2),'true_unmatched_permutation_exterior_cauchy_n_squared')
    for n in range(3,10):
        for k in range(2,7):
            h=k+3
            for z in range(1,n):
                for s in range(1,h):
                    x=[rng.randrange(n) for _ in range(h)];y=x[s:]+x[:s];j=rng.randrange(h)
                    x[j]=(x[j]+z)%n;y[j]=(y[j]+z)%n
                    ck(sum(a!=b for a,b in zip(y,x[s:]+x[:s]))==2,'single_common_edit_of_rotation_has_exact_two_mismatches')
    # Moderate threshold/constants using integer rationals, with e<3.
    tau=F(1,10**80);delta=F(1,10**75);t=800*tau;gamma=t/6;B=7/delta
    ck(50*gamma*B==F(7,15)<F(1,2) and t/36>4*3*F(79,50)*tau,'actual_literal_gap_badge_positive_margins')
    ck(4*(1+F(6,10**72))**2<5,'actual_native_four_image_flatness_constant')
def orbit_tubes():
    def kernel_real(n,m):
        out=set()
        for a,b in product(range(n),repeat=2):
            x=[a,b]
            for _ in range(2,m):x.append((6*x[-1]-x[-2])%n)
            if L(tuple(x),n)==(0,)*m:out.add(tuple(x))
        return out
    def addv(a,b,n):return tuple((x+y)%n for x,y in zip(a,b))
    for n,m,p in [(3,8,4),(3,10,5),(3,12,6),(5,5,1),(7,6,3)]:
        k=m//p;K=kernel_real(n,m);xs=list(product(range(n),repeat=k));good=[a for a in xs if len(set(a))==1];bad=[a for a in xs if len(set(a))!=1]
        r=p//5;T=set()
        for v in range(r+1):
            for badj in combinations(range(p),v):
                for cols in product(*(bad if j in badj else good for j in range(p))):T.add(tuple(cols[j][i] for i in range(k) for j in range(p)))
        Kp={h for h in K if shift(h,p)==h};reps=[]
        un=set(K)
        while un:
            h=next(iter(un));reps.append(h);un.difference_update(addv(h,u,n) for u in Kp)
        seen=set();count=0
        for h in reps:
            tube={addv(h,x,n) for x in T}
            ck(seen.isdisjoint(tube),'exact_distinct_translated_folded_defect_tubes_disjoint')
            seen.update(tube);count+=int((0,)*m in tube)
        ck(count==1,'no_duplicate_scalar_pedestal')
        allimg={L(x,n) for x in T}
        ck(len(seen)==len(allimg)*len(K) and {L(x,n) for x in seen}==allimg,'exhaustive_true_saturated_folded_defect_fibres')
    for n in (6,8,9,12):
        for s in range(2,n+1):
            if n%s:continue
            # Extension by zero from the subgroup; coefficients duplicated with reciprocal coset index.
            sig=np.array([complex((-1)**j,j%3-1) for j in range(n//s)]);u=np.zeros(n,dtype=complex);u[::s]=sig
            a=np.abs(np.fft.fft(sig)).sum()/len(sig);b=np.abs(np.fft.fft(u)).sum()/n
            ck(abs(a-b)<2e-14,'normalized_fourier_l1_subgroup_zero_extension')
    rng=Random(18993)
    for m in range(4,17):
        n=41**52;ds=[n//10**77+rng.randrange(1,100) for _ in range(m)]
        r=L(tuple(ds),n)
        ck(period(tuple(ds))==period(r) and all(0<u<n//10**75 for u in r),'no_wrap_large_clean_box_force_period_exact')
    for n,m in [(3,4),(5,3),(7,3)]:
        G=list(product(range(n),repeat=m));K=kernel_real(n,m);F={L(x,n) for x in G}
        for j in range(1,m+1):
            for C in combinations(range(m),j):
                I=[v for v in G if all(t in C or x==0 for t,x in enumerate(v))]
                ck(sum(v in F for v in I)*len(K)>=n**j,'sparse_innovation_range_index_count')
        for j in range(min(m,4)+1):
            ck(len({w[:j] for w in G})==n**j,'arbitrary_prefix_word_lower_cardinality')
if __name__=='__main__':
    unread();orbit_tubes()
    print(json.dumps({'status':'PASS','checks':dict(sorted(S.items())),'scope':'independent finite controls on exact Weyl phases, histograms, saturated tubes, not proof of analytic estimates'},sort_keys=True))
