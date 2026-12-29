"""Finite exact signed multiset flux, lifted permutations, track and sharp endpoint tests."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from bisect import bisect_right
from fractions import Fraction as Q
import itertools
import json
from random import Random


def run():
    rng=Random(22121961);flux=seam=moment=windows=sharp=0
    for scale in (1,2,3):
        N=41*scale;period=5*N; D=41  # five ticks per physical unit
        ys=[D*j for j in range(5*scale) for _ in range(8)]
        ys=sorted(ys+[rng.randrange(period) for _ in range(scale)])
        for typ in range(9):
            if typ==0: xs=ys[:]
            elif typ==1: xs=[period-1]*N
            elif typ==2: xs=[0]*N
            elif typ==3: xs=sorted((y+period//2)%period for y in ys)
            elif typ==4: xs=sorted((y+rng.randrange(-2,3))%period for y in ys)
            else: xs=sorted(rng.randrange(period) for _ in ys)
            cuts=sorted(set([0,period]+ys+xs));counts=[bisect_right(xs,x)-bisect_right(ys,x) for x in cuts[:-1]]
            for offset in (-2*N,-N-1,-3,0,1,N//2,N+1,2*N+1):
                dest=[xs[(i+offset)%N]+((i+offset)//N)*period for i in range(N)]
                for s in (1,2,3,6,8):
                    cost=sum(abs(v-u)**s for u,v in zip(ys,dest))
                    mass=sum((b-a)*abs(c-offset)**s for a,b,c in zip(cuts,cuts[1:],counts))
                    assert cost<=s*Q(9*D,8)**(s-1)*mass
                    if s==1:assert cost==mass
                    flux+=1
                for a,b,c in zip(cuts[::max(1,len(cuts)//6)],cuts[1::max(1,len(cuts)//6)],counts[::max(1,len(cuts)//6)]):
                    v0=Q(a+b,2);right=left=0
                    for y,x in zip(ys,dest):
                        for rep in range(-4,5):
                            u=y+rep*period;v=x+rep*period
                            if u<v0<v:right+=1;assert v0-u<=D*(1+Q(abs(c-offset),8))
                            if v<v0<u:left+=1;assert u-v0<=D*(1+Q(abs(c-offset),8))
                    assert not (left and right)
                    assert left-right==c-offset
                    seam+=1
    for p,q in itertools.product(range(1,10),range(1,44)):
        assert (q-1)**(p+1)<=(p+1)*sum(j**p for j in range(1,q))
        moment+=1
    # Compare independently expanded k-1 exponent to the previous unshifted one.
    for k in range(8,160):
        now=Q(3*k+13,9*k+5); old=Q(3*k+16,9*k+14)
        assert now==Q(3*(k-1)+16,9*(k-1)+14)
        assert now-old==Q(102,(9*k+5)*(9*k+14))>0
        assert Q(1,3)<old<now<Q(1,2)
        windows+=1
    for s,k in [(1,3),(2,4),(3,5),(6,8)]:
        for q in range(k+1,k+23):
            N=q**k; assert sum(j**s for j in range(q))<=q**(s+1)
            assert Q(q**(s+1),N)==Q(1,q**(k-s-1))
            f=1
            for j in range(k):f*=q-j
            assert Q(f,2*N)>0 and Q(f,2*N)<=Q(1,2)
            sharp+=1
    return dict(status='PASS',lifted_circle_signed_flux_bounds=flux,explicit_seam_and_multiturn_crossings=seam,
                endpoint_track_packing_powers=moment,actual_higher_order_exponent_guards=windows,
                sharp_collapse_countercontrols=sharp,
                scope='finite geometric checks, not a verification of infinite arithmetic or the literal fixed-coupling BGS law')


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True))
