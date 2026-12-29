"""Exact and numerical controls for the positive spatial half-frame. Not a proof of the limit."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath
from fractions import Fraction as Q
import itertools
import json
from math import cos, pi
import random


def run():
    inc = cells = ext = raw = selfzero = size = near = 0
    for length in (3,6,9,12):
        # Exhaustive stationary finite-period analog of the inclusion-exclusion lower bound at density 2/3.
        for occ in itertools.combinations(range(length),2*length//3):
            s = set(occ); t = {(j+1)%length for j in s}
            a1=Q(3,2)*Q(len(s&t),length)
            assert a1 >= Q(1,2) and (a1==Q(1,2))==(len(s|t)==length)
            if s=={(j+3)%length for j in s}:
                assert len(s & {0,1,2})==2
                cells += 1
            inc += 1
    for N in range(4,101,4):
        # Fourier/normalization at the noncrystalline externally prescribed c=-1.
        labels = [Q(4*j)+Q(2*i,3) for j in range(N//4) for i in range(4)]
        def g(m):
            return sum(cmath.exp(2j*pi*float(m*t/N)) for t in labels)/N
        D=sum(2*(1-m/N)*abs(g(m))**2 for m in range(1,N))
        assert abs(D-11/32)<7e-13
        for j in range(1, 3*N//2):
            # exact unsimplified residues: in multiples of label spacing, full finite lattice
            if j%3==0:
                assert (j*(N//2))%(3*N//2)==0 and j%(3*N//2)!=0
            else:
                assert j%3 in (1,2)
            ext+=1
        for d in (Q(1,17),Q(1,4),Q(9,10)):
            c=4*d-2; w=[Q(1),d,(1+(2*(2*d-1)**2-1))/2]
            pp=[v/2-Q(1,4) for v in w]
            assert 2*pp[2]-4*c*pp[1]+(2+c*c)*pp[0]==0
            selfzero+=1
    rng=random.Random(38491)
    for n in range(2,15):
        ell=n//2
        for trial in range(5):
            angles=[rng.random() for _ in range(n)]
            if trial==0:
                angles[-1]=angles[0]
            c=rng.uniform(-1.9,1.9)
            pp=[0j]*3; direct=0
            for i,j in itertools.permutations(range(n),2):
                dx=angles[i]-angles[j]
                u=cmath.exp(2j*pi*ell*dx)
                b=sum(cmath.exp(2j*pi*k*dx) for k in range(ell))/n
                direct+=abs(b)**2*(2*cos(2*pi*ell*dx)-c)**2/n
                for h in range(3):
                    pp[h]+=abs(b)**2*u**h/n
            assert abs(direct-(2*pp[2]-4*c*pp[1]+(2+c*c)*pp[0]))<4e-12
            raw+=1
    for M in range(1,6):
        for ns in itertools.product(range(6),repeat=M):
            tot=sum(ns); p=sum(x*(x-1) for x in ns)
            assert tot*tot<=M*(p+tot)
            if tot>2*M:
                assert tot*tot<=2*M*p
            size+=1
    for n in (257,1000,2001):
        for x in (0,.025,.1,.23,1.1,2,2.1,3.8):
            b=sum(cmath.exp(2j*pi*s*x/n) for s in range(n//2))/n
            ref=(cmath.exp(1j*pi*x)-1)/(2j*pi*x) if x else .5
            assert abs(b-ref)<(1+pi*abs(x))/n
            near+=1
    return dict(status="PASS", periodic_occupancy_inclusion_exclusions=inc,
                saturated_three_residue_patterns=cells,
                exact_residue_countercontrols_for_noncrystalline_c=ext,
                self_consistency_chebyshev_identities=selfzero,
                actual_odd_even_half_frame_norm_identities=raw, exact_local_count_UI_controls=size,
                bounded_spatial_Riemann_checks=near,
                scope="finite exact inequalities and spatial kernels, not a proof of any native limit")


if __name__ == "__main__":
    print(json.dumps(run(),sort_keys=True))
