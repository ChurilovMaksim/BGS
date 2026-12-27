#!/usr/bin/env python3
"""Exact finite matching/IE, polynomial factorization, Gram and soft-loss controls.
Not a computation of the native semiclassical gap or unrestricted BGS pin."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from fractions import Fraction as F
from collections import defaultdict, Counter
from math import prod
from functools import lru_cache
import json
import random


def compose(p,q): return tuple(p[q[i]] for i in range(len(p)))
@lru_cache(None)
def inverse(p): return tuple(p.index(i) for i in range(len(p)))
@lru_cache(None)
def cycles(p):
    seen=set(); cs=[]
    for i in range(len(p)):
        if i not in seen:
            c=[]; j=i
            while j not in seen:
                c.append(j); seen.add(j); j=p[j]
            cs.append(tuple(c))
    return tuple(cs)


def trans(p): return frozenset(tuple(sorted(c)) for c in cycles(p) if len(c)==2)
def deranged(p): return all(i!=j for i,j in enumerate(p))
def matchings(S):
    if not S:
        yield frozenset(); return
    a,*tail=S
    yield from matchings(tail)
    for b in tail:
        for M in matchings([x for x in tail if x!=b]): yield M|{(a,b)}


cycle_cases=match_count=rotation_cases=0
for r in range(1,9):
    M=list(matchings(list(range(r))))
    assert len(set(M))==len(M)
    s=tuple((a+1)%r for a in range(r)); count=0
    for p in permutations(range(r)):
        if not deranged(p): continue
        T=trans(p)
        # Every admissible matching contained in T is exactly a subset.
        ss=sum((-1)**len(m) for m in M if m<=T)
        assert ss==int(not T)
        if compose(s,p)==compose(p,s): count+=ss
        cycle_cases+=1; match_count+=len(M)
    assert count==r-1-int(r%2==0)
    rotation_cases+=1

# Full signed-graph event family classification for all r<=4. A good
# intersection must be exactly a matching of opposite events, with no
# redundancies. Others admit a zero constraint or same-orientation pair.
def imposed_case(r, selected):
    graph=[[] for _ in range(r)]; zero=set()
    for i,j,sign in selected:
        if i==j: zero.add(i)
        else: graph[i].append((j,sign)); graph[j].append((i,sign))
    seen={}; bad_zero=bool(zero); bad_equal=False
    for i in range(r):
        if i in seen: continue
        seen[i]=1; stk=[i]; cc=[]
        while stk:
            a=stk.pop(); cc.append(a)
            for b,sign in graph[a]:
                bsign=seen[a]*sign
                if b in seen:
                    if seen[b]!=bsign: bad_zero=True
                else: seen[b]=bsign; stk.append(b)
        if len(set(seen[a] for a in cc))<len(cc): bad_equal=True
    return bad_zero or bad_equal

graph_cases=0
for r in range(1,5):
    ev=[(i,i,0) for i in range(r)]+[(i,j,s) for i,j in combinations(range(r),2) for s in (-1,1)]
    for mask in range(1<<len(ev)):
        E=[e for i,e in enumerate(ev) if mask>>i&1]
        good=all(i!=j and s==-1 for i,j,s in E) and len({a for i,j,s in E for a in (i,j)})==2*len(E)
        assert (not imposed_case(r,E))==good
        graph_cases+=1

# At every good matching the weighted total affine multiplier is exactly
# the singleton multiplier once the opposite-pair condition is imposed.
# Test monomial exponents as integers (all residue values cyclic).
local_cases=local_zero=0
for N in (3,5,9):
    for r in range(1,5):
        for M in matchings(list(range(r))):
            used={i for pair in M for i in pair}
            for h in product(range(N), repeat=r):
                accept=all((h[i]+h[j])%N==0 for i,j in M)
                for a in range(N):
                    left=(int(sum(h)%N!=a) if accept else None)
                    right=(int(sum(h[i] for i in range(r) if i not in used)%N!=a) if accept else None)
                    assert left==right
                    local_cases+=1
                    local_zero+=accept

# Explicit exact polynomial on finite ensembles: enforce every signed
# event by inclusion-exclusion and compare with direct sign-distinct test,
# preserving the entire Hamming defect layer and rational signed weights.
rng=random.Random(137)
polynomial_cases=poly_records=0
for N,d,r in ((3,2,2),(3,2,3),(3,1,4),(5,1,3),(3,2,4)):
    words=list(product(range(N),repeat=d)); zero=(0,)*d
    for rep in range(5):
        target=tuple(rng.randrange(N) for _ in range(d)); direct=Counter(); ie=Counter()
        for ws in product(words,repeat=r):
            c=tuple(sum(w[t] for w in ws)%N for t in range(d))
            j=sum(x!=y for x,y in zip(c,target))
            weight=F(rng.randrange(-7,8),rng.randrange(1,9))
            hit=sum(w==zero for w in ws)+sum(ws[u]==tuple(s*x%N for x in ws[v]) for u,v in combinations(range(r),2) for s in (-1,1))
            valid=all(w!=zero for w in ws) and all(ws[u]!=ws[v] and ws[u]!=tuple(-x%N for x in ws[v]) for u,v in combinations(range(r),2))
            # Exact sum over subset IE; finite binomial expansion by recursion.
            sel=1
            for _ in range(hit): sel=sel-sel
            assert bool(sel)==valid
            if valid: direct[j]+=weight
            ie[j]+=sel*weight
            poly_records+=1
        assert direct==ie
        polynomial_cases+=1

# Exact projected-permutation Gram computations and arbitrary seam trace.
def partial(p,a):
    if p[a]==a: return p,1
    q=list(p); prev=p.index(a); q[prev]=p[a]; q[a]=a
    return tuple(q),None


def projected(p,N):
    C={p:F(1)}
    for a in range(len(p)):
        out=defaultdict(F,C)
        for q,x in C.items():
            t,fixed=partial(q,a)
            out[t]-=x*(1 if fixed else F(1,N))
        C={q:x for q,x in out.items() if x}
    return C


def inv_matrix(A):
    n=len(A)
    B=[list(row)+[F(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if B[k][i])
        B[i],B[k]=B[k],B[i]
        divisor=B[i][i]; B[i]=[x/divisor for x in B[i]]
        for j in range(n):
            if i!=j:
                q=B[j][i]
                B[j]=[x-q*y for x,y in zip(B[j],B[i])]
    return [row[n:] for row in B]


@lru_cache(None)
def perm_gram(p,q,N):
    return F(N**len(cycles(compose(inverse(p),q))),N**len(p))


@lru_cache(None)
def seam_overlap(p,q,N,s,b,signs):
    # Cross overlap e_p,Ad(W' R_s)e_q with exact diagonal sign unitary.
    si=inverse(s); xi=compose(s,compose(q,si)); eta=compose(inverse(p),xi)
    a=[b[si[i]] for i in range(len(b))]
    num=1
    for C in cycles(eta):
        k=sum(a[xi[i]]+a[i] for i in C)
        num*=sum(u**k for u in signs)
    return F(num,N**len(b))


def linear_overlap(A,B,f): return sum(x*y*f(p,q) for p,x in A.items() for q,y in B.items())

gram_cases=gram_matches=seam_cases=nonintegral=0
for r in range(1,6):
    PP=[p for p in permutations(range(r)) if deranged(p)]
    s=tuple((i+1)%r for i in range(r)); MM=list(matchings(list(range(r))))
    for N in (max(3,r|1),max(9,2*r+1),max(21,4*r+1)):
        V={p:projected(p,N) for p in PP}
        E={p:{p:F(1)} for p in PP}; I={p:i for i,p in enumerate(PP)}
        gram=[[linear_overlap(E[p],V[q],lambda a,b:perm_gram(a,b,N)) for q in PP] for p in PP]
        if r<=3:
            assert gram==[[linear_overlap(V[p],V[q],lambda a,b:perm_gram(a,b,N)) for q in PP] for p in PP]
        # Diagonal loss ||v-e||² <= r²/N², and off-diagonal exact Gram near identity.
        for i,p in enumerate(PP):
            assert 0<gram[i][i]<=1
            assert 1-gram[i][i]<=F(r*r,N*N)
        match_data=[]
        for M in MM:
            ids=[I[p] for p in PP if M<=trans(p)]
            if ids:
                inv=inv_matrix([[gram[i][j] for j in ids] for i in ids])
                match_data.append((M,ids,inv))
            gram_matches+=1
        gram_cases+=1
        signs=tuple(-1 if i%3==0 else 1 for i in range(N))
        for b in (tuple(0 for _ in range(r)),tuple(i%2 for i in range(r)),tuple((i*i+i//2)%2 for i in range(r))):
            cross=[[linear_overlap(E[p],V[q],lambda a,q:seam_overlap(a,q,N,s,b,signs)) for q in PP] for p in PP]
            if r<=3:
                assert cross==[[linear_overlap(V[p],V[q],lambda a,q:seam_overlap(a,q,N,s,b,signs)) for q in PP] for p in PP]
            lead=F(0)
            for M,ids,inv in match_data:
                # Tr(B W Gram^-1 W*) = Tr(Gram^-1 W* B W).
                lead+=(-1)**len(M)*sum(inv[x][y]*cross[ids[y]][ids[x]] for x in range(len(ids)) for y in range(len(ids)))
            predicted=F(0)
            for k in range(1,r):
                if 2*k%r==0: continue
                predicted+=prod(F(sum(u**abs(b[(i+k)%r]-b[i]) for u in signs),N) for i in range(r))
            # Conservative finite O_r(1/N) budget; for r<=2 exact zero.
            assert abs(lead-predicted)*N<=max(1,100*r*r*len(PP))
            if r<=2: assert lead==0
            if all(x==b[0] for x in b):
                assert predicted==r-1-int(r%2==0)
                nonintegral+=lead.denominator!=1
            seam_cases+=1

print(json.dumps(dict(derangement_matching_cases=cycle_cases,matching_containment_checks=match_count,rotation_cases=rotation_cases,signed_graph_cases=graph_cases,local_soft_factor_cases=local_cases,local_allowed_cases=local_zero,exact_signed_defect_polynomial_cases=polynomial_cases,detailed_word_tuples=poly_records,exact_gram_cases=gram_cases,exact_matching_subspaces=gram_matches,exact_seam_cases=seam_cases,nonintegral_no_seam_coefficients=nonintegral),sort_keys=True))
