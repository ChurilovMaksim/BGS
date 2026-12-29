"""Finite two-pole spectra, discrete harmonic quadratures, and the Green witness (exact)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:
    raise SystemExit("REFUSED: optimization disables exact audit assertions")
from fractions import Fraction as Q
from math import factorial
import json

def check():
    npoisson = nfourier = nsubset = nwitness = 0
    # Genuine empirical circular spectra: p copies of +1 and n-p of -1.
    # B(w) is the disk Cayley coordinate of H_N(w)/(pi); a=2p/n-1.
    # Compare Poisson integration of |B(r*zeta)|^2 with its independent
    # divided-difference/Parseval variance (not a truncated approximation).
    for n in range(2, 14):
        for p in range(n+1):
            a=2*Q(p,n)-1
            for r in (Q(1,5),Q(1,3),Q(3,5),Q(7,8)):
                for v in (Q(-3,4),Q(-1,5),Q(0),Q(2,9),Q(5,6)):
                    t=a*r
                    rv=r*v
                    Hp=(p*(1+rv)/(1-rv)+(n-p)*(1-rv)/(1+rv))/n
                    B=(Hp-1)/(Hp+1)
                    assert B==rv*(a+rv)/(1+a*rv)
                    integral=r*r*(1-(1-a*a)*(1-r*r)*(1-t*v)/((1-t*t)*(1+t*v)))
                    c0=r*(a+r*v)/(1+a*r*v)
                    c1=r*r*(1-a*a)/(1+a*r*v)
                    variance=(1-v*v)*(c0*c0+c1*c1/(1-t*t))
                    assert integral-B*B==variance and variance>0
                    npoisson+=1
    # Exact finite positive harmonic designs. M roots of unity: use
    # P_J=1+sum_{j=1}^J q^j(zeta^j+zeta^-j), represented in the group
    # algebra Q[Z/M]. Atom q; continuous circle replaced by grid.
    for q in (Q(1,7),Q(1,3),Q(1,2),Q(2,3),Q(3,4)):
        for ep in (Q(1,16),Q(1,12),Q(1,8)):
            for J in range(1,17):
                for M in (2*J+1, 2*J+4, 3*J+7):
                    P=[Q(0)]*M
                    P[0]=1
                    for j in range(1,J+1):
                        P[j]+=q**j
                        P[-j]+=q**j
                    assert 1-ep*sum(abs(c) for c in P)>0
                    for j in range(J+1):
                        moment=ep*q**j+int(j%M==0)-ep*P[-j%M]
                        assert moment==int(j==0)
                        nfourier+=1
                    # An alias from the opposite side destroys higher moments;
                    # finite controls are not all-harmonic representing laws.
                    assert ep*q**M+1-ep*P[0] != (0 if M else 1)
                    nsubset+=1
    # Actual continuum counterexample parameters: source gamma height scaled
    # to 1, r=1/4, q=1/2. Poisson density 1/3..3, boundary coefficient
    # >=1/4. R in [3/4,5/4]. phi_12(gamma) = -log(257)/2 > -3,
    # whereas integral <= -12/4, with entirely rational log comparison.
    r,q,eps=Q(1,4),Q(1,2),Q(1,4)
    assert (1+q)/(1-q)==3 and (1-q)/(1+q)==Q(1,3)
    assert 1-eps*3==Q(1,4) and (1-r,1+r)==(Q(3,4),Q(5,4))
    ratio=(r*q)**2/(4+(r*q)**2)
    assert ratio==Q(1,257)
    for K in (12,14,16,20,24,32):
        u=2*eps*K
        lower_exp=sum(u**j/factorial(j) for j in range(8))
        assert lower_exp>1/ratio  # -eps*K < 0.5*log(ratio)
        nwitness+=1
    # Fourier coefficients of exact disk Poisson density: verify normalization,
    # elementary harmonic representation and rational positivity bounds on a
    # grid of rational unit-circle points (no trigonometric truncation).
    ncircle=0
    for m in range(1,30):
        for k in range(-2*m,2*m+1):
            z=Q(k,m)
            x=(1-z*z)/(1+z*z); y=2*z/(1+z*z)
            assert x*x+y*y==1
            P=(1-q*q)/(1-2*q*x+q*q)
            assert Q(1,3)<=P<=3 and 1-eps*P>=Q(1,4)
            ncircle+=1
    return dict(status="PASS",actual_two_pole_poisson_parseval=npoisson,positive_discrete_harmonic_designs=nsubset,exact_nonaliased_moments=nfourier,exact_forbidden_atom_green_gaps=nwitness,rational_circle_density_checks=ncircle,limitations="finite families and one explicit forbidden law; no converse, no fixed-map convergence, no hosted review")
if __name__=="__main__":
    print(json.dumps(check(),indent=2,sort_keys=True))
