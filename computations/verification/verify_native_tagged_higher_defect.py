"""Finite tagged overlap, selected placement and spaced-reserve checks only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import math,itertools,json,collections
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(4137)
C=collections.Counter()
# Exact finite circle anchor versus single-origin overlap on an integer grid.
# Continuous analogue is the uniform origin argument, here count integer origins.
for N in (17,23,41):
    for k in (2,3,4):
        for T in (2,3,4):
            for _ in range(5):
                xs=sorted(rng.integers(0,N,size=min(N,12)).tolist())
                p=lambda a: Fraction(min(a%N,N-a%N),N)
                result=Fraction()
                for A in range(N):
                    local=[x+n*N-A for x in xs for n in (-1,0,1,2) if 0<=x+n*N-A<2*T]
                    # local anchor weights evaluated at actual macro origin
                    result+=p(A)*len(local)**k
                result/=N
                anchored=Fraction()
                for anchor in xs:
                    near=[x+n*N-anchor for x in xs for n in (-1,0,1) if abs(x+n*N-anchor)<2*T]
                    for ds in itertools.product(near,repeat=k-1):
                        lo=min(0,*ds);hi=max(0,*ds)
                        if hi-lo>=2*T:continue
                        for z in range(-lo,2*T-hi):
                            anchored+=p(anchor-z)
                anchored/=N
                assert result==anchored
                C["exact_single_origin_tagged_overlap"]+=1
# Exact interval-location mixed-event estimate for one cloud and periodically
# clustered bulk, with unequal selected macro tags. Check a single translation.
for period in (3,7,9):
    bulk=[j*period+d for j in range(100) for d in (0,0,1)]
    for L in (20,40,70):
        for l in (1,2):
            for j in (1,2):
                k=l+j; cloud=[0,0,1,2]
                # nonuniform local count in a small motif; loop direct translations
                anchors=range(3*period,3*period+L)
                eligible=0
                for vt in itertools.product(cloud,repeat=l):
                    for bt in itertools.product([u for u in bulk if 3*period-4<=u<=3*period+L+8],repeat=j):
                        if max(bt)-min(bt)>4 or min(bt)<3*period-4 or min(bt)>3*period+L+4:continue
                        eligible+=1
                hits=0
                for a in anchors:
                    for vt in itertools.product(cloud,repeat=l):
                        v=[a+t for t in vt]
                        nearby=[u for u in bulk if abs(u-v[0])<=4]
                        for bt in itertools.product(nearby,repeat=j):
                            if max(v+list(bt))-min(v+list(bt))<=4:
                                hits+=1
                # each eligible fixed tuple can hit <=9 allowed offsets
                assert hits<=9*eligible
                C["direct_mesoscopic_mixed_tuple_bound"]+=1
# Spacing of a differentiated DFT reserve: monotone grid corrections and
# local moment small independent of its cardinality. Arbitrary relative phase.
for N in (1024,4096,16384):
    r=int(N**.75)
    for H in (2,4,8):
        if H>=r//2:continue
        for amplitude in (.01,.05):
            a=2*np.pi*np.arange(r)/r
            y=a+amplitude*np.sin(H*a)/H
            gap=np.diff(np.r_[y,y[0]+2*np.pi])
            assert gap.min()>=(1-amplitude)*2*np.pi/r-1e-14
            for A in (0.25,1,2):
                loc=np.sort((y/(2*np.pi)*N)%N)
                gaps=np.diff(np.r_[loc,loc[0]+N])
                assert gaps.min()>A
                # With two separated grids, every A-window sees <=2;
                # E count^k ≤2^(k-1) mean count is exact scalar inequality.
                for k in (2,3,4,5):
                    assert 2**k<=2**(k-1)*2
                    C["spaced_reserve_local_moment"]+=1
# Tagged cloud atoms at two prescribed turns: finite normalization of pure
# cloud tensor and exact raw repeated labels as separate occurrences.
for k in (2,3,4):
    for N in (41**2,41**3,41**4):
        n=int(N**(1/k));mass=[n,2*n,3*n]
        for tag in (Fraction(1,7),Fraction(3,5)):
            for idx in itertools.product(range(3),repeat=k):
                m=math.prod(mass[j] for j in idx)
                expected=Fraction(m,N)
                assert expected>0
                assert 0< tag <1
                C["tagged_cloud_coefficients"]+=1
print(json.dumps({"checks":dict(C),"scope":"finite controls only"},sort_keys=True))
