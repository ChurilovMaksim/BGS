#!/usr/bin/env python3
"""Exact finite colour-array partition and return-lag controls, not physical proof."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import gcd
import json
rng=Random(1701)

def check(x,label):
    if not x: raise ArithmeticError(label)

def selected(cols):
    for j in range(len(cols)):
        for jp in range(j+1,len(cols)):
            if cols[j]==cols[jp]:return j,jp
    raise ArithmeticError("pigeonhole impossible")

# Complete exact rational assignments, no division by actual word counts.
arrays=partitions=balanced=0
for k,M in ((1,2),(1,3),(2,2),(2,3),(3,2)):
    R=M**k+1
    # exhaustive complete partitions for small numbers, large single-word tests.
    if M**(k*R) <= 200_000:
        for _ in range(5):
            prob=[]
            for j in range(R):
                per=[]
                for i in range(k):
                    v=[rng.randrange(1,8) for _ in range(M)]; z=sum(v)
                    per.append([F(x,z) for x in v])
                prob.append(per)
            total=F()
            for arr in product(range(M),repeat=k*R):
                cols=[arr[j*k:(j+1)*k] for j in range(R)]
                J,Jp=selected(cols)
                check(all(cols[J][i]==cols[Jp][i] for i in range(k)),("same cell",k,M))
                w=F(1)
                for j in range(R):
                    for i in range(k):w*=prob[j][i][cols[j][i]]
                total+=w;arrays+=1
            check(total==1,("partition",k,M,total)); partitions+=1
    else:
        for _ in range(1000):
            cols=[tuple(rng.randrange(M) for i in range(k)) for j in range(R)]
            J,Jp=selected(cols);check(cols[J]==cols[Jp],("pigeonhole",k,M))
            arrays+=1
for kp in range(1,15):
    for km in range(1,15):
        g=gcd(kp,km)
        ci=[km//g]*kp+[kp//g]*km
        j,jp=3,7;D=251
        d=[c*(jp-j)*D for c in ci]
        check(sum(d[:kp])==sum(d[kp:]),("time balance",kp,km))
        balanced+=1
# Sequential exact colour partition algebra, leftover assigned to final.
for M in range(1,101):
    for _ in range(30):
        h=[F(rng.randrange(0,100),99) for _ in range(M)]
        r=F(1); g=[]
        for x in h:g.append(x*r);r*=1-x
        g[-1]+=r
        check(all(0<=x<=1 for x in g) and sum(g)==1,("sequential",M,h))
print(json.dumps({
 "status":"PASS","colour_array_choices_checked":arrays,
 "complete_probability_partitions":partitions,
 "balanced_lag_configurations":balanced,"sequential_exact_partitions":3000,
 "scope":"Exact finite colour partition, pigeonhole and balanced lags; not physical geometry, analytic packet bound, target capacity or complete cancellation."
},sort_keys=True,indent=2))
