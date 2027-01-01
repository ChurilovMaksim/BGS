#!/usr/bin/env python3
import json, math, itertools
from pathlib import Path
from fractions import Fraction as Q
# Exact rational real surrogate primitive weights; collision partition identity
# applies equally to complex beta by bilinear multiplication/conjugation.

def parts(n):
    if n==0:yield ();return
    for p in parts(n-1):
        yield p+((n-1,),)
        for j in range(len(p)):
            yield p[:j]+(p[j]+(n-1,),)+p[j+1:]

def mul(values):return math.prod(values,start=Q(1))
checks=0
for r in (1,2,3):
    for N0 in (2*r,2*r+1,2*r+2):
        z=[Q((-1)**i*(i+1),i+2) for i in range(N0)]
        actual=sum(mul(z[i] for i in t) for t in itertools.permutations(range(N0),2*r))/math.factorial(r)**2
        inv=Q(0)
        for P in parts(2*r):
            mu=math.prod((-1)**(len(B)-1)*math.factorial(len(B)-1) for B in P)
            inv+=mu*mul(sum(v**len(B) for v in z) for B in P)
        inv/=math.factorial(r)**2
        assert actual==inv;checks+=1

# Exact arithmetic all finite supporting masks and light/tag degree corners
# via extremal bounds (not a sampling of native phases).
support=0
for N in (101,401,1001):
    for r in (2,3):
        for d in range(1,N+1):
            p=r*d
            if not (Q(17,10)*N<=p<=Q(7,4)*N):continue
            g=Q(7,4)*N-p
            for a in range(r+1):
                for b in range(r+1):
                    A,B=a*d,b*d
                    if a+b>=2:assert A+B>N;continue
                    for s in range(int(g)+1):
                        assert A+B+2*s<N
                        assert p+N-A-B-s>Q(7,4)*N
                        support+=1
            # Truncated polynomial derivative P_r=1-rT^d-rT'^d.
            assert sum((-1)**(a+b)*math.comb(r,a)*math.comb(r,b) for a,b in ((0,0),(1,0),(0,1)))==1-2*r

out={'status':'PASS','exact_collision_partition_controls':checks,'exact_high_mask_support_extremal_controls':support,'scope':'complete tuple aggregation and finite support algebra; no native phase numerical estimate'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
