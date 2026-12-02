#!/usr/bin/env python3
"""Finite exact check of affine Weyl marker and odd-Pell conventions.

Arithmetic: Python integers and Fraction, no floating point, matrix
diagonalization, special library, or asymptotic inference. Fourier indices
may be larger than the finite modulus in this purely affine check.
"""
from fractions import Fraction as Q
from itertools import product
import json


def require(condition, context):
    if not condition:
        raise ValueError(f"exact affine marker replay failed: {context}")


def phase(q_out, q_in):
    return -(3*q_out*q_out-2*q_out*q_in+3*q_in*q_in)/8


def direct(q_out, q_in, k, ell, N):
    shift=Q(ell,N)
    return k*(q_out+shift/2)+N*(phase(q_out+shift,q_in)-phase(q_out,q_in))


def affine(q_out, q_in, k, ell, N):
    return (k-Q(3*ell,4))*q_out+Q(ell,4)*q_in+Q(k*ell,2*N)-Q(3*ell*ell,8*N)


def mat_mul(a,b):
    return tuple(sum(a[2*i+j]*b[2*j+k] for j in range(2))
                 for i in range(2) for k in range(2))


def mat_power(a,n):
    r=(1,0,0,1)
    for _ in range(n):
        r=mat_mul(r,a)
    return r


def run():
    points=((Q(0),Q(0)),(Q(2,11),Q(-7,9)),(Q(-8,5),Q(12,7)))
    decks=((-2,-1),(-1,3),(0,0),(0,1),(1,0),(2,-3))
    affine_checks=deck_checks=midpoint_checks=return_checks=0
    for q_out,q_in in points:
        for N in (3,7,41,239,577,1393):
            labels=(-N-7,-15,-2,-1,0,1,2,15,N+7)
            for k,ell in product(labels,repeat=2):
                base=direct(q_out,q_in,k,ell,N)
                require(base == affine(q_out, q_in, k, ell, N), ("affine", q_out, q_in, k, ell, N))
                affine_checks+=1
                for b,d in decks:
                    a,c=3*b-4*d,-2*b+3*d
                    require(direct(q_out+a, q_in+b, k, ell, N)-base == k*a+ell*c, ("deck", k, ell, N, b, d))
                    deck_checks+=1
                # Ordinary midpoint vs. modular half: equality modulo integer turns.
                inv2=pow(2,-1,N)
                require((Q(k*ell*inv2,N)-Q(k*ell,2*N)-Q(k*ell,2)).denominator == 1, ("midpoint", k, ell, N))
                midpoint_checks+=1

    S=(3,4,2,3)
    u,v=1,0
    for s in range(1,64):
        u,v=u+2*v,u+v
        if s%2==0 or s==1:
            continue
        require(u*u-2*v*v == -1, ("Pell norm", s, u, v))
        require(all((a-b)%u == 0 for a,b in zip(mat_power(S,s),(1,0,0,1))), ("Pell return", s, u))
        return_checks+=1

    return {
        "exact_affine_checks":affine_checks,
        "exact_deck_checks":deck_checks,
        "exact_midpoint_checks":midpoint_checks,
        "exact_pell_return_checks":return_checks,
        "asymptotic_claim_tested":False,
    }


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
