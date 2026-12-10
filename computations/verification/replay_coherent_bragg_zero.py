#!/usr/bin/env python3
"""Exact and direct finite controls for the prescribed zero-frequency envelope."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from cmath import exp
from fractions import Fraction as Q
import hashlib, itertools, json, math
from pathlib import Path
from time import perf_counter


def e(t):return exp(2j*math.pi*t)


def exact_finite_rearrangements():
    per=levels=instances=0
    for ds in ([0,0,2,2],[0,1,1,2],[0,0,0,4],
               [0,0,0,0,2,2,2,2],[0,0,1,1,1,1,2,2],[0,0,0,1,1,1,2,3]):
        n=len(ds);w=([1,0,-1,0]*(n//4))
        opt=sum(d*c for d,c in zip(sorted(ds),sorted(w)))
        mx=-10**9
        for seq in set(itertools.permutations(ds)):
            mx=max(mx,sum(d*c for d,c in zip(seq,w)))
            per+=1
        assert opt==mx
        layers=sum(sum(sorted(w,reverse=True)[:sum(d>t for d in ds)]) for t in range(max(ds)))
        assert opt==layers;instances+=1
        for mask in range(2**n):
            v=[w[i] for i in range(n) if (mask>>i)&1]
            assert sum(v)<=sum(sorted(w,reverse=True)[:len(v)])
            levels+=1
    return dict(exhaustive_distinct_joint_placements=per,event_top_arc_tests=levels,
                exact_layer_cake_instances=instances)


def finite_density_blocks():
    configs=direct_checks=0; absdiff=0.; rows=[]
    for n in (64,128,256,512,1024,2048):
        M=n;N=n*M
        for k in (1, -max(1,int(n**.35)), 2**((n.bit_length()-1)//2)):
            weights=[math.cos(2*math.pi*k*h/n) for h in range(n)]
            idx=sorted(range(n),key=lambda h:weights[h])
            for typ,dens,lim in [('binary',[0]*(n//2)+[2]*(n//2),2/math.pi),
                                 ('three-level',[0]*(n//4)+[1]*(n//2)+[2]*(n//4),
                                  math.sqrt(2)/math.pi)]:
                assigned=[0]*n
                for h,d in zip(idx,dens):assigned[h]=d
                assert sum(assigned)*M==N
                z=0j;surr=0.
                for h,d in enumerate(assigned):
                    if d:
                        rs=math.sin(math.pi*k/n)/math.sin(math.pi*k/(d*N))
                        z+=e(k*(h+.5)/n)*rs/N
                    surr+=d*weights[h]/n
                assert abs(z.real-surr)<=2*math.pi*abs(k)/n+1e-14
                mesh=n//math.gcd(n,k)
                assert abs(surr-lim)<=2*math.pi/mesh+1e-14
                assert abs(abs(z)-lim)<=4*math.pi*abs(k)/n+1e-14
                if n<=128:
                    raw=sum(e(k*(h*M+(l+.5)/d)/N) for h,d in enumerate(assigned)
                            if d for l in range(d*M))/N
                    assert abs(z-raw)<3e-13
                    direct_checks+=1;absdiff=max(absdiff,abs(z-raw))
                if typ=='binary' and k>1:
                    rows.append(dict(N=N,k=k,distinct_phase_grid=mesh,height=round(abs(z),10),
                                     target=round(lim,10)))
                configs+=1
    # In the elementary contiguous half-circle arrangement, the finite
    # geometric coefficient is exactly 1/(N sin(pi/(2N))) at k=1.
    nrows=[]
    for N in [16,64,256,1024,4096]:
        raw=abs(sum(e((l-(N-1)/2)/(2*N)) for l in range(N))/N)
        val=1/(N*math.sin(math.pi/(2*N)))
        assert abs(raw-val)<2e-14 and val>2/math.pi
        nrows.append(dict(N=N,height=round(val,11)))
    return dict(sorted_actual_trace_calculations=configs,direct_label_sum_controls=direct_checks,
                max_direct_discrepancy=absdiff,large_gcd_binary_controls=rows,
                contiguous_half_circle=nrows)


def atan_bounds(k, pairs=12):
    # even count partial sum below the true positive atan(1/k).
    x=Q(1,k)
    lo=sum((-1)**n*x**(2*n+1)/(2*n+1) for n in range(2*pairs))
    return lo,lo+x**(4*pairs+1)/(4*pairs+1)


def heavy_tail():
    # Conditional on D, use the stationary randomly shifted lattice of spacing 1/D.
    # D=2^(j-1), P(j)=(2/3)3^(-j). E D=1, E D²=∞.
    J=64
    a,b=atan_bounds(5);c,d=atan_bounds(239,4)
    plo,phi=16*a-4*d,16*b-4*c
    assert Q(314159265358979,10**14)<plo<phi<Q(314159265358980,10**14)
    # Certify layer-cake envelope using finite alternating sine series,
    # elementary Machin pi enclosure, and a geometric infinite-tail bound.
    lo=Q(0);up=Q(0)
    for j in range(J):
        P=Q(1,3)**(j+1);gap=Q(2)**(j-1)
        low=Q(0); high=Q(0)
        for m in range(9):       # m=7 partial is lower; m=8 partial is upper
            sg=(-1)**m
            tlo=sg*P**(2*m+1)*(plo if sg>0 else phi)**(2*m)/math.factorial(2*m+1)
            thi=sg*P**(2*m+1)*(phi if sg>0 else plo)**(2*m)/math.factorial(2*m+1)
            if m<=7: low+=tlo
            high+=thi
        lo+=gap*low;up+=gap*high
    up+=Q(1,2)*Q(2,3)**J
    assert lo<up and up-lo<Q(4,10**12)
    total_mean=Q(1,3)/(1-Q(2,3))
    partial_second=sum(Q(2,3)*Q(1,3)**j*Q(2)**(2*j-2) for j in range(J))
    assert total_mean==1 and partial_second==Q(1,2)*(Q(4,3)**J-1)
    # Outward rounding to a readable certified decimal-interval.
    den=10**11; lnum=lo.numerator*den//lo.denominator; unum=-((-up.numerator*den)//up.denominator)
    return dict(levels=J, mean=str(total_mean), second_moment='infinite; verified exact divergent geometric partial sum',
       sharp_B0_outward_decimal_interval=[f'{lnum/den:.11f}',f'{unum/den:.11f}'],
       exact_enclosure_width_upper='4e-12',unrounded_width=float(up-lo))


if __name__=='__main__':
    t=perf_counter()
    d=dict(script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           finite_rearrangement=exact_finite_rearrangements(),prescribed=finite_density_blocks(),
           infinite_variance_target=heavy_tail())
    d['elapsed_seconds']=round(perf_counter()-t,6);d['status']='PASS'
    print(json.dumps(d,indent=2,sort_keys=True))

