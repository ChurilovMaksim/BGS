"""Finite structural/numerical controls for uniform coherent dispersive proof.
No fixed finite test resolves a 1e-80 kick or proves its logarithmic-time bound.
The direct torus Gaussian and bare cat linear controls check the exact kernels;
actual nonlinear word estimates remain analytic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from cmath import exp as cexp
from math import erf, exp, log, pi, sqrt
from fractions import Fraction as F
from random import Random
import json
from pathlib import Path
import sys
import numpy as np


def packet(n):
    j=np.arange(n)
    g=sum(np.exp(-pi*(j+l*n)**2/n) for l in range(-4,5))
    return g/np.linalg.norm(g)


def weyl(n,k,v):
    a,b=k;j=np.arange(n)
    return np.exp(1j*pi*a*b/n+2j*pi*b*j/n)*v[(j+a)%n]


def poisson_decks(n,a,b):
    # Normalizing factor computed by k=0 deck sum; include all relevant decks.
    def s(a,b):
        val=0j
        for l in range(-5,6):
            d=a+l*n;ed=exp(-pi*d*d/(2*n))
            for r in range(-5,6):
                phase=(-1)**(b*l+r*d)
                val+=phase*ed*exp(-pi*(b-r*n)**2/(2*n))
        return val
    return s(a,b)/s(0,0)


def gaussian_decks(rng):
    exact=0;central=0;aliased=0;translation=0; max_full_err=0.;max_central_err=0.
    for n in (3,5,7,9,15,21,41,81,161,321,401):
        g=packet(n)
        for a,b in [(0,0),(n//4,n//4),(-n//4,n//4),(n,0),(0,n),(n,n),(-n-1,n-1)]+[(rng.randrange(-2*n,2*n),rng.randrange(-2*n,2*n)) for _ in range(125)]:
            v=weyl(n,(a,b),g);got=np.vdot(g,v);want=poisson_decks(n,a,b)
            assert abs(got-want)<5e-12,(n,a,b,got,want)
            max_full_err=max(max_full_err,abs(got-want));exact+=1
            if max(abs(a),abs(b))<=n//4:
                approx=exp(-pi*(a*a+b*b)/(2*n))
                assert abs(got-approx)<=20*exp(-pi*n/4)+5e-13
                max_central_err=max(max_central_err,abs(got-approx));central+=1
            else:aliased+=1
            u,vv=rng.randrange(n),rng.randrange(n)
            g2=weyl(n,(u,vv),g)
            # Exact commutator phase for displayed shift/modulation convention.
            phase=cexp(2j*pi*(a*vv-u*b)/n)
            assert abs(np.vdot(g2,weyl(n,(a,b),g2))-phase*got)<8e-12
            translation+=1
        # exhaust low-label boxes for modest n: this contains boundary regimes
        if n<=81:
            for a in range(-(n//4),n//4+1):
                for b in range(-(n//4),n//4+1):
                    got=np.vdot(g,weyl(n,(a,b),g))
                    approx=exp(-pi*(a*a+b*b)/(2*n))
                    assert abs(got-approx)<=20*exp(-pi*n/4)+5e-13
                    central+=1
    return {'exact_poisson_deck_checks':exact,'aliased_full_deck_checks':aliased,
            'unaliased_central_box_checks':central,'weyl_center_phase_checks':translation,
            'max_deck_error':max_full_err,'max_central_error_small_n':max_central_err}


def linear_slab(rng):
    # The bare hyperbolic map is in the actual positive cone; exact finite
    # singular values and shifted Gaussian slab probabilities, no Monte Carlo.
    S=np.array([[3.,4.],[2.,3.]])
    Sm=np.eye(2);count=0
    for m in range(1,16):
        Sm=Sm@S
        smax=np.linalg.svd(Sm,compute_uv=False)[0]
        assert smax>=.5*5**m
        R=5**(m/3)
        # from width <=6R/smax and density sqrt(2), use exact CDF.
        for shift in [0,R,-R,10*R,-10*R]+[rng.uniform(-20,20)*R for _ in range(50)]:
            lo=(shift-3*R)/smax;hi=(shift+3*R)/smax
            mass=(erf(sqrt(2*pi)*hi)-erf(sqrt(2*pi)*lo))/2
            assert 0<=mass<=min(1,sqrt(2)*(hi-lo))+1e-14
            assert mass<=12*sqrt(2)*R*5**(-m)+1e-14
            assert abs(R**2*(R*5**(-m))-1)<1e-12
            count+=1
    return {'shifted_gaussian_slab_controls':count}


def frame_incidence(rng):
    # Exact rational abstract consequence of the uniform M cap. This tests
    # the strengthened one-sided inequality, including pathological maps.
    count=0
    for n in (3,5,7,11):
        for k in (2,3,4):
            # all good row measures among n grid-angle labels.
            l=min(n,3)
            centers=n*n
            probs=[]
            for z in range(centers):
                slots=rng.sample(range(n),l)
                probs.append([F(1,l) if j in slots else F(0) for j in range(n)])
            assert all(sum(p)==1 and max(p)==F(1,l) for p in probs)
            mask=[]
            for x in range(centers):
                # arbitrary, deliberately many-to-one other endpoints.
                for _ in range(4):
                    zs=(x,*[rng.randrange(n) for _ in range(k-1)])
                    w=F(rng.randrange(1,5),4)
                    mask.append((zs,w))
            row=[F(0)]*centers
            value=F(0)
            for zs,w in mask:
                row[zs[0]]+=w
                ker=F(sum(prod([probs[zi][j] for zi in zs]) for j in range(n)),n)
                assert ker<=F(1,n*l**(k-1))
                value+=w*ker/n**k
            budget=max(row)/n**(k-1)
            assert value<=budget/l**(k-1)
            count += 1
    return {'exact_one_sided_uniform_incidence_controls':count}


def prod(xs):
    d=F(1)
    for x in xs:d*=x
    return d


def main():
    rng=Random(20261229)
    result={'torus_gaussian':gaussian_decks(rng),'slab':linear_slab(rng),'one_sided':frame_incidence(rng),'status':'PASS (finite controls only)'}
    text=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(text)
    else:print(text,end='')
if __name__=='__main__':main()
