#!/usr/bin/env python3
"""Rational constants and a high-precision Weyl-mode diagnostic, not a dense eigensolve."""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import mpmath as mp
from replay_marked_energy_finite_all_time import native, need


def main():
    g=native()
    g1,g2=[sum((abs(a)+abs(b))*(abs(k)+abs(l))**p
                for (k,l),(a,b) in g.items()) for p in (1,2)]
    need(g1==Q(7491,1000) and g2==Q(51871,1000))
    need(g[(7,0)]==(Q(9,20),Q(0)))
    lower=Q(63,20)*Q(25,8)-10*(Q(15,2)*52+Q(15,2)**2/2)*Q(1,10**80)-Q(10*52,2*1025)
    upper=Q(22,7)*g1
    need(lower>9 and upper<24)
    mp.mp.dps=100
    tau=mp.mpf("1e-80")
    lam=3+2*mp.sqrt(2)
    rat=lambda q:mp.mpf(q.numerator)/q.denominator
    cases=[]
    for n in (1025,65537,100000000001):
        for r in (0,1,16,96,512):
            h=lam**(-r)
            # Normalized first variation in the coupling, at the exact
            # displacement. Weyl orthogonality has no aliasing here.
            mode_delta=sum((rat(a)**2+rat(b)**2) *
                           (2*mp.sin(mp.pi*h*(k/2-l/(2*mp.sqrt(2)))/n))**2
                           for (k,l),(a,b) in g.items())
            taylor=mp.sqrt(mode_delta)*n/h
            # Unitary Duhamel around identity controls the relative error
            # in replacing K_h−K_0 by iNτ(A_h−A_0), independently of h.
            # Uses the literal uniform norm bound ||A_h||≤sum|c|<2.
            relative=2*n*tau
            need(9<taylor*(1-relative)<=taylor*(1+relative)<24)
            cases.append({"N":n,"R":r,"scaled_mode_norm":mp.nstr(taylor,17),
                          "relative_Duhamel_error_bound":mp.nstr(relative,8)})
    print(json.dumps({"rational_lower":str(lower),"rational_upper":str(upper),
                      "cases":cases,"scope":"bounded-time Weyl-mode and Duhamel check only",
                      "sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}))


if __name__=="__main__":
    main()
