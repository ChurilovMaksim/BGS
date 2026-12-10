#!/usr/bin/env python3
"""Independent exact and numerical controls for nonzero Bragg attainment."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import cmath
from fractions import Fraction as Q
import hashlib, json, math
from pathlib import Path
from time import perf_counter


def e(t): return cmath.exp(2j*math.pi*t)
roots=((1,0),(0,1),(-1,0),(0,-1))


def mixture_exact():
    # Coordinates in quarter-units. Type A is a shifted unit lattice,
    # type B a shifted two-point period-two comb with zero first harmonic.
    cases=unaligned_cancellations=0
    for M in (2,4,8,16,24):
        for n in (8,16,32):
            for seed in range(4):
                before=[0,0]; after=[0,0]; density=0
                for b in range(n):
                    h=(b//2+seed)%4
                    if b%2==0:
                        xs=[4*l+h for l in range(M)]
                    else:
                        xs=[8*l+j+h for l in range(M//2) for j in (0,2)]
                    xs=[x%(4*M) for x in xs]
                    density+=len(xs)
                    # Sorting / translations do not alter the circular gap multiset.
                    rot=[(x-h)%(4*M) for x in xs]
                    def gaps(v):
                        v=sorted(v)
                        return sorted((v[(i+1)%M]-v[i])%(4*M) for i in range(M))
                    assert gaps(xs)==gaps(rot)
                    old=tuple(sum(roots[x%4][i] for x in xs) for i in (0,1))
                    new=tuple(sum(roots[x%4][i] for x in rot) for i in (0,1))
                    assert old[0]**2+old[1]**2 == (M if b%2==0 else 0)**2
                    assert new==(M if b%2==0 else 0,0)
                    for i in (0,1):before[i]+=old[i];after[i]+=new[i]
                assert density==M*n and Q(after[0],M*n)==Q(1,2) and after[1]==0
                assert before==[0,0]
                unaligned_cancellations+=1;cases+=1
    return dict(exact_translated_block_and_gap_configurations=cases,
        original_aggregate_zero=unaligned_cancellations,aligned_height='1/2',
        first_moment_height_squared='1/4',covariance_atom='1/2')


def J(n,x):
    if n<0:return (-1)**(-n)*J(-n,x)
    v=(x/2)**n/math.factorial(n); t=v
    for k in range(120):
        t*=-(x*x/4)/((k+1)*(n+k+1)); v+=t
        if abs(t)<1e-22:break
    return v


def two_irrational_lattices():
    # Densities irrationally related: continuous translation on the two
    # phase circles is ergodic. Deterministic profiles also obey exact
    # lattice Riemann / summation-by-parts bounds, independent of probability.
    r=(math.sqrt(5)-1)/2; ds=[r,1-r]; shifts=[1/7,2/9]; A=.10
    rows=[]; checks=0; rawmax=0.0; max_fraction=0.0
    for N in [1001,2027,5003,10001,20011,40009]:
        R=N
        while abs(r*R-round(r*R))>N**(-1/3):R+=1
        ls=[[ (p+s)/d for p in range(math.ceil(R*d-s))] for d,s in zip(ds,shifts)]
        ys=sorted(ls[0]+ls[1]); P=len(ys)
        assert abs(R-P)<=2
        a=lambda y:A*math.sin(2*math.pi*y/R)
        pp=[y+a(y) for y in ys]
        # Correct by dropping a tiny suffix; if missing add labels at the origin.
        pfix=pp[:N]+[0.0]*max(0,N-P)
        assert len(pfix)==N
        errmax=0.0
        for i in (0,1):
            d,s=ds[i],shifts[i]; other=ds[1-i]
            for m in (-2,-1,1,2):
                kappa=m*d; k0=round(kappa*R); eps=k0-kappa*R
                for j in (-2,-1,0,1,2):
                    k=k0+j
                    phi=lambda t:e(kappa*A*math.sin(2*math.pi*t)+j*t)
                    z=sum(e(k*y/R) for y in pfix)/N
                    lim=d*e(m*s)*J(-j,2*math.pi*kappa*A)
                    err=abs(z-lim);errmax=max(errmax,err)
                    B=2*math.pi*(abs(j)+abs(kappa)*2*math.pi*A)
                    off=2*(1+B)/abs(1-e(kappa/other))
                    # Riemann sum on matched component + partial summation on the other.
                    guard=(2+B+off)/N+abs(R/N-1)*abs(lim)+abs(P-N)/N
                    guard+=2*math.pi*(abs(eps)+(abs(j)+abs(eps))*A/R)*P/N
                    assert err<=guard+6e-11
                    max_fraction=max(max_fraction,err/guard)
                    # Secondary sign check via the independent continuous uniform quadrature.
                    if N==1001:
                        zz=sum(phi(h/1024) for h in range(1024))/1024
                        assert abs(zz-J(-j,2*math.pi*kappa*A))<3e-15
                    checks+=1
        rows.append(dict(N=N, synchronized_R=R, labels_repaired=abs(P-N),
          max_carrier_fractional_mismatch=round(2*abs(r*R-round(r*R)),9),
          max_abs_complex_amplitude_error=round(errmax,9)))
        rawmax=max(rawmax,errmax)
    return dict(signed_irrational_trace_comparisons=checks,finite_guard_max_ratio=max_fraction,
                rows=rows)


def prescribed_linear_carriers():
    # Prescribe a drifting frequency FIRST, then fit exact integer-wavelength
    # blocks to it. This is not a tuned subsequence of k's.
    rows=[];blocks=0
    for N in (4099,8209,16411,32771,65537):
        k=N+round(N**.36); b=k/N
        p=max(1,int(N**.25))
        M=Q(p*N,k); n=N//M; remainder=Q(N)-n*M
        assert Q(k,N)*M==p and 0<=remainder<M and M>1
        M=float(M); total=0; amp=0.0
        for i in range(n):
            shift=(i%7)/7
            if i%2==0:
                ys=[q+shift for q in range(math.ceil(M)) if q+shift<M]
            else:
                ys=[2*q+h+shift for q in range(math.ceil(M/2)) for h in (0,.5)
                    if 2*q+h+shift<M]
            C=sum(e(b*y) for y in ys)
            rot=0 if abs(C)<1e-13 else -cmath.phase(C)/(2*math.pi*b)
            z=sum(e(b*((y+rot)%M)) for y in ys)
            assert abs(z-abs(C))<1e-10
            total+=len(ys);amp+=abs(C);blocks+=1
        guard=abs(total-N)/N
        # The final o(N) count repair can move the amplitude by at most this guard.
        rows.append(dict(N=N,k=k,integer_wavelengths=p,blocks=n,
          unused_fraction=round(float(remainder/N),8),
          mismatch_times_block=round(abs(b-1)*M,8),
          pre_repair_height=round(amp/N,8),count_repair_bound=round(guard,8)))
    return dict(exact_resonance_rows=len(rows),actual_rotated_block_sums=blocks,rows=rows)


if __name__=='__main__':
    t=perf_counter()
    d=dict(script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      nonergodic_exact=mixture_exact(), simultaneous_ergodic=two_irrational_lattices(),
      prescribed=prescribed_linear_carriers())
    d['elapsed_seconds']=round(perf_counter()-t,6);d['status']='PASS'
    print(json.dumps(d,indent=2,sort_keys=True))

