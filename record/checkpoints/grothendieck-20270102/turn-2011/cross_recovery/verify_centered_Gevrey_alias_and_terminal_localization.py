import json
import math
import cmath
from fractions import Fraction
import numpy as np
from scipy.integrate import quad


def need(x, why):
    if not x:
        raise RuntimeError(why)


def integrate(f,a,b):
    return quad(lambda t:f(t).real,a,b,epsabs=1e-12,limit=400)[0]+1j*quad(lambda t:f(t).imag,a,b,epsabs=1e-12,limit=400)[0]


def contour_case(N,n):
    L=int(N**.9)
    r=.18
    t=.035
    # Analytic scalar model, centered at u=0, complex core coordinate.
    rho=N**-.2
    X=.4+1j*rho
    B=1+.002*cmath.sin(X)
    Q=.4+.003*cmath.cos(X)
    def f(u):
        return cmath.cos(B*u/2)**(2*L)*cmath.exp(1j*N*Q*u*u/2-2j*math.pi*N*n*u)
    visible=integrate(f,-r,r)
    horizontal=integrate(lambda x:f(x-1j*t),-r,r)
    left=integrate(lambda y:-1j*f(-r-1j*y),0,t)
    right=integrate(lambda y:-1j*f(r-1j*y),0,t)
    reconstructed=horizontal+left-right
    err=abs(visible-reconstructed)
    need(err<2e-10,'contour orientation and side terms')
    # Side terms really matter for hard central box.
    need(abs(left)+abs(right)>abs(horizontal)*10,'nonnegligible contour sides')
    return dict(N=N,n=n,L=L,real_abs=abs(visible),horizontal_abs=abs(horizontal),
                side_abs=abs(left)+abs(right),reconstruction_error=err)


def gaussian_strip_case():
    rng=np.random.default_rng(411)
    maxratio=0.
    count=0
    for _ in range(6000):
        w=rng.uniform(-math.pi,math.pi,size=3)+1j*rng.uniform(-.35,.35,size=3)
        c=np.mean(np.cos(w/2)**2)
        b=np.mean(np.cosh(w.imag))
        ratio=(abs(c)+abs(1-c))/b
        need(ratio<=1+1e-13,'complex cos/sin quadratic bound')
        maxratio=max(maxratio,float(ratio))
        count+=1
    return dict(cases=count,max_ratio=maxratio)


def tail_case(M,R):
    # Toy cyclic contractive Green recurrence w_{j+1}=a_j w_j+source.
    # This tests the truncating nonlinear date-dependence mechanism, not the native map.
    rng=np.random.default_rng(M)
    a0=.3
    a=a0+.04*rng.uniform(-1,1,size=M)
    src=np.zeros(M);src[0]=.07
    def fixed(aa):
        w=np.zeros(M)
        for _ in range(900):
            q=np.roll(aa*w+src,1)
            if np.max(np.abs(q-w))<1e-18:
                return q
            w=q
        raise RuntimeError('contraction convergence')
    w=fixed(a)
    d=np.minimum(np.arange(M),M-np.arange(M))
    core=d<=R
    # Use nonzero bare a0 outside core, truncate only perturbation.
    ar=np.where(core,a,a0)
    wr=fixed(ar)
    diff=np.abs(w-wr).sum()
    forcing=np.abs((a-ar)*w).sum()
    need(diff<=forcing/(1-.34)+1e-16,'contractive tail difference')
    return dict(M=M,R=R,tail=float(diff),omitted_forcing=float(forcing))


def exponents():
    b=Fraction(1,4);s=Fraction(6,5);K=Fraction(5,4);ap=Fraction(1,8)
    need((1+b)/s>1,'large alias domination')
    need(K/s>1,'high cutoff tail domination')
    need(K*(1-1/s)<Fraction(1,2),'weighted cutoff cost')
    need((1+b)/s>Fraction(1,2)+b,'moderate cancel domination')
    need(1-ap>Fraction(1,2)+b,'ring domination')
    return {k:str(v) for k,v in dict(b=b,s=s,K=K,large_alias=(1+b)/s,high_cutoff=K/s,
                                     cutoff_cost=K*(1-1/s),ring_margin=1-ap-Fraction(1,2)-b).items()}


print(json.dumps(dict(contours=[contour_case(N,n) for N in [101,201,401] for n in [1,2]],
                      complex_strip=gaussian_strip_case(),
                      localization=[tail_case(M,R) for M in [31,61,121] for R in [2,4,8,12]],
                      exponents=exponents(),scope='finite toy analytic contour and cyclic contraction, exact rational scaling; no native centered reconstruction'),indent=2))
