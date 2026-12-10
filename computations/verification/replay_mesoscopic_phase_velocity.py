#!/usr/bin/env python3
"""Exact finite controls: positive arc compression and localized periodic currents."""
from fractions import Fraction as Q
import json
import random

def need(ok):
    if not ok:
        raise ArithmeticError("phase velocity current replay failed")

def tr_cov_test():
    rng=random.Random(437)
    strict=0
    for _ in range(160):
        n=5
        a=[[Q(0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i,n):
                a[i][j]=a[j][i]=Q(rng.randrange(-17,18),7)
        x=[Q(rng.randrange(8),9) for _ in range(n)]
        diag=[sum(z*z for z in row) for row in a]
        signed=sum(x[i]*a[i][i] for i in range(n))
        budget=sum(x)*sum(x[i]*diag[i] for i in range(n))
        need(signed*signed<=budget)
        strict+=signed*signed<budget
    return {"exact_weighted_compression_checks":160,"strict":strict}

def overlap(a,b,c,d):
    return max(0,min(b,d)-max(a,c))

def clipped_current():
    rng=random.Random(438)
    boundaries=0
    for _ in range(120):
        n=11
        left=Q(rng.randrange(-13,15),7)
        right=left+Q(rng.randrange(12,48),9)
        k=Q(rng.randrange(3,10),17)
        angles=[Q(rng.randrange(-77,78),7) for _ in range(n)]
        vel=[Q(rng.randrange(-18,20),9) for _ in range(n)]
        actual=Q(0)
        interior=Q(0)
        boundary=Q(0)
        for t,v in zip(angles,vel):
            for m in range(-4,5):
                x=t+m*n
                d=overlap(left,right,x-k,x+k)
                actual+=v*d
                if left+k<=x<=right-k:
                    need(d==2*k)
                    interior+=v*2*k
                elif d>0:
                    boundaries+=1
                    boundary+=abs(v)*2*k
                    need(min(abs(x-left),abs(x-right))<=k)
        need(abs(actual-interior)<=boundary)
    return {"exact_localized_origin_bound_checks":120,"boundary_terms":boundaries}

if __name__=="__main__":
    print(json.dumps({**tr_cov_test(),**clipped_current(),
                      "scope":"rational finite compression and periodic geometry only"},indent=2))
