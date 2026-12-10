#!/usr/bin/env python3
"""Independent finite diagnostics for support-efficient trace-revival tests."""
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import beta, gamma, jv, roots_legendre


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


def ft(alpha, u):
    v = (1+alpha)/2
    t = 2*math.pi*abs(u)
    return 1.0 if t == 0 else gamma(v+1)*(2/t)**v*jv(v, t)


def window(alpha, length, x):
    return np.maximum(0, 1-(x/length)**2)**(alpha/2)/(length*beta(.5,1+alpha/2))


def integrate_finite(fun, R=128):
    return sum(quad(fun, i, i+1, epsabs=4e-11)[0] for i in range(R))


def variance_profiles():
    results = []
    for alpha in (.25, .6, 1., 1.5, 2.):
        L = 1.7
        coefficient = gamma((1+alpha)/2)*gamma((3+alpha)/2)/math.pi**(1+alpha)
        v = (alpha+2)/(alpha+3)
        pert = lambda u: v*(ft(alpha,u)-ft(alpha+2,u))
        energy = integrate_finite(lambda s: 2*s**alpha*ft(alpha,s)**2)
        cross = integrate_finite(lambda s: 2*s**alpha*ft(alpha,s)*pert(s))
        energy_v = integrate_finite(lambda s: 2*s**alpha*pert(s)**2)
        mass = quad(lambda x: window(alpha,L,x),-L,L,epsabs=1e-11)[0]
        mom2 = quad(lambda x: x*x*window(alpha,L,x),-L,L,epsabs=1e-11)[0]
        need(abs(mass-1)<1e-9 and abs(mom2-L*L/(3+alpha))<1e-9, ("beta mass/moment",alpha))
        need(0 <= coefficient-energy < .005*coefficient and abs(cross)<.005*coefficient and energy_v>0,
             ("finite spectral diagnostics",alpha,coefficient,energy,cross,energy_v))
        results.append({"alpha": alpha,"coefficient": coefficient,"finite_cutoff":128,
                        "finite_energy":energy,"finite_cross":cross,"finite_perturbation_energy":energy_v,
                        "normalized_mass":mass,"second_moment":mom2})
    return results


def contrast(alpha, N, q, L, carrier):
    y = np.repeat(np.arange(N//q,dtype=float)*q,q)
    # A distinct perturbation of close clusters, not an actual kicked-map spectrum.
    y += np.tile(np.linspace(-.002,.002,q),N//q)
    k = N//q
    x = np.arange(32768)*N/32768
    delta = (y[:,None]-x+N/2)%N-N/2
    w = window(alpha,L,delta)
    Z = w.sum(axis=0)
    W = (w*np.exp(2j*np.pi*carrier*delta)).sum(axis=0)
    a = ft(alpha,L*carrier)
    root = np.exp(2j*np.pi*k*x/N)
    trace = abs(np.exp(2j*np.pi*k*y/N).mean())
    fourier = abs(np.mean((W-a)*root))
    expected = trace*abs(ft(alpha,L*(k/N-carrier)))
    psi = (np.minimum(abs(W-a),1+abs(a))+np.maximum(1-Z,0)).mean()
    ordinary = np.maximum(1-Z,0).mean()
    need(abs(Z.mean()-1)<2e-6 and abs(fourier-expected)<2e-6 and psi+2e-6>=expected,
         ("periodization",alpha,N,q,L,carrier))
    need(ordinary+2e-6>=trace*abs(ft(alpha,L*k/N))/2, "unmodulated positivity")
    return {"alpha":alpha,"N":N,"q":q,"k":k,"L":L,"carrier":carrier,"trace":trace,
            "actual_fourier":fourier,"expected_fourier":expected,"bounded_modulated_average":psi,
            "bounded_plain_average":ordinary,"mean":float(Z.mean())}


def sine_resolvent_controls():
    g, wg = roots_legendre(272)
    rows = []
    last = -1.
    for L in (.5, 1., 2., 4., 8.):
        x, weights = L*g, L*wg
        root = np.sqrt(weights)
        K = np.sinc(x[:,None]-x[None,:])**2 * root[:,None]*root[None,:]
        T = np.eye(len(x))-K
        v = np.linalg.solve(T,root)
        candidate = 1/(v@root)
        semi = window(1.,L,x)*root
        semi /= semi@root
        semi_variance = semi@(T@semi)
        lower = 1/(math.pi*(L+1/(2*math.pi)))**2
        upper = 1/(math.pi*L)**2
        need(lower-5e-8 < candidate < semi_variance < upper+5e-8, ("finite sine resolvent",L))
        scaled = L*L*candidate
        need(scaled > last, "finite scale monotonicity")
        last = scaled
        rows.append({"L":L,"approximate_optimum":candidate,"approximate_semicircle_variance":semi_variance,
                     "exact_lower":lower,"exact_upper":upper,"scaled_optimum_diagnostic":scaled})
    return rows


def exact_guards():
    # J_1(9/5) is an alternating decreasing series. Its order-3 lower bound exceeds .58.
    x=Q(9,10)
    s=sum((-1)**j*x**(2*j+1)/(math.factorial(j)*math.factorial(j+1)) for j in range(4))
    need(s>Q(29,50), "short Bessel guard")
    need(Q(1,2)-Q(10000,2*31415)>Q(3408,10000), "rational gap with pi>3.1415")
    return {"bessel_1p8_lower": str(s),"finite_necessary_coefficient_upper":"50/29"}


if __name__ == "__main__":
    print(json.dumps({"scope":"numerical integration and periodized spectra controls; exact rational constants are separate",
      "profiles":variance_profiles(),
      "finite_origin_controls":[contrast(a,48,q,6.,c) for a,q,c in
         [(1.,2,.5),(1.,3,1/3),(.6,4,.25),(1.5,3,1/3),(2.,3,.30)]],
      "exact_guards":exact_guards(), "sine_resolvent_controls":sine_resolvent_controls(),
      "self_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},sort_keys=True))
