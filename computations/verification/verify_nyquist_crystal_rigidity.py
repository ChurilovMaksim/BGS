"""Finite and adversarial controls for the half-frame translation recurrence; not an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath
from fractions import Fraction as Q
import json
from math import cos, gcd, pi
import random


def run():
    ntri = nrec = npoly = nframe = ncry = ncal = nmis = 0
    for l in range(1, 81):
        T = lambda i: max(l-abs(i), 0)
        for i in range(-l-3, l+4):
            assert T(i+1)-2*T(i)+T(i-1) == int(i == -l)-2*int(i == 0)+int(i == l)
            ntri += 1
    for denominator in (11, 67, 131):
        for v in range(1, denominator):
            d = Q(v, denominator); c = 4*d-2
            x = [Q(1), d]
            # symmetrized weights satisfy the exact cubic recurrence.
            x += [Q(1,2)+(2*(2*d-1)**2-1)/2]
            for j in range(2, 19):
                x.append((c+1)*(x[-1]-x[-2])+x[-3])
                assert 0 <= x[-1] <= 1
                nrec += 1
            if d < Q(1,4):
                for seed in range(7):
                    y = (c+1)*seed
                    assert (y >= 0) == (seed == 0)
                    ncal += 1
    for q in range(3, 62):
        for p in range(1, (q+1)//2):
            if gcd(p, q) != 1:
                continue
            t = 2*pi*p/q
            # The unique affine normal that has zeros at turns 0 and -p/q.
            vals = [cos(t/2)-cos((j+.5)*t) for j in range(q)]
            assert vals[1] > 1e-8
            if p == 1:
                assert min(vals) >= -1e-11
                nmis += 1  # residual recurrence alone allows nonzero positive cells
            else:
                assert min(vals) < -1e-8 and max(vals) > 1e-8
            npoly += 1
    rng = random.Random(1962018)
    for N in range(3,18):
        l = N//2
        for rep in range(6):
            a = [rng.random() for _ in range(N-1)] + [0.0]
            if rep == 0:
                a[0] = a[1]  # coincident labels are legal
            def entry(t):
                return sum(cmath.exp(2j*pi*t*s) for s in range(l))/N
            B = [(a[i]-a[j],entry(a[i]-a[j])) for i in range(N) for j in range(N) if i!=j]
            W = sum(abs(b)**2 for t,b in B)/N
            gg = {h:abs(sum(cmath.exp(2j*pi*t*h) for t in a)/N)**2
                  for h in range(-4*N,4*N+1)}
            for z in range(-2*N,2*N+1):
                obs=sum(gg[z+t-s] for s in range(l) for t in range(l))/N
                prim=(l/N)**2+sum(abs(b)**2*cmath.exp(2j*pi*t*z) for t,b in B)/N
                assert abs(prim-obs)<1e-11
                nframe += 1
            assert W>=0 and abs(gg[0]-1)<1e-15
    for N in (8,12,24,40):
        for a in (Q(1,7),Q(2,3),Q(5,7),Q(9,10)):
            pts = [Q(2*j)+v for j in range(N//2) for v in (Q(),a)]
            for m in range(-2*N,2*N+1):
                got = abs(sum(cmath.exp(2j*pi*float(m*t/N)) for t in pts)/N)**2
                want = (1+cos(pi*(2*m//N)*float(a)))/2 if 2*m%N==0 else 0
                assert abs(got-want)<4e-13
                ncry += 1
    return dict(status="PASS", integer_triangle_curvatures=ntri,
                rational_harmonic_weights=nrec, exact_negative_cell_coefficients=ncal,
                rational_polygon_resonance_normals=npoly, resonant_positive_countercontrols=nmis,
                physical_odd_even_calendar_identity=nframe, true_two_site_harmonics=ncry,
                scope="finite triangular, harmonic, physical comparison, and false-positive controls only")


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
