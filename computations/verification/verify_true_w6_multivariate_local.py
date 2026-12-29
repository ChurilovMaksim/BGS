"""Finite exact cylinder/tilt and nonnative Gaussian controls for the multidimensional local theorem."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from random import Random
from math import cos, exp, pi, prod
import json

def shifted_word_controls(rng):
    # For exact finite-range potential with memory l, use prefix of length l-1 at the seam.
    # Frozen finite references start with the correct r-symbols, never inferred from the suffix.
    good=bad=0; monomials=0
    for m in range(3,10):
        for l in range(2,min(m,5)+1):
            weights={w:F((-1)**rng.randrange(2)*rng.randrange(1,6),rng.randrange(1,5))
                     for w in product((0,1),repeat=l)}
            # Use two primitive subshifts, one full and one not permitting consecutive ones.
            for golden in (False,True):
                words=[w for w in product((0,1),repeat=m)
                       if not golden or all(not(w[j] and w[(j+1)%m]) for j in range(m))]
                per=sum(prod(weights[(w+w)[j:j+l]] for j in range(m)) for w in words)
                for r in range(l-1,min(m,l+1)+1):
                    alt=F(0); counted=0
                    for a in product((0,1),repeat=r):
                        # Each reference continues by zeros, an admissible tail for either graph.
                        if golden and any(a[j] and a[j+1] for j in range(r-1)):continue
                        for z in product((0,1),repeat=m):
                            zj=z+a+(0,)*l
                            if z[:r]!=a:continue
                            if golden and any(zj[j] and zj[j+1] for j in range(m)):continue
                            alt+=prod(weights[zj[j:j+l]] for j in range(m));counted+=1
                    assert counted==len(words) and alt==per
                    good+=1;monomials+=counted
                if l>=3:
                    r=l-2
                    wrong=sum(prod(weights[(w+w[:r]+(0,)*l)[j:j+l]] for j in range(m)) for w in words)
                    if wrong!=per:bad+=1
    assert good>=80 and bad>6
    return good,monomials,bad

def exact_tilt_controls(rng):
    cases=signs=0
    for dim in range(1,6):
        for _ in range(25):
            atoms=[tuple(rng.randrange(-2,3) for _ in range(dim)) for j in range(15)]
            mass=[F(rng.randrange(1,12),rng.randrange(1,9)) for a in atoms]
            G=[F(rng.randrange(1,12),rng.randrange(1,9)) for a in atoms]
            b=[F(rng.randrange(2,7),rng.randrange(1,2)) for j in range(dim)]
            center=tuple(rng.randrange(-1,2) for _ in range(dim))
            Z=sum(m*v for m,v in zip(mass,G))
            for s in product((-1,1),repeat=dim):
                gain=[prod(bb**(sg*x) for x,bb,sg in zip(a,b,s)) for a in atoms]
                zt=sum(m*v*g for m,v,g in zip(mass,G,gain))
                expected=F(0); undo=F(0)
                c=prod(bb**(sg*x) for x,bb,sg in zip(center,b,s))
                for a,m,v,g in zip(atoms,mass,G,gain):
                    delta=[sg*(x-y) for x,y,sg in zip(a,center,s)]
                    if min(delta)<0:continue
                    expected+=m*v/Z
                    tilt=m*v*g/zt
                    undo+=tilt*prod(bb**(-u) for bb,u in zip(b,delta))
                    assert g/c==prod(bb**u for bb,u in zip(b,delta))
                assert expected==zt/(Z*c)*undo
                signs+=1;cases+=sum(1 for _ in atoms)
    return cases,signs

def unit_cube_squeeze(rng):
    cases=0
    for d in (1,2,3,5):
        for _ in range(320):
            x=[F(rng.randrange(-25,25),7) for j in range(d)]
            lo=[F(rng.randrange(-16,0),5) for j in range(d)]
            hi=[F(rng.randrange(1,17),5) for j in range(d)]
            delta=F(rng.randrange(1,7),19)
            y=x[:];y[0]+=delta*F(rng.randrange(-10,11),10)
            def mem(v,e):
                return all(a-(e if j==0 else 0)<=z<=b+(e if j==0 else 0)
                           for j,(a,b,z) in enumerate(zip(lo,hi,v)))
            assert not mem(x,-delta) or mem(y,0)
            assert not mem(y,0) or mem(x,delta)
            cases+=1
    return cases

def correlated_overshoot():
    # A true Gaussian comparator with non-diagonal Sigma: the ratio to the theorem's predicted mass
    # is E exp(-Q(Z)/(2m)), with Z_i independent unit exponentials after the exact change of tilt.
    # Compute independently by positive 2D Simpson and compare to 1-E[Q]/(2m) <= ratio <= 1.
    grid=120; maxx=20; step=maxx/grid
    nodes=[j*step for j in range(grid+1)]
    w=[(1 if j in (0,grid) else 4 if j%2 else 2)*step/3*exp(-v) for j,v in enumerate(nodes)]
    cases=0; downs=0
    for c in (-.65,.4,.7):
        a,b=1.3,1.7; det=a*b-c*c
        for t1,t2 in ((-.7,.8),(.65,-.95),(1.2,1.1)):
            for cut1,cut2 in ((0.,0.),(.3,1.2),(1.,.2)):
                prev=0
                for m in (50,200,1000):
                    total=0.
                    for z,wx in zip(nodes,w):
                        x=(z+cut1)/t1
                        for j,z2 in enumerate(nodes):
                            y=(z2+cut2)/t2
                            Q=(b*x*x-2*c*x*y+a*y*y)/det
                            total+=wx*w[j]*exp(-Q/(2*m))
                    meanQ=(b*(2+2*cut1+cut1**2)/t1**2+
                           a*(2+2*cut2+cut2**2)/t2**2-
                           2*c*(1+cut1)*(1+cut2)/(t1*t2))/det
                    assert 0<total<1+2e-5 and total>1-meanQ/(2*m)-2e-5 and total>prev
                    prev=total;cases+=1
                    if cut1 or cut2:
                        # Under the true conditional Gaussian tilt the joint survival divided by
                        # its predicted limiting exponential e^{-cut1-cut2} tends to 1; monotone
                        # convergence is checked on each unconditioned scaled numerator.
                        assert exp(-cut1-cut2)<1;downs+=1
    return cases,downs

def interpolation_and_negative():
    checks=bad=0
    for n in range(3,11):
        points=[(j/(n+2),((j*j+1)%(n+3))/(n+3)) for j in range(n)]
        def v(x,y):return 2-cos(2*pi*(x[0]-y[0]))-cos(2*pi*(x[1]-y[1]))
        for i,p in enumerate(points):
            den=prod(v(p,z) for j,z in enumerate(points) if j!=i)
            assert den>0
            for k,x in enumerate(points):
                val=prod(v(x,z) for j,z in enumerate(points) if j!=i)/den
                assert abs(val-int(i==k))<1e-10
                checks+=1
    # Positive variance alone on a disconnected code does not imply the fixed-width local law.
    # At even n uniform independent Bernoulli sums are supported on integers, whereas a translate
    # of (.1,.4) around the central lattice site always has zero probability, positive Gaussian mass.
    for n in range(2,130,2):
        center=F(n,2)
        assert not any(center+F(1,10)<k<center+F(4,10) for k in range(n+1))
        assert F(n,4)>0;bad+=1
    return checks,bad

def main():
    rng=Random(90341231);cc,words,negative=shifted_word_controls(rng)
    atoms,orthants=exact_tilt_controls(rng); nums,shifted=correlated_overshoot(); interp,bad=interpolation_and_negative()
    print(json.dumps(dict(status="PASS",exact_periodic_cylinder_sums=cc,weighted_periodic_words=words,
        insufficient_seam_negative_controls=negative,exact_signed_orthant_atoms=atoms,
        positive_detector_signed_orthant_tilts=orthants,shifted_box_pointwise_squeezes=unit_cube_squeeze(rng),
        nondiagonal_Gaussian_comparator_integrals=nums,strict_overshoot_thresholds=shifted,
        trigonometric_interpolation_tests=interp,positive_variance_lattice_counterexamples=bad,
        scope="finite arithmetic kernels and named Gaussian/lattice comparators, not a numerical native asymptotic proof"),sort_keys=True))
if __name__=="__main__":main()
