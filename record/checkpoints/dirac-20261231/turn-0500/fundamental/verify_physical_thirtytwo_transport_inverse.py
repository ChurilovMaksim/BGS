"""Finite exact circle matching, whole-tower constants and angular matrix controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
import math
import json
import random


def run():
    rng=random.Random(631225)
    cases=pairs=cells=levels=checks=0
    for T in (3,4,5,7,9,13):
        for N in (T+3,2*T+1,4*T+3,7*T+1):
            for _ in range(9):
                den=160*T
                shift=rng.randrange(den)
                tooth=[(shift+160*j)%den for j in range(T)]
                x=[(tooth[rng.randrange(T)]+rng.choice([-80,-50,-16,-2,0,1,7,35,55,80]))%den for i in range(N)]
                def dist(a,b):return min((a-b)%den,(b-a)%den)
                # Half-open cyclic cells on both boundary signs.
                grp=[((v-shift+80)%den)//160 for v in x]
                cost=[dist(v,tooth[g]) for v,g in zip(x,grp)]
                free=set(range(N)); accepted=[]
                for l,i,j in sorted((dist(x[i],x[j]),i,j) for i in range(N) for j in range(i)):
                    if l>80: break
                    if i in free and j in free:
                        assert l<=cost[i]+cost[j]
                        accepted.append((l,i,j)); free-={i,j}
                assert 2*len(accepted)==N-len(free)
                assert sum(l for l,i,j in accepted)<=sum(cost)
                for g in range(T):
                    rem=[i for i in free if grp[i]==g]
                    assert len(rem)<=2
                    if len(rem)==2:
                        i,j=rem
                        assert dist(x[i],x[j])>80 and cost[i]+cost[j]>80
                    cells+=1
                assert (len(free)-T)*80<=sum(cost)
                cases+=1;pairs+=len(accepted)
    piup=F(22,7)
    for n in range(1,33):
        N=41**n
        t=5*N//41
        d=F(1,10**20) if n<=24 else F(6,10**12) if n<=29 else F(965,10**7)
        H=18*N//41-(N*d).__floor__()
        assert F(H,(N-1)//2)>F(877,1000)
        av=7*piup*N*N/(2*t*H)
        assert av<206
        bound=F(877,1000)/(206*d)**3
        assert bound>(9*10**52 if n<=24 else 4*10**26 if n<=29 else 10**5)
        levels+=1;checks+=3
    return dict(exact_matched_configuration_cases=cases,selected_pair_budget_checks=pairs,
                voronoi_cell_controls=cells,tower_levels=levels,exact_numerical_consequences=checks)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
