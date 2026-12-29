"""Exact finite gap-sector, marked-chord counting, and nested-box controls.
All-order multidimensional tail integration is in the companion mathematical
source; these finite enumerations are not an asymptotic or native certificate.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import permutations, combinations
import json


def exponent(s, beta):
    return (s-1)*(1+beta*s/2)/(2*s-3)


def main():
    dimensions = (3, 5, 7)
    betas = set(map(Q, (1, 2, 4))) | {Q(1,2),Q(1,3),Q(1,8),Q(1,15),Q(1,24),Q(1,35),Q(1,100)}
    cases = coordinates = ties = 0
    for N in dimensions:
        for beta in betas:
            crit = min(exponent(s,beta) for s in range(2,N+1))
            sizes = {s for s in range(2,N+1) if exponent(s,beta)==crit}
            assert 2 not in sizes and len(sizes) in (1,2)
            if beta==2:
                assert crit==Q(8,3) and sizes=={3}
            for s in range(2,N):
                assert exponent(s+1,beta)-exponent(s,beta)==(beta*s*(s-2)-1)/((2*s-3)*(2*s-1))
            # Compute block degrees from the labels and path edges directly;
            # do not substitute the theoretical degree formula.
            allpairs=list(combinations(range(N),2))
            for order in permutations(range(N-1)):
                rank={g:j+1 for j,g in enumerate(order)}
                appears={p:max(rank[i] for i in range(*p)) for p in allpairs}
                components=[{p for p in allpairs if appears[p]<=j} for j in range(1,N)]
                for marked in allpairs:
                    zero=[]
                    for j,covered in enumerate(components,1):
                        h=sum(a in marked or b in marked for a,b in covered)
                        V=Q(j)+beta*len(covered)
                        assert V>=crit*h
                        if V==crit*h:
                            labels={u for pair in covered for u in pair}
                            assert set(marked)<=labels and len(labels)==j+1 and j+1 in sizes
                            assert len(covered)==j*(j+1)//2
                            zero.append(j)
                        coordinates+=1
                    assert len(zero)<=len(sizes)
                    ties+=len(zero)==2
                    cases+=1
    assert ties>0
    # Lower boxes are disjoint by (j,i+j); the feasible boundary band has a
    # number of cells growing linearly in the binary log threshold.
    boxes=0
    for s in range(3,10):
        beta=Q(1,s*(s-2));h=2*s-3;H=2*s-1;crit=exponent(s,beta)
        assert crit==exponent(s+1,beta)
        for L in (200, 347, 1000, 2130):
            found=set()
            for j in range(2,L//(2*H)+1):
                i=(L-H*j+h-1)//h
                assert L<=h*i+H*j<L+h
                assert i>=2
                D=(s-1)*(1+beta*s/2);d=s*(1+beta*(s+1)/2)
                assert D*i+d*j==crit*(h*i+H*j)
                found.add((j,i+j))
            assert len(found)==L//(2*H)-1
            boxes+=len(found)
    print(json.dumps(dict(status='passed',dimensions=dimensions,distinct_beta=len(betas),
                          full_sector_mark_cases=cases,coordinates=coordinates,
                          doubly_critical_sector_mark_cases=ties,nested_boxes=boxes)))


if __name__=='__main__':
    main()
