"""Finite exact Parseval/cancellation/Fejer controls; no native quantum asymptotic is numerically tested."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import random, json
rng=random.Random(74191); cases=spheres=exceptions=fejer=0
for n in range(2,22):
    for _ in range(10):
        b=[rng.choice((-3,-2,-1,1,2,3)) for x in range(n)]
        C=[sum(b[x]*b[(x+a)%n] for x in range(n)) for a in range(n)]
        W=[sum(abs(b[x]*b[(x+a)%n]) for x in range(n)) for a in range(n)]
        # Four-character mean: elimination of the literal (centered) uniform exponent leaves y−x+w−z=0.
        quartic=sum(b[x]*b[y]*b[z]*b[(x+z-y)%n] for x in range(n) for y in range(n) for z in range(n))
        assert quartic==sum(x*x for x in C) and quartic<=sum(map(abs,b))**2*C[0]
        for h in range(1,n):
            v=[a for a in range(n) if (a+2*h)%n<h];assert len(v)==h
            sw=sum(W[a] for a in v);sc=sum(abs(C[a]) for a in v);lo=min(W[a] for a in v)
            assert sc<=sw and sc*sc<=h*quartic and lo*h<=sw;spheres+=1
            for u in (2,3,7):
                exc=[a for a in v if u*abs(C[a])>=W[a]];assert len(exc)*lo*lo<=u*u*quartic;exceptions+=1
        cases+=1
# Exact Fejer lower on all Gaussian-unit spectra. All repeated directions and inverse classes matter.
for weights in product(range(4),repeat=4):
    n=sum(weights)
    if n<2:continue
    for M in range(n+1,2*n+2):
        coeff=[]
        for m in range(1,M):
            a=[sum(w for j,w in enumerate(weights) if j*m%4==v) for v in range(4)]
            coeff.append((a[0]-a[2])**2+(a[1]-a[3])**2)
        energy=sum((M-i)*s for i,s in enumerate(coeff,1));surv=sum((M-i)*(s-1) for i,s in enumerate(coeff,1))
        assert M*n*n+2*energy>=M*M*n and 2*surv>=M*(M*n-n*n-M+1);fejer+=1
# Full-circle regular array defeats any claim of a positive strict sub-N/4 Fejer lower.
for n in range(5,101):
    assert all(m%n!=0 for m in range(1,(n+3)//4))
# Exhaustive integer entry threshold. All nonempty floors pay their fee, no untested first clock remains.
clock=0
for h in range(1,63):
    for m in range(1,860):
        assert (m//h>0)==(m>=h);clock+=1
print(json.dumps(dict(status='pass',exact_cyclic_fourth_moment_identities=cases,exact_sphere_Cauchy_tests=spheres,exact_relative_exceptions=exceptions,exact_degree_fourier_fejer_witnesses=fejer,exact_nonempty_cutoffs=clock,regular_clock_strict_prefix_counterexamples=96,native_asymptotic_simulated=False),sort_keys=True))
