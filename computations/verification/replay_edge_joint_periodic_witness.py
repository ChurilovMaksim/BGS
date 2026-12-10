#!/usr/bin/env python3
"""Exact arithmetic controls for the two physical periodic witness vectors."""
from fractions import Fraction as Q
import json

def need(ok, what):
    if not ok:
        raise ArithmeticError(what)

def atan_bracket(x, n):
    s = sum(((-1)**j * x**(2*j+1) / (2*j+1) for j in range(n)), Q(0))
    t = s + (-1)**n * x**(2*n+1) / (2*n+1)
    return min(s,t), max(s,t)

def main():
    a,b = atan_bracket(Q(1,5), 16)
    c,d = atan_bracket(Q(1,239), 8)
    pi_lo,pi_hi = 16*a-4*d,16*b-4*c
    srlo,srhi = Q(141421356237,10**11),Q(141421356238,10**11)
    need(srlo**2 < 2 < srhi**2, 'sqrt(2) outward enclosure')
    q,p = 2,1
    qq,pp = (3*q+4*p)%8, (2*q+3*p)%8
    need((qq,pp)==(2,7) and ((3*qq+4*pp)%8,(2*qq+3*pp)%8)==(2,1), 'two-cycle')
    # q angular argument pi/2. Derivatives r' in the angular coordinate.
    r,rprime,rs,rps = 1,-8,1,8
    z,zp = Q(-3,10), Q(2,5)  # coefficients of sqrt(2)
    rat = 7+Q(rprime,10)+Q(rprime,100)
    radical = (rps*z-rs*zp)/100
    need((rat,radical)==(Q(153,25),Q(-7,250)), 'literal midpoint signed jet')
    bare_lo,bare_hi = pi_lo*(rat+radical*srhi),pi_hi*(rat+radical*srlo)
    need(Q(191,10)<bare_lo<bare_hi<Q(1911,100),'outward orbit average bounds')
    tau=Q(1,10**80)
    perturbation = 3000*(10**14+400/(2*pi_lo))*tau
    need(perturbation<10**18*tau,'physical orbit perturbation')
    sin_from_orbit=bare_lo-perturbation-Q(41**3,6)*tau**2
    nu_normalized=Q(41**3,6)*tau**2
    det_lo=100*sin_from_orbit-nu_normalized*Q(41**2,2)
    need(det_lo>1799,'fixed-coupling scaled determinant')
    lo_cos=106-Q(19**2,2)+Q(41**4,24)*tau**2
    need(lo_cos < -74,'separated cosine lower-side orbit')
    print(json.dumps(dict(status='PASS',bare_mean_outward=['19.100','19.110'],physical_sin_mean_floor=18,normalized_periodic_determinant_floor=1799,cosine_cycle_mean_upper=-74,
                         exact_bare_coefficients=[str(rat),str(radical)],
                         non_claim='The analytical Gibbs and semiclassical laws are not obtained by this replay.'),indent=2))
if __name__=='__main__': main()
