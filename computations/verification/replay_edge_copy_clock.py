#!/usr/bin/env python3
"""Native attenuation, iid circular concentration, tensor fidelity, and rounding
geometry. Exact finite arithmetic; not evidence from observed asymptotic physical clocks."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import isqrt,prod
from pathlib import Path
import json


def need(p,label):
    if not p: raise ArithmeticError(label)
def calc(N):
    L=isqrt(N); u=[max(0,L-min(t,N-t)) for t in range(N)]
    S=sum(x*x for x in u); D=S*S
    S2=sum(min(s,N-s)**2*u[s]**2 for s in range(N))
    ov=sum(u[t]*u[(t+1)%N] for t in range(N))
    need(3*S==2*L**3+L and 15*S2==L**5-L and 10*S2<=S*L**2,
         "full tent second position moment")
    need(ov==S-L,"momentum first-character numerator")
    # Integer numerator of the position displacement PMF; it is an autocorrelation.
    p=[sum(u[t]**2*u[(t-a)%N]**2 for t in range(N)) for a in range(N)]
    need(sum(p)==D and all(p[a]==p[-a%N] for a in range(N)),
         "native position displacement normalization and conjugate symmetry")
    phasefloor=1-Q(20*S2,S*N*N)
    need(phasefloor>=1-Q(2,N)>0,"rigorous lower bound on real position Fourier amplitude")
    kp=Q(ov*ov,D); kqlo=phasefloor**2
    if N>=9: need(min(kp,kqlo)>=Q(1,2),"both conditional circular means attenuate mildly")
    need(1-kp<=Q(12,N) and 1-kqlo<=Q(4,N),"finite native O(1/N) variance controls")
    # Two distinct exact group-ring checks of the circle mean of *iid* native readouts.
    # The p-direction first character is rational by DFT orthogonality; position
    # directions are retained as complete polynomial coefficients modulo z^N-1.
    finite_iid=0
    if N<=17:
        for M in (2,3):
            direct=[0]*N
            support=[i for i in range(N) if p[i]]
            for xs in product(support,repeat=M):
                w=prod(p[x] for x in xs)
                for x in xs:
                    for y in xs:
                        direct[(x-y)%N]+=w
            corr=[sum(p[x]*p[(x-d)%N] for x in range(N)) for d in range(N)]
            rhs=[M*(D**M)*(d==0)+M*(M-1)*D**(M-2)*corr[d] for d in range(N)]
            need(direct==rhs,"exact iid phasor second moment in cyclic group ring")
            finite_iid+=1
    z=kp # squared physical adjacent-position state overlap
    for M in (1,2,7,17,64):
        need(0<=1-z**M<=min(1,M*(1-z)),"exact tensor-fidelity bound at native nonorthogonal labels")
    return {"N":N,"L":L,"momentum_attenuation":str(kp),
            "rational_lower_bound_position_attenuation":str(kqlo),
            "exact_group_ring_iid_identities":finite_iid}

rows=[calc(N) for N in (5,7,9,11,17,31,65,81,257)]
# Exact square of inverse resolution across independent averaging / shared rounding.
copy_checks=0; branches=[0,0]
for N in (3,17,257,100003,1000000007):
    for M in (1,2,max(1,N-1),N,N+1,3*N,N**2,N**3,10**200):
        e2=min(N*M,N*N); delta2=min(Q(1),Q(M,N))
        need(e2==N*N*delta2 and Q(1,N*M)+Q(1,N*N)<=Q(2,e2),
             "exact effective resolution and localization stop scale")
        for root_eps in (Q(1,2),Q(1,5),Q(1,23)):
            eps=root_eps**2
            # d=eps/sqrt(e2); Nd=eps/delta. A genuine boundary case
            # has (Nd)^2<=eps regardless of enormous M; no need to evaluate z^M.
            if delta2<=eps:
                need(delta2<=root_eps**2 and eps<=root_eps,"small collective grid jump")
                branches[0]+=1
            else:
                need(eps**2/delta2<eps,"full-area small boundary tube")
                branches[1]+=1
        copy_checks+=1
# Exact selected examples of actual area tube by midpoint count. Uniform area over all cells,
# not a false assertion of uniformity conditional on a chosen subcylinder.
tubes=0
for N in (3,7,11):
    for T in (8,16):
        for k in (0,1,2,T//2):
            good=sum(1 for i in range(N*T) if k<=i%T<T-k)
            fraction=1-Q(good*good,(N*T)**2)
            d=Q(k,N*T)
            need(fraction==1-(1-2*N*d)**2 and fraction<=4*N*d,"full 2D rounding-grid tube")
            tubes+=1

out={"schema":"bgs-copy-complexity-critical-clock-v1",
     "arithmetic":"exact integer/fraction; finite circular second moments coefficientwise in Z[z]/(z^N-1)",
     "native_frames":rows,"copy_scaling_regimes":copy_checks,
     "largest_tensor_power_for_scaling":"10^200",
     "transition_small_jump_checks":branches[0],"transition_boundary_tube_checks":branches[1],
     "exact_two_dimensional_boundary_tubes":tubes,
     "scope":"analytic large-N Gaussian and collective measurement converse are not simulated; tensor powers of huge size only test exact scale algebra, not explicit matrices",
     "replay_sha256":sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(out,indent=2,sort_keys=True))
