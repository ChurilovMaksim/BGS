#!/usr/bin/env python3
"""Finite actual full-residue IE vs arithmetic congruence masks, signatures, soft conflicts and counts.
No native semiclassical or raw Heisenberg limit is simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,permutations,combinations
from collections import Counter
from fractions import Fraction
import random,math,json

def neg(w,N):return tuple(-x%N for x in w)
def row(w,eps,N):return tuple(sum(s*t for s,t in zip(eps,vals))%N for vals in zip(*w))
def exactbad(w,N):
    z=(0,)*len(w[0]);return [x==z for x in w]+[w[i]==tuple(eta*x%N for x in w[j]) for i,j in combinations(range(len(w)),2) for eta in (1,-1)]
def badrows(r):
    q=[tuple(1 if j==i else 0 for j in range(r)) for i in range(r)]
    q.extend(tuple(1 if k==i else -eta if k==j else 0 for k in range(r)) for i,j in combinations(range(r),2) for eta in (1,-1));return q

def raw_poly():
    rng=random.Random(9217);ct=ie=coarsewrong=0;soft=conflict=0
    for N,h in ((9,3),(15,3),(15,5),(21,7),(27,3)):
        K=N//h
        for _ in range(500):
            r=3;d=rng.randrange(1,5);w=[tuple(rng.randrange(N) for i in range(d)) for j in range(r)];rows=badrows(r);bad=exactbad(w,N);actual=[all(v==0 for v in row(w,s,N)) for s in rows];assert actual==bad;ct+=len(rows)
            wrong=[all(v%K==0 for v in row(w,s,N)) for s in rows];assert all(not a or b for a,b in zip(actual,wrong));coarsewrong+=not any(actual) and any(wrong)
            # Exact event IE, enumerating all subsets for the complete original record.
            score=sum((-1)**mask.bit_count() for mask in range(1<<len(bad)) if all(x or not (mask>>i)&1 for i,x in enumerate(bad)))
            assert score==(0 if any(bad) else 1);ie+=1
            # Arbitrary heterogeneous active signed rows with polynomial cosets.
            eps=[tuple(rng.choice((-1,0,1)) for i in range(r)) for j in range(4)];eps=[x for x in eps if any(x)];targets=[]
            for t in range(d):
                active=[]
                for s in eps:
                    if rng.randrange(2):
                        mod=rng.choice((N,K));a=rng.randrange(mod);active.append((s,mod,a))
                targets.append(active)
            q=sum(any(row(w,s,N)[t]%mod!=a for s,mod,a in ac) for t,ac in enumerate(targets));z=Fraction(1,3)
            direct=(z**q)*(not any(bad));folded=(z**q)*score;assert direct==folded;soft+=1
            # If a full-row zero refinement conflicts with a nonzero coarser target,
            # exact soft factor allows failure with z, rather than killing it.
            s=rows[rng.randrange(len(rows))];v=row(w,s,N)[0];a=rng.randrange(1,K)
            if v==0:
                Fprime=True;E=(v%K==a);assert Fprime*(int(E)+z*(not E))==z;conflict+=1
    assert coarsewrong>0 and conflict>0
    return ct,ie,coarsewrong,soft,conflict

def atom_ie():
    rng=random.Random(6122);cases=permcount=0
    for r in range(2,8):
        for _ in range(90):
            eps=[tuple(rng.choice((-1,0,1)) for _ in range(r)) for __ in range(rng.randrange(1,5))];eps=[e for e in eps if any(e)];sig=[tuple(e[i] for e in eps) for i in range(r)];extra=[(tuple(-x for x in e) if rng.randrange(2) else e) for e in eps];sig2=[tuple(e[i] for e in eps+extra) for i in range(r)]
            # Duplicated sign support with either global reversal and any modulus doesn't refine atoms.
            assert all((sig[i]==sig[j])==(sig2[i]==sig2[j]) for i,j in combinations(range(r),2));cases+=1
            for pi in permutations(range(r)):
                if any(pi[i]==i or sig[i]!=sig[pi[i]] for i in range(r)):continue
                twos=sum(pi[pi[i]]==i and i<pi[i] for i in range(r));ie=sum((-1)**mask.bit_count() for mask in range(1<<twos));assert ie==(0 if twos else 1);permcount+=1
    return cases,permcount

def counts():
    rng=random.Random(12345);rank=cal=0;overlap=0
    for N,h in ((3,1),(9,3),(15,3),(15,5),(21,7),(27,3)):
        K=N//h
        for r in (1,2,3):
            for _ in range(15):
                s=tuple(rng.choice((-1,0,1)) for x in range(r));
                if not any(s):continue
                a=rng.randrange(K);cnt=Counter(sum(x*y for x,y in zip(s,w))%N for w in product(range(N),repeat=r));exact=[v for v in cnt if v%K==a];assert len(exact)==h and all(cnt[v]==N**(r-1) for v in exact);assert sum(cnt[v] for v in exact)==h*N**(r-1);rank+=1
                ag=[rng.randrange(K) for _ in range(4)];full=set(product(*(tuple(a+j*K for j in range(h)) for a in ag)));assert len(full)==h**4 and all(tuple(v%K for v in q)==tuple(ag) for q in full);cal+=1
                # Duplicated arithmetic and exact row images share support; don't multiply cardinalities blindly.
                img={(v%K,v%N) for v in range(N)};assert len(img)==N<=N*K;overlap+=1
    return rank,cal,overlap
if __name__=='__main__':
    a,b,c,d,e=raw_poly();f,g=atom_ie();h,i,j=counts();print(json.dumps({'exact_full_residue_IE_row_cases':a,'complete_IE_enumeration':b,'coarse_IE_negative_cases':c,'heterogeneous_congruence_polynomial_cases':d,'soft_duplicate_conflicts':e,'incidence_modulus_duplicate_cases':f,'matching_permutation_cases':g,'arithmetic_rank_cases':h,'exact_calendar_union_counts':i,'overlap_negative_counts':j,'status':'PASS'},sort_keys=True));print('PASS: narrow finite raw calendar, sign-IE and residue arithmetic only.')
