#!/usr/bin/env python3
"""Exact bounded-harmonic cat words and modular force-four excursion controls."""
from collections import Counter, deque
from fractions import Fraction
from itertools import product
import json


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def ceildiv(a,b):
    return -(-a//b)


def r5(H):
    n,k=1,0
    while n < H+1:
        n*=5
        k+=1
    return k


def cat_step(k,c):
    return 3*k+2*c,4*k+3*c


def chain(a,b,n):
    out=[a,b]
    while len(out)<n:
        out.append(6*out[-1]-out[-2])
    return out


def interval_counts(H,labels,admissible_integer_q):
    # For A_0=0, A_1=1, all c_j=A_j*c_1-A_(j-1)*c_0 (j>=1),
    # and A_j>0 for j>=1. Intersect the exact integer intervals for c_1
    # for each c_0; lattice spacing 4 is the exact Fourier projection.
    A=[0,1]
    while len(A)<labels:
        A.append(6*A[-1]-A[-2])
    w=4 if admissible_integer_q else 1
    ans=0
    witness=None
    for a in range(-H,H+1):
        lo,hi=-H,H
        for j in range(2,labels):
            lo=max(lo,ceildiv(-H+A[j-1]*a,A[j]))
            hi=min(hi,(H+A[j-1]*a)//A[j])
            if lo>hi:
                break
        if lo>hi:
            continue
        first=lo+(3*a-lo)%w
        if first>hi:
            continue
        count=(hi-first)//w+1
        if a==0 and lo<=0<=hi:
            count-=1
        ans+=count
        if count and witness is None:
            b=first if a or first else first+w
            v=chain(a,b,labels)
            need((a or b) and all(abs(x)<=H for x in v),"exact interval witness")
            if admissible_integer_q:
                for i,(c,c1) in enumerate(zip(v,v[1:])):
                    need((c1-3*c)%4==0,"integer q-frequency at each projection")
                    k=(c1-3*c)//4
                    k1,out=cat_step(k,c)
                    need(out==c1 and (i+2>=len(v) or 4*k1+3*out==v[i+2]),
                         "classical compression includes, and only includes, the native relation")
            witness=v
    return ans,witness


def classical_controls():
    raw=0
    for k,c in product(range(-25,26),repeat=2):
        k1,c1=cat_step(k,c)
        _,c2=cat_step(k1,c1)
        need((c1-3*c)==4*k and c2==6*c1-c,"classical native Fourier action")
        if (k,c)!=(0,0):
            need((c,c1)!=(0,0),"nonzero Fourier mode and nonzero harmonic pair")
        raw+=1
    checks=0
    for H in range(1,21):
        for labels in range(2,2*r5(H)+4):
            for native in (False,True):
                truth=sum((a or b)!=0 and (not native or (b-3*a)%4==0)
                          and max(map(abs,chain(a,b,labels)))<=H
                          for a,b in product(range(-H,H+1),repeat=2))
                need(truth==interval_counts(H,labels,native)[0],"direct small mode search")
                checks+=1
    cases=[]
    for H in (1000,10000):
        r=r5(H)
        L=2*r+2
        fits=[]
        for n in range(2,L+2):
            native,witness=interval_counts(H,n,True)
            all_integer,all_witness=interval_counts(H,n,False)
            need(native<=all_integer,"projection is a restriction of the integer recurrence")
            fits.append(dict(harmonic_labels=n,transitions=n-1,
                             projected_nonzero_initial_pairs=native,
                             unrestricted_nonzero_initial_pairs=all_integer,
                             projected_witness=witness,unrestricted_witness=all_witness))
        need(fits[L-2]["harmonic_labels"]==L and fits[L-2]["unrestricted_nonzero_initial_pairs"]==0
             and fits[L-1]["harmonic_labels"]==L+1 and fits[L-1]["unrestricted_nonzero_initial_pairs"]==0,
             "there are no nonzero words at the cutoff under either endpoint convention")
        maximum=max(x["harmonic_labels"] for x in fits if x["projected_nonzero_initial_pairs"]>0)
        cases.append(dict(H=H,integer_log5_ceiling=r,cutoff_L=L,
                          maximum_number_of_projected_harmonic_labels=maximum,
                          exact_survival=fits))
    return dict(raw_cat_action_checks=raw,independent_small_integer_pair_counts=checks,
                illustrative_cases=cases)


def margin(H):
    L=2*r5(H)+2
    return Fraction((2*H+1)**L * L * (2*10**4)*(1+H),10**80)


def decimal_exponent(q):
    e=0
    x=q
    while x<1:
        x*=10
        e-=1
    while x>=10:
        x/=10
        e+=1
    need(1<=x<10,"normalized exact decimal exponent")
    return e


def margins():
    need(margin(1000)<Fraction(1,10**32) and margin(10000)<Fraction(1,10**10),
         "strict exact entropy margins")
    need(margin(15624)<1 and margin(15625)>1,
         "last admissible H for this numerical expression")
    out=[]
    for H in (1000,10000,15624,15625):
        q=margin(H)
        out.append(dict(H=H,L=2*r5(H)+2, force_budget_on_main_fixture=2000 if H==1000 else None,
                        exact_numerator=q.numerator,exact_denominator=q.denominator,
                        strict_below_one=q<1,decimal_exponent_floor=decimal_exponent(q)))
    return out


def centered(z,n):
    return (z+n//2)%n-n//2


def raw_force(a,b,c):
    return a-6*b+c


def force(word,n,cycle=False):
    if cycle:
        pairs=zip(word[-1:]+word[:-1],word,word[1:]+word[:1])
    else:
        pairs=zip(word,word[1:],word[2:])
    return [centered(raw_force(a,b,c),n) for a,b,c in pairs]


def low_controls():
    A=(-1,0,1)
    count=0
    for n in range(13,256,2):
        triples={t for t in product(A,repeat=3) if abs(centered(raw_force(*t),n))<=4}
        allowed={t for t in product(A,repeat=3) if t[1]==0 or t[0]==t[1]==t[2]}
        need(triples==allowed,"avoid all low-triple wrap at odd N>=13")
        count+=27
    lengths=[]
    for L in range(1,11):
        good=set()
        loops=set()
        for d in product(A,repeat=L):
            if all(abs(r)<=4 for r in force(d,13)):
                good.add(d)
            if all(abs(r)<=4 for r in force(d,13,True)):
                loops.add(d)
        exact={d for d in product(A,repeat=L) if all(t==0 for t in d[1:-1])
               or all(t==1 for t in d) or all(t==-1 for t in d)}
        need(good==exact and len(good)==(3 if L==1 else 9 if L==2 else 11)
             and loops=={(a,)*L for a in A},"exact finite low segment and cyclic low words")
        lengths.append(dict(digit_length=L,linear_sequences=len(good),cyclic_sequences=len(loops)))
    alias=(-1,1,-1)
    need(raw_force(*alias)==-8 and centered(raw_force(*alias),11)==3,
         "small odd modulus low-basin aliasing")
    return dict(modular_low_triple_controls=count,length_controls=lengths,
                small_modulus_exception=dict(N=11,triple=alias,raw_force=-8,centered_force=3))


def modular_neighbors(a,b,n,cap):
    for r in range(-4,5):
        c=centered(6*b-a+r,n)
        if abs(c)<=cap:
            yield b,c,r


def cap_bfs(n,R,T):
    # Search for a forbidden high excursion entirely below the theorem's
    # excursion threshold, on a directed graph of consecutive residue pairs.
    seen=set()
    work=deque()
    checked=0
    for a,b in product(range(-R,R+1),repeat=2):
        for u,v,r in modular_neighbors(a,b,n,T):
            need(raw_force(a,b,v)==r,"exact unwrapping below excursion threshold")
            checked+=1
            if max(abs(u),abs(v))>R and (u,v) not in seen:
                seen.add((u,v))
                work.append((u,v))
    while work:
        a,b=work.popleft()
        for u,v,r in modular_neighbors(a,b,n,T):
            checked+=1
            need(raw_force(a,b,v)==r,"exact unwrapping below excursion threshold")
            need(max(abs(u),abs(v))>R,"bracketed high excursion cannot close below threshold")
            if (u,v) not in seen:
                seen.add((u,v))
                work.append((u,v))
    return len(seen),checked


def actual_excursion(n,R):
    cap=n//2
    parent={}
    work=deque()
    for a,b in product(range(-R,R+1),repeat=2):
        for u,v,_ in modular_neighbors(a,b,n,cap):
            if max(abs(u),abs(v))>R and (u,v) not in parent:
                parent[u,v]=(a,b)
                work.append((u,v))
    while work:
        a,b=work.popleft()
        for u,v,_ in modular_neighbors(a,b,n,cap):
            if max(abs(u),abs(v))<=R:
                out=[(u,v),(a,b)]
                while out[-1] in parent:
                    out.append(parent[out[-1]])
                out.reverse()
                path=[out[0][0]]+[q[1] for q in out]
                h=[max(abs(x),abs(y)) for x,y in out]
                need(h[0]<=R and h[-1]<=R and all(z>R for z in h[1:-1]),
                     "witness has a single maximal high segment and both low brackets")
                bforce=force(tuple(path),n)
                need(all(abs(z)<=4 for z in bforce) and 8*max(h)>=n-4,
                     "exact modular high excursion obeys the required maximum")
                return dict(N=n,R=R,digits=path,heights=h,centered_forces=bforce,
                            peak=max(h),threshold_ceiling=ceildiv(n-4,8))
            if (u,v) not in parent:
                parent[u,v]=(a,b)
                work.append((u,v))
    return None


def excursion_controls():
    checked=0
    nodes=0
    instances=0
    for n in range(13,194,2):
        T=ceildiv(n-4,8)-1
        need(8*T+4<n and 8*(T+1)+4>=n,"largest integer subthreshold cap")
        for R in range(2,T):
            U,V=cap_bfs(n,R,T)
            nodes+=U
            checked+=V
            instances+=1
    actual=[actual_excursion(n,R) for n,R in ((15,2),(27,2),(45,2),(63,4),(81,4),(121,3),(191,7))]
    need(all(x is not None for x in actual),"actual wrapped excursion witnesses")
    sharp=[]
    for M in (3,4,5,8,17,100,10**6):
        n,R=8*M-3,M-1
        d=(-R,R,-M,R,-R,M)
        b=force(d,n,True)
        h=[max(abs(a),abs(c)) for a,c in zip(d,d[1:]+d[:1])]
        need(b==[-4,4,1,4,-4,-1] and h==[R,M,M,R,M,M]
             and M==ceildiv(n-4,8),"cyclic family attains the excursion threshold ceiling")
        sharp.append(dict(N=n,R=R,peak=M,cyclic_digits=d,cyclic_forces=b,cyclic_heights=h))
    return dict(exhaustive_finite_state_caps=instances,reachable_subthreshold_high_states=nodes,
                exact_subthreshold_modular_edges=checked,actual_wrapped_excursions=actual,
                sharp_cyclic_family_samples=sharp)


def examples():
    binary=[]
    for m in (2,4,8,12,16,24):
        words={sum(((b,b) for b in seeds),()) for seeds in product((0,1),repeat=m//2)}
        good5=sum(all(abs(z)<=5 for z in force(word,101,True)) for word in words)
        good4=sum(all(abs(z)<=4 for z in force(word,101,True)) for word in words)
        need(len(words)==good5==2**(m//2) and good4==2,
             "literal positive entropy force-five family, absent at force four")
        binary.append(dict(rooted_cycle_length=m,force_five_words=good5,force_four_words=good4))
    wrapped=[]
    for n in (15,21,27,51,81,99,303):
        d=n//3
        v=(0,d,0,-d)
        need(force(v,n,True)==[0]*4,"exact nonzero aliased force-zero cycle")
        A=(-d,0,d)
        for a,b,c in product(A,repeat=3):
            r=centered(raw_force(a,b,c),n)
            need((abs(r)<=4)==((a+c)%n==0),"three-value aliases force the period-four law")
        wrapped.append(dict(N=n,digits=v,forces=force(v,n,True)))
    return dict(force_five_positive_entropy_words=binary,exact_three_value_aliases=wrapped)


def main():
    print(json.dumps(dict(classical_mode_compression=classical_controls(),
                          arithmetic_entropy_margin=margins(),
                          modular_low_geometry=low_controls(),
                          modular_high_geometry=excursion_controls(),examples=examples(),
                          scope="Deterministic integer arithmetic controls only; no analytic operator-norm convergence asserted."),
                     indent=2,sort_keys=True))


if __name__=="__main__":
    main()
