#!/usr/bin/env python3
"""Finite exact signed incidence, augmented IE, global reversals and
staggered row schedules. No verification of the native asymptotic gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
from collections import defaultdict, Counter
from functools import lru_cache
from math import prod
import random,json
rng=random.Random(822)

def neg(row): return tuple(-a for a in row)
def canon(row): return row if next(a for a in row if a)!=-1 else neg(row)
def unit(r,i): return tuple(int(k==i) for k in range(r))
def pairrow(r,i,j,eta): return tuple(int(k==i)-eta*int(k==j) for k in range(r))
def supports(fam):
    out=set()
    for row in fam:
        for s in (-1,1):
            S=sum((1<<i) for i,a in enumerate(row) if a==s)
            if S: out.add(S)
    return sorted(out)
def signed_atoms(r,fam):
    d=defaultdict(list)
    for i in range(r): d[tuple(row[i] for row in fam)].append(i)
    return tuple(tuple(x) for x in d.values())
def support_atoms(r,S):
    d=defaultdict(list)
    for i in range(r): d[tuple(s>>i&1 for s in S)].append(i)
    return tuple(tuple(x) for x in d.values())
def preserves(p,A): return all(set(p[i] for i in B)==set(B) for B in A)
def preserve_rows(p,fam): return all(all(row[i]==row[p[i]] for i in range(len(p))) for row in fam)
def covered(fam,r): return all(any(row[i] for row in fam) for i in range(r))
def der(p): return all(i!=j for i,j in enumerate(p))
@lru_cache(None)
def count_derangements(n): return sum(der(p) for p in permutations(range(n)))
def cycles(p):
    seen=set(); cs=[]
    for i in range(len(p)):
        if i not in seen:
            j=i; c=[]
            while j not in seen: seen.add(j); c.append(j); j=p[j]
            cs.append(tuple(c))
    return cs
def trans(p): return {tuple(sorted(c)) for c in cycles(p) if len(c)==2}
def matchings(S):
    if not S: yield (); return
    a,*tail=S
    yield from matchings(tail)
    for b in tail:
        for T in matchings([x for x in tail if x!=b]): yield ((a,b),)+T


def row_families(r):
    RR=sorted({canon(row) for row in product((-1,0,1),repeat=r) if any(row)})
    assert len(RR)==(3**r-1)//2
    if r<=3:
        for mask in range(1,1<<len(RR)):
            fam=tuple(row for i,row in enumerate(RR) if mask>>i&1)
            if covered(fam,r): yield fam
    else:
        for _ in range(200):
            f=tuple(sorted(set(rng.sample(RR,rng.randrange(1,min(10,len(RR))+1)))))
            if not covered(f,r): f=tuple(sorted(set(f+((1,)*r,))))
            yield f

family_count=atom_cases=permutation_cases=matching_refinement_cases=matching_ie_cases=rotation_cases=singleton_families=0
for r in range(1,7):
    DP=[p for p in permutations(range(r)) if der(p)]
    MM=list(matchings(list(range(r))))
    for ix,fam in enumerate(row_families(r)):
        A=signed_atoms(r,fam); S=supports(fam)
        assert A==support_atoms(r,S)
        assert A==signed_atoms(r,tuple(neg(row) for row in fam))
        family_count+=1; atom_cases+=len(A); singleton_families+=any(len(B)==1 for B in A)
        cnt=0
        for p in DP:
            good=preserves(p,A)
            assert good==preserve_rows(p,fam)
            cnt+=good; permutation_cases+=1
        assert cnt==prod(count_derangements(len(B)) for B in A)
        if r<=2 or (r==3 and ix%47==0) or (r>=4 and ix<15):
            for p in DP:
                keep=preserves(p,A); ie=0
                for M in MM:
                    fam2=fam+tuple(pairrow(r,i,j,-1) for i,j in M)
                    refined=preserves(p,signed_atoms(r,fam2))
                    assert refined==(keep and set(M)<=trans(p))
                    ie+=(-1)**len(M)*int(refined)
                    matching_refinement_cases+=1
                assert ie==int(keep and not trans(p))
                matching_ie_cases+=1
            sigma=tuple((i+1)%r for i in range(r))
            exact=sum(all(sigma[p[i]]==p[sigma[i]] for i in range(r)) and preserves(p,A) and not trans(p) for p in DP)
            rotation=sum(2*k%r!=0 and preserve_rows(tuple((i+k)%r for i in range(r)),fam) for k in range(1,r))
            assert exact==rotation
            rotation_cases+=1

# Every bad IE intersection creates singleton signed atom after augmentation,
# independent of original rows: zero event, same-orientation event, or two
# distinct opposite events sharing a vertex. The remaining set is a matching.
IE_cases=bad_cases=good_cases=0
for r in range(1,5):
    events=[(i,i,0) for i in range(r)]+[(i,j,s) for i,j in combinations(range(r),2) for s in (-1,1)]
    for mask in range(1<<len(events)):
        ev=[e for i,e in enumerate(events) if mask>>i&1]
        good=all(i!=j and eta==-1 for i,j,eta in ev) and len({a for i,j,eta in ev for a in (i,j)})==2*len(ev)
        new=tuple(unit(r,i) if i==j else pairrow(r,i,j,eta) for i,j,eta in ev)
        # Add full row to guarantee coverage but not alter any membership distinctions.
        A=signed_atoms(r,((1,)*r,)+new)
        assert good or any(len(B)==1 for B in A)
        if good:
            expected=tuple(sorted(tuple(sorted((i,j))) for i,j,eta in ev))
            actual=tuple(sorted(B for B in A if len(B)==2 and B in expected))
            assert actual==expected
            good_cases+=1
        else: bad_cases+=1
        IE_cases+=1

# Exact physical modular relation inversion global row reversal, including
# odd composite N, and pair/zero encoding in all residues.
reversal_cases=pair_encoding_cases=0
for N in (3,5,9,15):
 for r in range(1,5):
  RR=[row for row in product((-1,0,1),repeat=r) if any(row)]
  for rep in range(50):
    row=rng.choice(RR); h=tuple(rng.randrange(N) for _ in row); a=rng.randrange(N)
    val=lambda row:sum(x*y for x,y in zip(row,h))%N
    assert (val(row)==a)==(val(neg(row))==(-a)%N)
    for i in range(r):
        assert (h[i]==0)==(val(unit(r,i))==0)
        for j in range(i+1,r):
            for eta in (-1,1): assert (h[i]==eta*h[j]%N)==(val(pairrow(r,i,j,eta))==0)
        pair_encoding_cases+=1
    reversal_cases+=1

# Witness row global flips and exact augmented-column failure multipliers.
soft_cases=conflicting_duplicates=staggered_cases=0
for N in (3,9):
 for r in range(2,5):
  for rep in range(50):
    RR=sorted({canon(row) for row in product((-1,0,1),repeat=r) if any(row)})
    fam=tuple(sorted(set([tuple(1 for _ in range(r))]+rng.sample(RR,r))))
    L=3*len(fam)+2; acts=[[] for _ in range(L)]
    order=list(fam); rng.shuffle(order)
    for i,row in enumerate(order):
        for t in range(3*i,3*i+3):
            a=rng.randrange(N)
            acts[t].append((neg(row),-a%N) if rng.randrange(2) else (row,a))
    for row in fam:
        assert any(all(any(canon(v)==row for v,a in acts[j+k]) for k in range(3)) for j in range(L-2))
    M=rng.choice(list(matchings(list(range(r)))))
    extra=tuple(pairrow(r,i,j,-1) for i,j in M)
    for active in acts:
        h=tuple(rng.randrange(N) for _ in range(r)); val=lambda row:sum(x*y for x,y in zip(row,h))%N
        original=all(val(row)==a for row,a in active); allowed=all(val(row)==0 for row in extra)
        hard=original and allowed
        targets={canon(row):a if canon(row)==row else -a%N for row,a in active}
        conflict=any(row in targets and targets[row] for row in extra)
        if conflict:
            assert not hard; conflicting_duplicates+=1
        else:
            targets.update({row:0 for row in extra})
            assert hard==all(val(row)==a for row,a in targets.items())
        assert (int(not original) if allowed else None)==(0 if hard else 1 if allowed else None)
        soft_cases+=1
    staggered_cases+=1
print(json.dumps(dict(signed_family_cases=family_count,signed_atom_cases=atom_cases,sign_singleton_families=singleton_families,signed_atom_permutation_cases=permutation_cases,matching_refinement_cases=matching_refinement_cases,matching_ie_cases=matching_ie_cases,eligible_rotation_cases=rotation_cases,full_ie_event_cases=IE_cases,bad_singleton_cases=bad_cases,good_opposite_matching_cases=good_cases,global_reversal_cases=reversal_cases,pair_encoding_cases=pair_encoding_cases,soft_offset_cases=soft_cases,conflicting_duplicate_cases=conflicting_duplicates,staggered_signed_schedule_cases=staggered_cases),sort_keys=True))
