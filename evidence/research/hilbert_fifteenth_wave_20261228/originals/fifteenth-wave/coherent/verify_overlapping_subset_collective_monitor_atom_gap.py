#!/usr/bin/env python3
"""Finite exact subset-group word, commutator, atom and matching controls.
No claim to numerically verify a native asymptotic norm gap or BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from collections import defaultdict
from math import factorial, prod
import random, json
rng=random.Random(492)

# Exact monomial unitary algebra: e_i maps to exp(2pi i a_i/M)e_{p_i}.
def mul(A,B,M):
    p,a=A; q,b=B
    return tuple(p[q[i]] for i in range(len(p))),tuple((b[i]+a[q[i]])%M for i in range(len(p)))
def inv(A,M):
    p,a=A; q=tuple(p.index(i) for i in range(len(p)))
    return q,tuple(-a[q[i]]%M for i in range(len(p)))
def comm(A,B,M): return mul(mul(mul(A,B,M),inv(A,M),M),inv(B,M),M)
def ident(n): return tuple(range(n)),(0,)*n
def random_mono(n,M):
    p=list(range(n)); rng.shuffle(p)
    return tuple(p),tuple(rng.randrange(M) for _ in p)

comm_cases=conj_cases=0
for n in range(2,31):
    for M in (3,5,9,16,41):
        for t in range(8):
            lamb=[rng.randrange(M) for _ in range(n-1)]; lamb.append(-sum(lamb)%M)
            d=[0]*n
            for i in range(1,n): d[i]=(d[i-1]+lamb[i])%M
            C=(tuple((i+1)%n for i in range(n)),(0,)*n); D=(tuple(range(n)),tuple(d))
            target=(tuple(range(n)),tuple(lamb))
            assert comm(D,C,M)==target
            assert all((d[i]-d[i-1])%M==lamb[i] for i in range(n))
            B=random_mono(n,M)
            conj=lambda A:mul(mul(B,A,M),inv(B,M),M)
            assert comm(conj(D),conj(C),M)==conj(target)
            comm_cases+=1; conj_cases+=1

# Coordinatewise exact subset commutator and set-difference word.
subset_group_cases=0
for r in range(1,7):
    n=3; mod=9; I=ident(n)
    for S in range(1<<r):
        for T in range(1<<r):
            Y=random_mono(n,mod); Z=random_mono(n,mod)
            for i in range(r):
                y=Y if (S>>i&1) else I; z=Z if (T>>i&1) else I
                assert comm(y,z,mod)==(comm(Y,Z,mod) if ((S&T)>>i&1) else I)
                u=Y if (S>>i&1) else I
                v=inv(Y,mod) if ((S&T)>>i&1) else I
                assert mul(u,v,mod)==(Y if ((S&~T)>>i&1) else I)
                subset_group_cases+=1


def atoms(r,fam):
    D=defaultdict(list)
    for i in range(r): D[tuple(S>>i&1 for S in fam)].append(i)
    return tuple(tuple(v) for v in D.values())
def perm_cycles(p):
    seen=set(); cs=[]
    for i in range(len(p)):
        if i not in seen:
            j=i; c=[]
            while j not in seen: seen.add(j); c.append(j); j=p[j]
            cs.append(tuple(c))
    return cs

def derangements_count(n): return sum(all(i!=a for i,a in enumerate(p)) for p in permutations(range(n)))
def trans(p): return {tuple(sorted(c)) for c in perm_cycles(p) if len(c)==2}
def matchings(S):
    if not S: yield (); return
    a,*tail=S
    yield from matchings(tail)
    for b in tail:
        for T in matchings([x for x in tail if x!=b]): yield ((a,b),)+T

def preserved(p,S): return all((S>>i&1)==(S>>p[i]&1) for i in range(len(p)))
def partition_preserved(p,A): return all(set(p[i] for i in block)==set(block) for block in A)
def blockmask(A): return sum(1<<i for i in A)

def families(r):
    full=(1<<r)-1
    if r<=4:
        for flag in range(1,1<<full):
            f=tuple(S for S in range(1,full+1) if flag>>(S-1)&1)
            u=0
            for S in f: u|=S
            if u==full: yield f
    else:
        for _ in range(80):
            f=tuple(sorted(set(rng.randrange(1,full+1) for _ in range(rng.randrange(1,min(11,full+1))))))
            u=0
            for S in f: u|=S
            if u!=full: f=tuple(sorted(set(f+(full,))))
            yield f

family_count=atom_word_cases=perm_cases=refinement_cases=matching_ie_cases=rotation_cases=singleton_families=0
for r in range(1,8):
    P=list(permutations(range(r))); DP=[p for p in P if all(i!=p[i] for i in range(r))]
    MM=list(matchings(list(range(r))))
    # Full all-family coverage+word construction at r<=4; use a random
    # subfamily of the exhaustive families for more expensive matching controls.
    for ix,fam in enumerate(families(r)):
        A=atoms(r,fam); family_count+=1
        singleton_families+=any(len(B)==1 for B in A)
        for block in A:
            target=blockmask(block)
            start=next(S for S in fam if target&S==target)
            cur=start; length=1
            for S in fam:
                if cur==target: break
                if target&S==target: cur&=S; length=2*length+2
                else: assert target&S==0; cur&=~S; length=3*length+2
            assert cur==target and length<=5**len(fam)
            atom_word_cases+=1
        got=0
        for p in DP:
            h=all(preserved(p,S) for S in fam)
            assert h==partition_preserved(p,A)
            got+=h; perm_cases+=1
        assert got==prod(derangements_count(len(B)) for B in A)
        if r<=3 or (r==4 and ix%83==0) or (r>=5 and ix<5):
            for p in DP:
                keep=partition_preserved(p,A); count=0
                for M in MM:
                    fam2=fam+tuple((1<<i)|(1<<j) for i,j in M)
                    refined=partition_preserved(p,atoms(r,fam2))
                    expect=keep and set(M)<=trans(p)
                    assert refined==expect
                    count+=((-1)**len(M))*int(refined)
                    refinement_cases+=1
                assert count==int(keep and not trans(p))
                matching_ie_cases+=1
            s=tuple((i+1)%r for i in range(r)); lead=0
            for p in DP:
                if all(s[p[i]]==p[s[i]] for i in range(r)) and partition_preserved(p,A) and not trans(p): lead+=1
            target=sum(2*k%r!=0 and partition_preserved(tuple((i+k)%r for i in range(r)),A) for k in range(1,r))
            assert lead==target
            rotation_cases+=1

# Exact affine success/soft defect with conflicting duplicate pair rows.
soft_cases=conflicts=image_cases=0
for r in range(2,5):
    full=(1<<r)-1
    for N in (3,9):
        for rep in range(22):
            fam=tuple(sorted(set([full]+[rng.randrange(1,full+1) for _ in range(r)])))
            M=rng.choice(list(matchings(list(range(r)))))
            rows=tuple((1<<i)|(1<<j) for i,j in M)
            target={S:rng.randrange(N) for S in fam}
            contradict=any(S in target and target[S]!=0 for S in rows)
            conflicts+=contradict
            image=set()
            for h in product(range(N),repeat=r):
                val=lambda S:sum(h[i] for i in range(r) if S>>i&1)%N
                values=tuple(val(S) for S in fam); image.add(values)
                pair=all(val(S)==0 for S in rows)
                original=all(val(S)==target[S] for S in fam)
                hard_aug=pair and original
                if contradict: assert not hard_aug
                else:
                    targets=dict(target); targets.update({S:0 for S in rows})
                    assert hard_aug==all(val(S)==a for S,a in targets.items())
                # Local multiplier exponent; excluded pair records have no score.
                expected=(int(not original) if pair else None)
                assert expected==(0 if hard_aug else 1 if pair else None)
                soft_cases+=1
            assert N<=len(image)<=N**len(fam)
            image_cases+=1
print(json.dumps(dict(exact_commutator_cases=comm_cases,conjugated_commutator_cases=conj_cases,subset_group_slot_cases=subset_group_cases,covering_families=family_count,atom_word_cases=atom_word_cases,atom_invariant_derangement_cases=perm_cases,singleton_families=singleton_families,matching_refinement_cases=refinement_cases,matching_ie_cases=matching_ie_cases,rotation_cases=rotation_cases,soft_offset_cases=soft_cases,conflicting_pair_row_cases=conflicts,exact_image_cases=image_cases),sort_keys=True))
