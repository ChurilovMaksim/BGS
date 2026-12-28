#!/usr/bin/env python3
"""Exact finite controls: colored stationary runs and thresholded frames.
Pure integer/Fraction diagnostics, not a surrogate simulation of the native map."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as F
import json


def main():
    nonempty=start_count=long_witnesses=colors=0
    saw_uncolored_collision=False;saw_uncontrolled_tail=False
    for n in range(3,12):
        for bits in product((False,True),repeat=n):
            for t in range(1,min(6,n-1)):
                for m in range(1,min(5,n)):
                    starts={}
                    for i in range(n):
                        if all(bits[(i+j)%n] for j in range(t+1)):
                            q=next((k for k in range(t+1,t+m+1) if not bits[(i+k)%n]),None)
                            if q is not None:starts[i]=q
                    if not starts:continue
                    nonempty+=1;start_count+=len(starts)
                    for i,q in starts.items():
                        for j in range(m,t+2):
                            assert 0<=q-j<=t and not bits[(i+j+(q-j))%n]
                            assert (i+j)%n not in starts
                            long_witnesses+=1
                    # Exact finite graph with one site per cube; geometric
                    # finite Lipschitz degree/cell bound is proved in the text.
                    nbr={i:{(i+j)%n for j in range(1-m,m) if j and (i+j)%n in starts} for i in starts}
                    assert max(map(len,nbr.values()))<=2*(m-1)
                    saw_uncolored_collision|=any(nbr.values())
                    assigned={}
                    for i in sorted(starts):
                        used={assigned[j] for j in nbr[i] if j in assigned}
                        c=next(a for a in range(2*m-1) if a not in used)
                        assigned[i]=c
                    groups=[[i for i in starts if assigned[i]==c] for c in set(assigned.values())]
                    keep=max(groups,key=len);colors+=len(groups)
                    assert len(keep)*(2*m-1)>=len(starts)
                    for i in keep:
                        for lag in range(1,t+2):
                            assert (i+lag)%n not in keep
                    # Check the only uncovered early/late pair has a small
                    # early index; do not falsely demand separation everywhere.
                    for p in range(t):
                        for j in range(t,t+m):
                            if j-p>t+1:
                                assert p+2<m
                                saw_uncontrolled_tail=True
    assert saw_uncolored_collision and saw_uncontrolled_tail
    # Positive diagonal frame controls with nonconstant eigenvalues. The
    # exact threshold v/(2d), cap 1 and low-mass bound force rank >=v/2;
    # unit coefficient lifts have squared inverse cost <=2d/v.
    mass_tests=0
    for d in range(1,7):
        for nums in product((0,1,2,4,8),repeat=d):
            lam=[F(a,8) for a in nums];v=sum(lam)
            if not v:continue
            th=v/(2*d);large=[s for s in lam if s>=th]
            assert len(large)>=v/2 and sum(s for s in lam if s<th)<=v/2
            assert all(1/s<=2*d/v for s in large)
            mass_tests+=1
    # Negative fixed-cutoff control: positive mass d/8, but the
    # spectral threshold 1/2 selects nothing, even as dimension grows.
    d=80;ev=[F(1,8)]*d;v=sum(ev);th=v/(2*d)
    assert sum(x>=F(1,2) for x in ev)==0 and sum(x>=th for x in ev)==80
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction","nonempty_binary_mask_clock_cases":nonempty,"qualifying_starts":start_count,"long_lag_witnesses":long_witnesses,"greedy_color_classes":colors,"thresholded_positive_frames":mass_tests,"uncolored_collision_negative":saw_uncolored_collision,"uncontrolled_late_pair_negative":saw_uncontrolled_tail,"fixed_frame_threshold_negative":True,"native_tower_simulated":False},sort_keys=True))
if __name__=="__main__":main()
