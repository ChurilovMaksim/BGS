"""Finite radial, trimmed and two-scale controls; never an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import cmath
import json
import math
import random
from fractions import Fraction


def run():
    rng=random.Random(631225)
    schur=trims=integral=minor=score=critical=character=0
    worst=0.
    # Exact rational cross-multiplied hyperbolic residual and Schur prefix budget.
    for den in range(2,34):
        for i in range(1,den):
            B=Fraction(i,den)
            for j in range(i+1):
                a=Fraction(j,den)
                c=(B-a)/(1-a*B)
                assert (a+c)/(1+a*c)==B and 0<=c<1
                assert (1-a)*(1-c)*(1+B)==(1+a)*(1+c)*(1-B)
                schur+=1
    # Finite Jensen and subset-capping inequalities over rational inputs.
    for n in range(2,35):
        for _ in range(15):
            values=sorted(Fraction(rng.randrange(100),rng.randrange(1,11)) for _ in range(n))
            k=rng.randrange(1,n)
            T=values[k-1]
            trim=sum(values[:k],Fraction())/n
            eq=sum((min(x,T) for x in values),Fraction())/n-Fraction(n-k,n)*T
            assert trim==eq
            trial=[values[i] for i in rng.sample(range(n),k)]
            assert sum(trial,Fraction())/n>=eq
            trims+=1
    for K in range(1,29):
        for u in (0.25,1.3,3.8):
            N=100*K
            r=math.exp(-u/N)
            T=sum(r**(2*j) for j in range(K))
            assert abs((1-r*r)*T/(1+r**K)**2-math.tanh(K*u/(2*N)))<3e-15
            for _ in range(20):
                phi=rng.uniform(-math.pi,math.pi)
                z=cmath.exp(1j*phi)
                value=(1-r*r)/abs(1-r*z)**2
                bound=(1-r*r)*abs(sum((r*z)**j for j in range(K)))**2/(1+r**K)**2
                assert value+1e-12>=bound
                minor+=1
    a,b=.3,1.7
    for N in (11,53,201):
        for theta in (0,.001,.1,.4,1.7,3.14):
            # Differentiating the exact circle log factor; unstable near zero
            # is avoided by a hyperbolic/sine representation in both columns.
            def logpart(u):
                return math.log(math.sinh(u/(2*N))**2+math.sin(theta/2)**2)
            for u in (b-a,b,b+a):
                eps=3e-5
                dx=(logpart(u+eps)-logpart(u-eps))/(2*eps)
                rhs=math.sinh(u/N)/(2*N*(math.sinh(u/(2*N))**2+math.sin(theta/2)**2))
                assert abs(dx-rhs)<5e-9
                integral+=1
    for k in (1,3,7):
        n=4096
        for r in (.62,.83):
            for amp in (.32,.81):
                for g in (lambda x:min(x,1), lambda x:1-math.exp(-.6*x),lambda x:math.sqrt(x/(1+x))):
                    obs=ref=0.
                    for j in range(n):
                        z=cmath.exp(2j*math.pi*(j+.5)/n)
                        v=(r*z)**k*((r*z-amp)/(1-amp*r*z))
                        obs+=g(((1+v)/(1-v)).real)
                        ref+=g((1-r**(2*k))/abs(1-r**k*z)**2)
                    assert (obs-ref)/n>=-2e-6
                    score+=1
    for q in (.01,.08,.2,.4,.7,.9,.95):
        y=lambda x: a*b/math.sin(math.pi*x)**2
        n=12000
        trimmed=(q/n)*sum(y(.5-q/2+q*(i+.5)/n) for i in range(n))
        exact=2*a*b/math.pi*math.tan(math.pi*q/2)
        err=abs(trimmed-exact)
        assert err<1e-5*max(1,exact)
        worst=max(worst,err)
        trims+=1
    # Exact Fourier-character independence controls for a single common origin.
    for ell in (6,15,51,192):
        for x in range(-5,6):
            for y in range(-5,6):
                assert ((x+ell*y)==0)==(x==0 and y==0)
                character+=1
    # Coarse and fast grids, with NO stochastic independence in these fixtures.
    def Q(T,v):
        sn=math.sin(math.pi*v)**2
        a1=math.sinh(a/T)*math.sinh(b/T)
        b1=math.sinh((b-a)/(2*T))**2
        return math.log1p(a1/(b1+sn))
    for ell in (50,100,250,600):
        G=21
        T=ell**2
        N=G*T
        J=G*ell
        for j in range(18):
            v=(.18+.64*((j+.371)/18))
            v2=(ell*v)%1
            if min(abs(math.sin(math.pi*v2)),abs(math.cos(math.pi*v2)))<.2: continue
            for delta in (0,.5):
                dominant=T*(T-ell)*Q(T,v+delta/ell)/(a*b)
                secondary=T*Q(ell,v2+delta)/(a*b)
                expected=(1-1/ell)/(math.sin(math.pi*(v+delta/ell))**2)+1/(math.sin(math.pi*(v2+delta))**2)
                edge=min(abs(math.sin(math.pi*(v2+delta))),abs(math.sin(math.pi*(v+delta/ell))))
                # The profile's finite Taylor error has inverse fourth power
                # of the angle cutoff, not a phase-independent O(1) bound.
                assert abs(dominant+secondary-expected)*edge**4<3/ell**2
                critical+=1
    return dict(exact_schur_scalar_steps=schur,exact_and_quadrature_trim_checks=trims,
                poisson_profile_derivatives=integral,finite_poisson_minorants=minor,
                full_circle_concave_comparisons=score,common_origin_characters=character,
                critical_moving_grid_profiles=critical,max_trim_quadrature_error=worst)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
