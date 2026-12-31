"""Finite exact parity/greedy tests, including adversarial displaced labels."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import random
import json

def run():
    rng=random.Random(632787)
    cases=edges=labelcount=thresholdchecks=cohort=0
    for T in (2,3,4,5,7,9,13):
        for ib in range(13):
            for _ in range(10):
                den=160*T
                ms=[2*rng.randint(0,4) for j in range(T)]
                ms[rng.randrange(T)]+=1
                N=sum(ms)
                tooth=[160*j for j in range(T)]
                assignment=[j for j in range(T) for _ in range(ms[j])]
                x=[(tooth[j]+rng.choice((-32,-4,0,1,7,22,32)))%den for j in assignment]
                for i in rng.sample(range(N),min(N,ib)):
                    x[i]=(x[i]+rng.choice((-130,-80,-43,-40,40,43,80,130)))%den
                def dist(a,b):return min((a-b)%den,(b-a)%den)
                cost=[dist(v,tooth[g]) for v,g in zip(x,assignment)]
                bad={i for i in range(N) if cost[i]>=40}
                free=set(range(N)); accepted=[]; bg=0
                for l,i,j in sorted((dist(x[i],x[j]),i,j) for i in range(N) for j in range(i)):
                    if l>80:break
                    if i in free and j in free:
                        assert l<=cost[i]+cost[j]
                        if i not in bad and j not in bad:assert assignment[i]==assignment[j]
                        if (i in bad)!=(j in bad):bg+=1
                        accepted.append((l,i,j));free-={i,j}
                assert len(free)<=1+len(bad)+bg+len(bad&free)<=1+2*len(bad)
                assert len(free)//2<=len(bad)
                assert sum(l for l,i,j in accepted)<=sum(cost)
                assert len(bad)*40<=sum(cost)
                if not bad: assert len(free)==1
                cases+=1;edges+=len(accepted);labelcount+=N;thresholdchecks+=4
    for n in range(1,33):
        N=41**n;r=(N-1)//2;T=5*N//41
        d=F(1,10**20) if n<=24 else F(6,10**12) if n<=29 else F(965,10**7)
        H=r-int(4*N*d)
        factor=7*F(22,7)*N*N/(2*T)
        assert F(H,r)>F(999,1000) and (factor+8*N)/r<202 and factor/H<186
        lb=F(999,1000)/(186*d)**3
        assert lb>(15*10**52 if n<=24 else 7*10**26 if n<=29 else 17*10**4)
        if n<=24: assert 4*10**80>8*N*T
        cohort+=1
    assert (7*41**2)**3*6*10**227<10**240
    assert 20*(7*41**2)**2<52630**2
    return dict(parity_transport_cases=cases,selected_pairs=edges,labels=labelcount,
                adverse_threshold_checks=thresholdchecks,literal_levels=cohort)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
