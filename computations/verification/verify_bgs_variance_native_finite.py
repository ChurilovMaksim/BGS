#!/usr/bin/env python3
"""Finite floating diagnostics for the literal native map through its nearby bare map.

The separation at tau=10^-80 is not resolved in double precision. An independent
uniform deterministic continuity bound is 100*tau*N^3 for each printed statistic.
See the accompanying derivation. No statistics beyond these dimensions are inferred.
"""
from decimal import Decimal
import json
from fractions import Fraction
import numpy as np


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def bare_matrix(n):
    x = np.arange(n, dtype=np.int64)
    y = x[:, None]
    inv8 = pow(8, -1, n)
    residue = (-inv8 * (3*y*y - 2*y*x + 3*x*x)) % n
    return np.exp(2j*np.pi*residue/n)/np.sqrt(n)


def anchored(theta):
    n = len(theta)
    period = np.r_[theta, theta + 1]
    near = 0.0
    total = 0.0
    for ell in range(1, n):
        gap = n*(period[ell:ell+n]-theta)
        near += 2*np.mean(np.maximum(1-gap, 0))
        if ell <= n//2:
            total += np.mean((gap-ell)**2)/(ell*ell)
    return float(total), float(near)


def fixed_band(theta):
    n = len(theta)
    m = np.arange((5*n+3)//4, 7*n//4+1)
    w = 16*np.maximum(0, 1-4*np.abs(m/n-1.5))**2
    z = np.mean(np.exp(2j*np.pi*m[:,None]*theta), axis=1)
    return float(np.sum(w*np.abs(z)**2))


results = []
for n in (7, 11, 23, 41, 47, 49, 71, 83, 101):
    M = bare_matrix(n)
    check(np.linalg.norm(M.conj().T@M-np.eye(n), ord=np.inf)<1e-11, "bare unitarity diagnostic")
    ev = np.linalg.eigvals(M)
    check(max(abs(abs(ev)-1))<1e-11, "bare eigenvalue moduli")
    theta = np.sort((np.angle(ev)/(2*np.pi)) % 1)
    a, q = anchored(theta)
    value = fixed_band(theta)
    ach = np.fft.fft(n*theta-np.arange(n))/n
    kernel = np.array([4*np.sum(np.sin(np.pi*i*np.arange(1,n//2+1)/n)**2
                                       /np.arange(1,n//2+1)**2)
                       for i in range(n)])
    check(abs(a-np.sum(abs(ach)**2*kernel))<1e-10, "index Fourier diagnostic")
    check(value <= 576*np.pi**2*a+1e-10 and value <= 18*np.pi**2*q+1e-10,
          "actual-format finite bounds")
    results.append(dict(N=n, bare_V=round(value,9), bare_A=round(a,9),
                        bare_unit_window_variance=round(q,9),
                        rigorous_coupling_difference_cap=str(Decimal("1e-78")*n**3)))
check(Fraction(1152,2)*Fraction(1,2)==288, "exact near variance coefficient before pi²")
print(json.dumps(results,sort_keys=True))
