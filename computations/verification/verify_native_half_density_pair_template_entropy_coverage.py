#!/usr/bin/env python3
"""Finite constituent probability/coverage controls, including exact affine
−I shift partition of all pairs. Toy positive masses, no native pressure or
unweighted phase cancellation simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import random,json,math

def controls():
    rng=random.Random(582);nprob=nshift=nent=0
    for n in range(2,31):
        for _ in range(50):
            wx=[rng.randrange(1,10) for i in range(n)];wy=[rng.randrange(1,10) for i in range(n)];px=[Q(a,sum(wx)) for a in wx];py=[Q(a,sum(wy)) for a in wy]
            cap=Q(rng.randrange(1,5),n);bad={i for i in range(n) if py[i]>cap};badmass=sum(py[i] for i in bad)
            ntemp=rng.randrange(1,8);r=rng.randrange(1,min(5,n)+1)
            union=[set() for i in range(n)]
            for k in range(ntemp):
                for i in range(n):union[i].update(rng.sample(range(n),r))
            score=sum(px[i]*sum(py[j] for j in union[i]) for i in range(n));assert score<=badmass+ntemp*r*cap;nprob+=1
            # Same estimate for arbitrary difference library (one target per x,a).
            A=rng.sample(range(n),rng.randrange(n+1));z=sum(px[i]*py[(i+a)%n] for i,a in product(range(n),A));assert z<=badmass+len(A)*cap;nprob+=1
            # B=-I sum fibers partition every pair exactly, including composite modulus.
            fibers=[sum(px[x]*py[(v-x)%n] for x in range(n)) for v in range(n)];assert sum(fibers)==1;nshift+=1
    for m in range(2,61):
        K=2+rng.randrange(15)
        for eta in (.02,.05,.1,.2):
            s=sum(math.comb(m,k)*K**k for k in range(int(eta*m)+1));h=-eta*math.log(eta)-(1-eta)*math.log(1-eta)
            assert math.log(s)<=math.log(m+1)+m*(h+eta*math.log(K))+1e-10;nent+=1
    return {'exact_probability_coverage_cases':nprob,'exact_sum_fiber_partitions':nshift,'entropy_count_cases':nent,'status':'PASS'}
if __name__=='__main__':print(json.dumps(controls(),sort_keys=True))
