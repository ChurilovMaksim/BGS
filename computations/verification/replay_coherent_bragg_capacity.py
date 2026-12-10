#!/usr/bin/env python3
"""Independent stdlib replay for coherent Bragg capacity; no remote input."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from cmath import exp, phase, pi
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random
import hashlib
import json
from pathlib import Path
from time import perf_counter


def e(t):
    return exp(2j * pi * t)


def zadd(z, w):
    return (z[0] + w[0], z[1] + w[1])


def zmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def zscale(a, z):
    return (a * z[0], a * z[1])


def sq(z):
    return z[0] ** 2 + z[1] ** 2


def c4_bounded_clipping():
    # Finite Haar group C4. Rational directions of modulus 1 make the
    # radial clip, Bessel bound, and sqrt(J) tail bound exactly checkable.
    roots = [(Q(1), Q(0)), (Q(0), Q(1)), (Q(-1), Q(0)), (Q(0), Q(-1))]
    dirs = roots + [(Q(3,5), Q(4,5)), (Q(-5,13), Q(12,13)),
                    (Q(8,17), Q(-15,17)), (Q(-7,25), Q(-24,25))]
    assert all(sq(z) == 1 for z in dirs)
    def coeff(y,k):
        r = (Q(0), Q(0))
        for t in range(4):
            r = zadd(r, zmul(y[t], roots[(k*t) % 4]))
        return zscale(Q(1,4), r)
    rng = Random(260610)
    checks = delta_checks = strict = saturating_tails = 0
    for case in range(100):
        amps = [Q(rng.randrange(9)) for _ in range(4)]
        if case == 0:
            amps = list(map(Q,[0,0,8,0]))
        h = [rng.choice(dirs) for _ in range(4)]
        for cap in map(Q, [0,1,2,4,8]):
            c = [zscale(min(a,cap), u) for a,u in zip(amps,h)]
            d = [zscale(max(a-cap,0), u) for a,u in zip(amps,h)]
            en = sum(sq(z) for z in c)/4
            tail = sum(max(a-cap,0) for a in amps)/4
            assert tail == sum(max(cap-a,0) for a in amps)/4+sum(amps)/4-cap
            delta_checks += 1
            cl = [sq(coeff(c,k)) for k in range(4)]
            tl = [sq(coeff(d,k)) for k in range(4)]
            assert sum(cl) == en
            for n in range(1,4):
                for ks in combinations([1,2,3],n):
                    assert sum(cl[k] for k in ks) <= en
                    assert sum(tl[k] for k in ks) <= n*tail**2
                    checks+=1
                    strict+=int(sum(cl[k] for k in ks)<en)
                    saturating_tails+=int(tail and sum(tl[k] for k in ks)==n*tail**2)
    return dict(exact_bessel_and_tail_subsets=checks, exact_deficit_identities=delta_checks,
                strict_bessel_bounds=strict, nonzero_tail_equalities=saturating_tails)


def alias(n, j, r):
    return -r*int(j % n == 1) + (1-r*r) * r**((-j) % n) / (1-r**n)


def coef(m,j,r):
    # int u(t)^m e(jt)dt is the coefficient at n=-j. u has real coefficients.
    if m<0:
        return coef(-m,-j,r)
    n=-j
    return sum(Q(comb(m,h)*comb(n+h+m-1,m-1))*(-r)**h*r**(n+h)
               for h in range(m+1) if n+h>=0)


def exact_splitting():
    cnt=orth=tail_count=0
    rs=[Q(1,3),Q(1,2),Q(2,3)]
    for r in rs:
        for n in range(2,65):
            v=[alias(n,j,r) for j in range(n)]
            assert sum(z*z for z in v)==1
            cnt+=1
            # Slow bounded marks 1 and e(t) give c_j and c_(j+1).
            assert sum(v[j]*v[(j+1)%n] for j in range(n))==0
            orth+=1
        for k in range(21):
            vals=[-r]+[(1-r*r)*r**i for i in range(k+1)]
            rem=(1-r*r)*r**(2*(k+1))
            assert sum(z*z for z in vals)+rem==1
            tail_count+=1
    r=Q(1,2)
    assert [coef(1,j,r) for j in [1,0,-1,-2,2]]==[Q(-1,2),Q(3,4),Q(3,8),Q(3,16),Q(0)]
    assert sum(coef(1,j,r)*coef(1,j+1,r) for j in range(-32,2)) == -(1-r*r)*r**65
    return dict(exact_alias_parseval=cnt,exact_matrix_offdiagonal=orth,
                exact_infinite_tail_guards=tail_count,
                first_signed_amplitudes=['-1/2','3/4','3/8','3/16'],
                first_three_energy='61/64',full_energy='1')


def finite_traces():
    r=Q(1,2)
    data=[]; checks=local_checks=alias_checks=0; rawmax=aliasmax=0.0
    for n in [32,64,128,256,512,1024,2048]:
        a=[-phase(1-float(r)*e(l/n))/pi for l in range(n)]
        assert all(abs(q)<=.25 for q in a)
        max_err=0.0
        for m in [-3,-2,-1,1,2,3]:
            for j in [-5,-4,-3,-2,-1,0,1,2,3,4,5]:
                val=sum(e((m+j/n)*(l+a[l])) for l in range(n))/n
                shifted=sum(e(j*l/n+(m+j/n)*a[l]) for l in range(n))/n
                rawmax=max(rawmax,abs(val-shifted))
                assert abs(val-shifted)<2e-11
                lim=float(coef(m,j,r))
                err=abs(shifted-lim)
                bound=pi*(abs(j)+abs(m)*2+abs(j)*.5)/n
                assert err<=bound+2e-14
                max_err=max(max_err,err);checks+=1
                if m==1:
                    pure=sum(e(j*l/n+a[l]) for l in range(n))/n
                    al=float(alias(n,j,r))
                    aliasmax=max(aliasmax,abs(pure-al))
                    assert abs(pure-al)<4e-15
                    assert abs(shifted-pure)<=pi*abs(j)/(2*n)+3e-15
                    alias_checks+=1
        for q in range(n):
            for p in [-7,-2,-1,0,1,2,7]:
                assert abs(a[(q+p)%n]-a[q])<=2*abs(p)/n+1e-14
                local_checks+=1
        data.append(dict(N=n,max_abs_amplitude_error=round(max_err,11)))
    # Non-even spectral convention: a_l=e(-l/4). At k=+N/4 it
    # exactly cancels the positive trace phase; at k=-N/4 the signs alternate.
    sign_checks=0
    for n in range(4,401,4):
        assert sum(1 if l%2==0 else -1 for l in range(n))==0
        assert all((n//4*l*4-l*n)%(4*n)==0 for l in range(n))
        sign_checks+=1
    return dict(physical_trace_tests=checks, DFT_alias_comparisons=alias_checks,
                max_direct_vs_demodulated_difference=rawmax,max_alias_roundoff=aliasmax,
                local_plaque_displacements=local_checks,
                exact_marked_quarter_frequency_sign_controls=sign_checks,
                finite_size_rows=data)


def shrinking_cloud():
    rows=[]; controls=geometric=0
    for t in [8,12,16,24,32,64,128,256]:
        n=t**4; m=t**3
        assert 6*(n//2+m)<=4*n
        assert 7*Q(m*m,n*n)<1     # 2π < 7; entire near-zero cluster within 1 of m
        lower=Q(m*(m-3)**2,n*n)
        assert lower>=Q(9*t,10)
        assert Q(m+2,n)<Q(2,t)
        rows.append(dict(t=t, N=n, individual_upper=str(Q(m+2,n)),
                         energy_lower=str(lower), energy_lower_decimal=round(float(lower),6)))
        controls+=1
        if t<=16:
            for k in [n//2,n//2+1,n//2+m//3,n//2+m-1]:
                # Direct sums, not the proof; phases kept small for new cluster.
                b=sum(e((k/n)*l/n**2) for l in range(m))
                old=sum(e((k/n)*l) for l in range(m))
                val=abs(b-old)/n
                assert abs(old)<=2.0+1e-8 and abs(b-m)<1
                assert (m-3)/n<=val<=(m+2)/n
                geometric+=1
    return dict(exact_diverging_cloud_controls=controls,direct_complex_replays=geometric,rows=rows)


def main():
    start=perf_counter()
    res=dict(script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             exact_clipping=c4_bounded_clipping(),exact_splitting=exact_splitting(),
             finite_measures=finite_traces(),shrinking_cloud=shrinking_cloud())
    res['elapsed_seconds']=round(perf_counter()-start,6)
    res['status']='PASS'
    print(json.dumps(res,indent=2,sort_keys=True))


if __name__=='__main__':
    main()

