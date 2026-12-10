#!/usr/bin/env python3
"""Exact native Fourier, literal Cauchy, and skewness checks. Python stdlib.
The initial deterministic time-polynomial evaluations have no torus mesh,
phase-space integration, sampling, or floating point."""
import json
import hashlib
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import replay_edge_sine_variance as sine

coeff, atan_bounds, fixed, need = sine.coeff, sine.atan_bounds, sine.fixed, sine.need


def mul(z,w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def add(z,w):
    return z[0]+w[0],z[1]+w[1]


def negsum(n,m):
    return -n[0]-m[0],-n[1]-m[1]


def step(n,sgn=1):
    a,b=n
    return 3*a+sgn*2*b,sgn*4*a+3*b


def jump(n,j):
    for _ in range(abs(j)):
        n=step(n,1 if j>0 else -1)
    return n


def main():
    # Physical stable/unstable frequency cutoffs (rational guards).
    s0,s1=Q(1414,1000),Q(1415,1000)
    need(s0*s0<2<s1*s1 and 3+2*s0>5, 'Pell projections')
    raw={}
    for k in range(-9,10):
        for l in (-1,0,1):
            a,b=coeff(k,l)
            if (k-l)*(abs(a)+abs(b)):
                raw[k,l]=(-(k-l)*b,(k-l)*a)
    need(len(raw)==30 and all(raw.get((-n[0],-n[1]))==(z[0],-z[1]) for n,z in raw.items()),
         'ordinary-midpoint force and Hermitian native symmetry')
    for k,l in raw:
        for sign in (-1,1):
            lo,hi=sorted([k*s0+sign*l,k*s1+sign*l])
            need(max(abs(lo),abs(hi))<14 and (hi<-Q(2,5) or lo>Q(2,5)),'both dual projector guards')
    need((3+2*s0)**3>2*14/Q(2,5),'ordered clocks span at most four')
    rows={}
    total=(0,0)
    hits=0
    for i in range(-4,5):
        for j in range(-4,5):
            out=(0,0);count=0
            for n,z in raw.items():
                k=jump(n,i)
                for m,w in raw.items():
                    target=negsum(k,jump(m,j))
                    if target in raw:
                        out=add(out,mul(raw[target],mul(z,w)))
                        count+=1
            if count:
                rows[i,j]=(out,count)
                total=add(total,out);hits+=count
    need(hits==426 and total==(124257120,0),'exact ordered third correlation sum')
    source=Q(total[0],4000**3)
    need(source==Q(776607,400000000),'reduced third coefficient')
    # Independent aggregation at finite T: first form univariate B_T Haar
    # Fourier polynomial, then its genuine ∫B_T^3 by convolution, without
    # using the lag table above.
    measured={}
    for T in (1,2,3,7,12):
        c=defaultdict(lambda:(0,0))
        for t in range(T):
            for n,z in raw.items():
                label=jump(n,t)
                c[label]=add(c[label],z)
        poly={n:z for n,z in c.items() if z!=(0,0)}
        value=(0,0)
        for n,z in poly.items():
            for m,w in poly.items():
                target=negsum(n,m)
                if target in poly:
                    value=add(value,mul(poly[target],mul(z,w)))
        cmp=sum(max(0,T-(max(0,i,j)-min(0,i,j)))*z[0] for (i,j),(z,_) in rows.items())
        need(value==(cmp,0),'finite Haar polynomial third moment')
        measured[T]=dict(native_modes=len(poly),integer_third=value[0])
    offset=sum((max(0,i,j)-min(0,i,j))*z[0] for (i,j),(z,_) in rows.items())
    # H^1 torus winding, area cat at zero, no lattice.
    need((3-1)*(3-1)-2*4==-4,'dual H^1 determinant')
    error=(6*Q(6,100)*10**42)/(10**61-1)
    need(error<Q(37,10**21),'literal Cauchy coupling remainder')
    a,b=atan_bounds(Q(1,5),48);d,e=atan_bounds(Q(1,239),20)
    pi0,pi1=16*a-4*e,16*b-4*d
    ref=(source*pi0**3,source*pi1**3)
    physical=(ref[0]-error,ref[1]+error)
    varcoef=Q(3196587,160000)
    verr=2*Q(6,100)*10**28/(10**61-1)
    vlo,vhi=varcoef*pi0**2-verr,varcoef*pi1**2+verr
    need(physical[0]>0 and vlo>0,'nondegenerate signs')
    need((Q(2174,10**8))**2*vhi**3<physical[0]**2 and physical[1]**2<(Q(2175,10**8))**2*vlo**3,
         'physical signed standardized skew margin')
    out=dict(status='PASS',native_derivative_modes=len(raw),native_frequency_lattice_hits=hits,
        ordered_triple_raw_sum=total,native_coefficient_denominator_cubed=4000**3,
        nonempty_lags=[dict(i=i,j=j,hits=count,numerator=list(z)) for (i,j),(z,count) in rows.items()],
        zero_coupling_third_cumulant_over_pi_cubed=str(source),
        bare_smooth_force_finite_time_integer_third_moments=measured,
        bare_smooth_force_T_ge_2_integer_affine=[total[0],-offset],
        bare_pi_cubed_times_coefficient_outward=[fixed(ref[0],25),fixed(ref[1],25,True)],
        literal_third_cumulant_outward=[fixed(physical[0],21),fixed(physical[1],21,True)],
        literal_skew_coefficient_open=['0.00002174','0.00002175'],
        winding_determinant=-4,
        non_claim='No numerics for asymptotic LLT, Livsic, spectral perturbation, or literal quantum third cumulant.',
        self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=='__main__':main()
