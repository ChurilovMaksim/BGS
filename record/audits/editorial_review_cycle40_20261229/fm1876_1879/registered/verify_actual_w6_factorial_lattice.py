#!/usr/bin/env python3
"""Finite arithmetic, Fourier and counterexample checks for TRACE-1879.
No black-box access to individual physical W6 monodromies is assumed; synthetic
finite orbit tests check identities, not the pre-existing analytic W6 estimates.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import cmath
import itertools
from fractions import Fraction as F
import math
import random

TAU = 2*math.pi

def qkernel(s, t):
    h = math.sinh(s)
    c1 = 2*math.sinh(s/2)**2
    omcos = 2*math.sin(t/2)**2
    return 2*h*c1*(3+c1-omcos)/((c1+omcos)*(2*h*h+omcos))

def poisson(s, t):
    return math.sinh(s)/(2*math.sinh(s/2)**2 + 2*math.sin(t/2)**2)

def cdf(s, y, N):
    t = y/N
    w = math.floor(t+.5)
    z = math.pi*(t-w)
    return w+math.atan2(math.sin(z), math.tanh(s/2)*math.cos(z))/math.pi

def smooth_indicator(y, I, N, a):
    f = lambda s: cdf(s, y-I[0], N)-cdf(s, y-I[1], N)
    return 2*f(a/N)-f(2*a/N)

def indicator(y,I,N):
    return 0 <= (y-I[0]) % N < I[1]-I[0]

def endpoint_H(N,a,d):
    # log |1 - exp((-j*a+2*pi*i*d)/N)|, stable even when 1-exp(-j*a/N)
    # rounds to zero. hypot rather than squaring handles subnormal scales.
    def term(j):
        s = j*a/N
        return math.log(math.hypot(-math.expm1(-s),2*math.exp(-s/2)*math.sin(math.pi*d/N)))
    return -4*term(2)+4*term(3)-term(4)

def sigma(N,a,I,J):
    return sum(s*t*endpoint_H(N,a,v-w)
               for s,v in zip((-1,1),I) for t,w in zip((-1,1),J))/(2*math.pi**2)

def A(N,a,I,m):
    h = 2*math.exp(-a*m/N)-math.exp(-2*a*m/N)
    e = lambda u: cmath.exp(-TAU*1j*m*u/N)
    return h*(e(I[1])-e(I[0]))/(-TAU*1j*m)

def partitions(items):
    if not items:
        yield []
        return
    i,*rest = items
    for p in partitions(rest):
        yield [[i]]+p
        for j in range(len(p)):
            yield p[:j]+[[i]+p[j]]+p[j+1:]

def check_blocks():
    # Finite literal-shaped two-eigenvalue monodromies, with proper repeats
    # and shared orbit labels. Fractions make the real fixture exact.
    orbits=[(d,F((-1)**i*(i+1),31),F(1,53+i)) for i,d in enumerate((1,1,2,2,3,4))]
    b=lambda g,m: (g[0]*(g[1]**(m//g[0])+g[2]**(m//g[0]))) if m%g[0]==0 else 0
    for clocks in ((1,1,2),(2,2,4,4),(1,2,3,4,4),(2,3,4,6)):
        direct=sum(math.prod(b(g,m) for g,m in zip(assignment,clocks)) for assignment in itertools.permutations(orbits,len(clocks)))
        inv=0
        for p in partitions(list(range(len(clocks)))):
            factors=[]
            for block in p:
                blocksum=sum(math.prod(b(g,clocks[i]) for i in block) for g in orbits)
                factors.append((-1)**(len(block)-1)*math.factorial(len(block)-1)*blocksum)
            inv+=math.prod(factors)
        assert direct==inv, (clocks,direct,inv)
    # Cubic log remainder in a finite non-Gaussian, complex-coupling example.
    R=random.Random(1879)
    z=[R.uniform(-.7,.7)/50 for _ in range(90)]
    for t in (1.3j,-.4+2j,1.1-.3j):
        vs=[t*y for y in z]
        product=math.prod(1+v for v in vs)
        e=sum(cmath.log(1+v)-v+v*v/2 for v in vs)
        assert abs(e)<=sum(abs(v)**3 for v in vs)
        check=cmath.exp(sum(vs)-sum(v*v for v in vs)/2+e)
        assert abs(product-check)<2e-13

def check_kernel():
    # Exact numerator on all listed rational inputs.
    for h,c,x in itertools.product((F(0),F(1,3),F(11,7)),(F(1),F(101,100),F(3)),(F(-1),F(-2,3),F(0),F(1))):
        lhs=2*h*(2*c*c-1-x)-2*h*c*(c-x)
        assert lhs==2*h*(c-1)*(c+1+x) and lhs>=0
    for s,t in itertools.product((.001,.03,.2,.9),(.0,.003,.4,1.1,2.4,math.pi)):
        q=qkernel(s,t)
        ref=2*poisson(s,t)-poisson(2*s,t)
        assert q>=0 and abs(ref-q)<1e-11*max(1,q)
    # Double Fourier representation of reference covariance: includes identical,
    # neighboring, overlapping, degenerate, and negative-branch intervals.
    for I,J in itertools.product(((-.7,.13),(.13,1.1),(0.,.04),(.13,.13)),repeat=2):
        N,a=17,.21
        direct=2*sum(m*(A(N,a,I,m)*A(N,a,J,m).conjugate()).real for m in range(1,4600))
        assert abs(direct-sigma(N,a,I,J))<3e-13, (I,J,direct,sigma(N,a,I,J))
    # Coalescing endpoints a^beta + widths far below 1/N (including 1e-288):
    # exact cancellation of the common log N, expected off-diagonal 1-beta.
    N=41
    for a in (1e-25,1e-80,1e-288):
        S=-math.log(a)
        for beta in (.25,.5,.75,1,1.3):
            # For beta>1 this may underflow safely to a coincident endpoint.
            d=a**beta
            actual=(endpoint_H(N,a,0)-endpoint_H(N,a,d))/S
            assert abs(actual-(1-min(1,beta)))<3.0/S,(a,beta,actual)

def check_thin_slit():
    G=lambda y: 4*math.log(math.hypot(1,math.pi*y))-4*math.log(math.hypot(1,TAU*y/3))+math.log(math.hypot(1,math.pi*y/2))
    N=41
    for a,l in ((1e-14,1e-22),(1e-14,3e-14),(1e-35,3.2e-8),(1e-190,1e-100),(1e-281,.001)):
        cov=sigma(N,a,(0,l),(0,l))
        assert abs(cov*math.pi**2-G(l/a))<1e-8+8*(a+l)/N
    for q in (1e3,1e7,1e19):
        assert abs(G(q)-math.log((81*math.pi/32)*q))<2/q**2+1e-12
    # Sign and nonlattice necessity of the shrinking-window assumption:
    # Triply degenerate points carry an arbitrary count phase, but the
    # short-window phase is atypical (as expected even without repulsion).
    for N in (3,17):
        for l in (.01,.1):
            t=-.2+1.12j
            sharp_mean=(1-l/N)+l/N*cmath.exp(t*N)
            assert abs(sharp_mean-1)<=abs(t)*l
    # Counterexample to a spectral-law-free positive-real Laplace upgrade,
    # even with l_N=1/N: all N levels at one point.
    N=100; l=1/N
    assert (l/N)*math.exp(.25*N)>1e6

def check_lattice():
    N=9; L=.45; I=(-.03,L-.03)
    # Deliberately nonuniversal spectra, including full multiplicity.
    spectra=([0.0]*N,list(range(N)),[.04,.04,.11, .13, 1.4,3.8,5.1,7.3,8.9])
    ngrid=3200
    max_ratio=0.0
    for eig in spectra:
        for a in (.06,.015,.003):
            errors={k:0. for k in (1,8,64)}
            for q in range(ngrid):
                x=N*(q+.371)/ngrid
                count=sum(indicator(y-x,I,N) for y in eig)
                C=sum(smooth_indicator(y-x,I,N,a) for y in eig)
                for k in errors:
                    v=TAU*k
                    phase=cmath.exp(1j*v*(C-L)); target=cmath.exp(-1j*v*L)
                    assert abs(cmath.exp(1j*v*(count-L))-target)<2e-12
                    errors[k]+=abs(phase-target)/ngrid
            for k,err in errors.items():
                ratio=err/(a*(TAU*k)**(1/3))
                assert ratio<3.2,(eig,a,k,ratio)
                max_ratio=max(max_ratio,ratio)
    # Half of a reciprocal harmonic does NOT cancel for odd full multiplicity:
    # there are two positive-measure x intervals with phases exactly opposite.
    counts=[sum(indicator(y-x,I,N) for y in spectra[0]) for x in (-.11,1.8)]
    assert set(counts)=={0,N}
    assert abs(cmath.exp(1j*math.pi*counts[0])-cmath.exp(1j*math.pi*counts[1]))>1.99
    # L1 sharp lattice cannot in general be replaced by Linfty: at an isolated
    # jump, smooth1 approaches 1/2, and the difference of the phases tends to 2.
    for a in (.006,.0006):
        half=smooth_indicator(I[0],I,N,a)
        assert abs(cmath.exp(1j*TAU*half)-1)>1.99
    print(f"max finite cubic-tail L1 ratio = {max_ratio:.6f}; nonlattice and Linfty upgrades rejected")

if __name__=="__main__":
    check_blocks(); check_kernel(); check_lattice(); check_thin_slit()
    print("PASS: exact finite Möbius/repeat algebra, Q numerator, Fourier covariance, moving endpoints, thin-slit crossover constant, sharp lattice and counterexamples")
