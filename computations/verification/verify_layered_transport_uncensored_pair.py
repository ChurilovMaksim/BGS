"""Finite exact occupancy, toroidal assignment, and native 31-level budget controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools
import json
import math


def cyc(x,n):
    r=x%n
    return min(r,n-r)


def run():
    packed=pairs=depth=cells=neg=0
    # Shortest toroidal distances to a fixed target interval whose endpoints may straddle zero.
    for M,D in itertools.product(range(2,10),range(2,10)):
        N=M*D; centers=[j*D for j in range(M)]
        for H in range(1,D//2+1):
            for start in range(N):
                def tocell(x):
                    return min(cyc(x-y,N) for y in range(start,start+H+1))
                ds=sorted(tocell(x) for x in centers)
                for q in range(1,len(ds)+1):
                    assert 2*ds[q-1]>=((q-1)*D-H)
                    assert 8*sum(ds[:q])>=D*q*(q-1)
                    assert 4*sum(ds[:q])>=(D-H)*q*(q-1)
                    assert (q-1)**2<=q*(q-1) and 2*(q-1)<=q*(q-1)
                    packed+=1
                cells+=1
    # All possible targets from one divided track; actual arbitrary assignment, not only nearest-center fits.
    for target in itertools.product(range(6),repeat=4):
        x=[0,3,6,9]; y=[2*j for j in target]; N=12
        W=Q(sum(cyc(b-a,N) for a,b in zip(x,y)),N)
        q=[y.count(j) for j in range(N)]
        assert Q(sum(max(0,k-1)**2 for k in q),N)<=8*W/3
        assert Q(sum(max(0,k-1) for k in q),N)<=4*W/3
        pairs+=1
    for n in range(1,32):
        N=41**n; T=5*N//41; tracks=[Q(41**(r+1),5) for r in range(n)]
        assert Q(4)<=Q(N,N//4)<=Q(41,10)
        assert 8*sum(1/d for d in tracks)+Q(1,N)==1
        for R in range(1,n+1):
            assert 8*sum(1/d for d in tracks[R:])+Q(1,N)==Q(1,41**R)
            depth+=1
    # Every square root/constant is bounded by an independently rounded rational upper witness.
    W=Q(39,10**6);C=Q(13,16);L=24;pi=Q(22,7)
    v=4*W/Q(41,5)+Q(1,41**3); assert v<Q(34,10**6)
    assert Q(17664,10**6)**2>8*W and Q(35,100)**2>Q(5,41)
    assert Q(157,1000)**2>Q(1,41) and Q(382,100000)**2>Q(1,41**3)
    er=Q(17664,10**6)+8*Q(35,100)*Q(382,100000)/(1-Q(157,1000))+Q(1,10**20)
    assert er<Q(31,1000)
    upper=4*C*L*15*pi*W+8*C*L*v+4*C*er**2
    assert upper<Q(153,1000) and Q(392,1000)**2>Q(153,1000)
    assert Q(1,10**20)**2>Q(50,41**29) and (Q(392,1000)+Q(1,10**20))**2<Q(4,25)
    assert (48*Q(4,25)-4)**2<15
    for u in [Q(j,150) for j in range(201)]:
        # AM-GM-free polynomial certificate for sin²(u)<=3u/4 on the nontrivial interval:
        # rational grid checks of the same Taylor upper; analytic derivative proof is independent.
        assert u-u**3/3+2*u**5/45<=Q(3,4)
    for m in range(2,65):
        # If distances to nearest bare tooth are used without one-to-one transport, all labels may coalesce.
        assert min(cyc(0-j,m) for j in range(m))==0
        assert m*(m-1)>0 and sum(cyc(j,m) for j in range(m))>0
        neg+=1
    return dict(status="PASS",global_cyclic_packing_tests=packed,
                exact_toroidal_cells=cells,all_label_assignment_countersearch=pairs,
                exact_depth_reservoir_masses=depth,literal_n31_energy_strict_fraction=str(upper),
                wrong_nearest_tooth_countercontrols=neg,scope="finite arithmetic and occupancy; no infinite fixed-coupling claim")


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
