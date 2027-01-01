#!/usr/bin/env python3
"""Independent exact finite algebra of 633ffafc. Not a physical flight proof."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import factorial, comb
import json
import sys

# Explicit requirements, optimizer invariant. This is a raw standalone control.
def req(cond, label):
    if not cond:
        raise RuntimeError(label)

counts=Counter(); adverse=Counter()

def add(a,k,v):
    if v:
        a[k] = a.get(k,F(0))+v
        if not a[k]: del a[k]

def mul(a,b,M):
    z={}
    for (p,u,v),q in a.items():
        for (r,c,d),s in b.items():
            if p+r<=M: add(z,(p+r,u+c,v+d),q*s)
    return z

def exp_clock(h,M):
    # Formal exp of sum h_s x^s(1-T^s)(1-T'^s).
    # Recurrence n A_n = sum_{s<=n} s G_s A_{n-s}; independently
    # compare the rational R product below.
    a=[{} for _ in range(M+1)];a[0][(0,0)]=F(1)
    for n in range(1,M+1):
        z={}
        for s,b in h.items():
            if s>n:continue
            for (u,v),q in a[n-s].items():
                for i,j in product((0,1),repeat=2):
                    add(z,(u+i*s,v+j*s),q*b*F(s,n)*(-1)**(i+j))
        a[n]=z
    return {(n,u,v):q for n,b in enumerate(a) for (u,v),q in b.items()}

def rational_R(M):
    den={(n,j,j):F(1) for n in range(M+1) for j in range(n+1)}
    num={(0,0,0):F(1),(1,1,0):F(-1),(1,0,1):F(-1),(2,1,1):F(1)}
    return mul(den,num,M)

def paired_derivative(a,M):
    z=[F(0)]*(M+1)
    for (p,u,v),q in a.items(): z[p]+=u*v*q
    return z

def tri(a,N,wrong_reflect_equal=False):
    out={}
    for (p,u,v),q in a.items():
        if u+v<=N: add(out,p,q*u*v)
        if u+v<N or wrong_reflect_equal and u+v==N:
            add(out,p+N-u-v,q*(N-u)*(N-v))
    return out

def norm(a,r=F(1),X=0):
    return sum(abs(q)*r**(p+u+v) for (p,u,v),q in a.items() if p>=X)

# 4-label cyclic enumeration independently from formula.
def ctype(p):
    seen=set();sizes=[]
    for j in range(len(p)):
        if j in seen:continue
        t=j;k=0
        while t not in seen:seen.add(t);k+=1;t=p[t]
        sizes.append(k)
    return sorted(sizes)
S4=list(permutations(range(4))); pairs=0
for pi in S4:
    if ctype(pi)!=[2,2]:continue
    hit=[s for s in S4 if ctype(s)==[4] and ctype(tuple(s[pi[i]] for i in range(4)))==[4]]
    req(len(hit)==2,'single component upper cyclic count');pairs+=2*len(hit);counts['4_label_relative_classes']+=1
req(F(pairs,24)==F(1,2),'single component class/color quotient');counts['4_label_exact_factor']+=1
for d in range(1,5):
    for s in range(4*d,4*d+11):
        q=s-4*d
        xs=[(a,b,c,q-a-b-c) for a in range(q+1) for b in range(q-a+1) for c in range(q-a-b+1)]
        req(len(xs)==comb(q+3,3),'actual ordered duration count')
        req(F(len(xs),2)==F((q+1)*(q+2)*(q+3),12),'raw component normalization')
        counts['raw_component_duration']+=1

# Distinct physical names/reference identities even at repeated clock.
# Model free components with upper/lower names and 4 reference labels each.
# Goodness prevents any common-reference overlap between components.
# At most 6 tags keeps all exact permutation enumerations bounded.
for clocks in ((5,5,5,5),(5,5,7,7,7),(4,5,4,5,6,6),(4,4,4,4,4,4)):
    n=len(clocks); weights=[F((-1)**i*(i+2),i+3) for i in range(n)]
    refs=[set(range(4*i,4*i+4)) for i in range(n)]
    for m in range(1,min(4,n)+1):
        prof=defaultdict(list)
        for t in product(range(n),repeat=m):
            good=sum(map(len,(refs[i] for i in t)))==len(set.union(*(refs[i] for i in t)))
            if good:prof[tuple(sorted(t))].append(t)
            elif len(set(t))<m:adverse['repeated_physical_component_forbidden']+=1
        req(len(prof)==comb(n,m),'all distinct-profile count')
        weighted=defaultdict(F); unordered=defaultdict(F)
        for P,T in prof.items():
            req(len(T)==factorial(m),'exact factorial even repeated clocks')
            s=sum(clocks[i] for i in P);w=F(1)
            for i in P:w*=weights[i]
            unordered[s]+=w
            for t in T:weighted[s]+=w/factorial(m)
            counts['distinct_profile_factorial']+=1
            clock_mult=Counter(clocks[i] for i in P)
            wrong=1
            for v in clock_mult.values():wrong*=factorial(v)
            if wrong!=factorial(m):adverse['divide_only_repeated_clock_factorials_wrong_for_ordered_sum']+=1
        req(dict(weighted)==dict(unordered),'weighted unordered quotient')
        counts['weighted_factorial']+=1
    # Raw exponential has repeat diagonals; must not claim exact finite no-repeat law.
    raw2=sum(weights)**2/2; good2=sum(weights[i]*weights[j] for i,j in combinations(range(n),2));
    req(raw2-good2==sum(w*w for w in weights)/2,'exact bad diagonal correction');
    req(raw2!=good2,'without physical bad-track bound exponential false');adverse['finite_exponential_repeat_diagonal_nonzero']+=1

# Distinct tag candidates can overlap one reference even if names differ.
refs=[{0,1,2,3},{4,5,6,7},{3,8,9,10},{11,12,13,14}]
for t in permutations(range(4),2):
    good=not refs[t[0]]&refs[t[1]]
    if set(t)=={0,2}:req(not good,'cross-component overlap');adverse['different_names_same_track_bad']+=1
    else:req(good,'disjoint reference');counts['different_names_disjoint_track']+=1

# Exact R*Texp identity and determinant seam preserved by full polynomial equality.
# p max chosen >= finite target clocks; all calculations rational.
for N,L in ((9,2),(11,3),(13,4),(15,5),(17,6)):
    M=2*N;R=rational_R(M);h={s:F(1,s) for s in range(1,M+1)}
    req(R==exp_clock(h,M),'exact R rational/log identity');counts['R_log_identity']+=1
    for zero_mass in (False,True):
        K={s:(F(s) if s<L else -F(L-1,2) if zero_mass and s<2*L else F(0)) for s in range(1,M+1)}
        short_h={s:K[s]/s**2 for s in K if K[s]}
        b={s:K[s]/s**2-h[s] for s in h if K[s]/s**2!=h[s]}
        T=exp_clock(b,M);short=exp_clock(short_h,M)
        net=mul(R,T,M);req(net==short,'coefficientwise completed spectator identity');counts['raw_exponential_identity']+=1
        req(paired_derivative(net,M)==[F(0)]+[K[s] for s in range(1,M+1)],'mixed derivative short kernel');counts['mixed_derivative']+=1
        if zero_mass:req(sum(K.values())==0,'zero clock mass');counts['zero_mass']+=1
        # All coefficients have p>=max(u,v); synthetic light factor respects
        # L(T,1)=L(1,T')=1, including odd shifts.
        req(all(p>=max(u,v) for p,u,v in net),'support');counts['clock_support']+=1
        light={(0,0,0):F(1)}
        for s,c in ((1,F(2,7)),(2,F(-3,11))):
            for i,j in product((0,1),repeat=2):add(light,(s,i*s,j*s),c*(-1)**(i+j))
        for p,a,b0 in ((N,N//2,(N+1)//2),(N,N//2,N//2),(N,N,0),(N-1,1,N-2),(N+1,0,0)):
            core={(p,a,b0):F(7,13)}
            old=mul(mul(core,light,M),net,M);new=mul(mul(core,light,M),short,M)
            req(old==new and tri(old,N)==tri(new,N),'exact direct/reflected shell before projection');counts['exact_determinant_triangular_seam']+=1
            if tri(old,N,True)!=tri(old,N):adverse['double_reflection_equal_shell_wrong']+=1
        # Weighted exponential norm inequality, exact rational r=1+1/L.
        r=1+F(1,L);A=sum(4*abs(c)*r**(3*s) for s,c in short_h.items())
        # Positive scalar exp upper bound for truncated series (each term's degree>=1).
        upper=sum(A**m/factorial(m) for m in range(M+1))
        req(norm(short,r)<=upper,'weighted exponential norm');counts['weighted_exponential_norm']+=1
        for X in (L,2*L,3*L,N):
            req(norm(short,X=X)*r**X<=norm(short,r),'high clock tail via weighted norm');counts['weighted_tail']+=1

req(all(adverse.values()),'adverse cases actually exercised')
print(json.dumps({'scope':'exact abstract component/clock/coefficient/triangular algebra only; physical joint-goodness and actual endpoint transfer are analytic antecedents','counts':dict(counts),'adverse':dict(adverse),'pass':True},sort_keys=True))
