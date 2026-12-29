"""Finite rational-grid checks of the count cocycle and cyclic-factor phase.
The external AGL theorem and weak-limit compactness are analytic, not verified here.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
from random import Random
import cmath
from math import pi
import json


def main():
    rng=Random(20261229)
    intensity=0;additive=0;phase=0;rotation=0
    max_phase_error=0.
    for N in (3,5,7,9,21,41):
        for q in (2,3,7,13):
            P=N*q
            # Multiplicities are allowed in this finite count algebra.
            Y=[rng.randrange(P) for _ in range(N)]
            def count(start,length):
                return (length//P)*N+sum(0<=((v-start)%P)<length%P for v in Y)
            for L in (0,1,q,2*q+1,P-1,P,P+1,2*P+3):
                c=sum(count(X,L) for X in range(P))
                assert c==N*L
                assert Fraction(c,P)==Fraction(L,q)
                intensity+=1
            for _ in range(80):
                X=rng.randrange(P);L=rng.randrange(3*P);H=rng.randrange(3*P)
                c1=count(X,L);c2=count(X+L,H);c3=count(X,L+H)
                assert c1+c2==c3
                d=q*c3-(L+H)
                assert (q*c1-L)+(q*c2-H)==d
                assert d%q==(-(L+H))%q
                z=cmath.exp(2j*pi*(d%q)/q)
                target=cmath.exp(-2j*pi*((L+H)%q)/q)
                err=abs(z-target);max_phase_error=max(max_phase_error,err)
                assert err<1e-14
                additive+=1;phase+=1
                # Determinant phase of the finite spectrum under a physical
                # common-origin translation; no limit of this factor is assumed.
                old=sum(Y)%P;new=sum((v-X)%P for v in Y)%P
                assert (new-old)%P==(-N*X)%P
                rotation+=1
    print(json.dumps(dict(status='PASS',finite_intensity_equalities=intensity,
                          cocycle_additivity=additive,integer_phase_residues=phase,
                          determinant_phase_rotation=rotation,max_phase_error=max_phase_error),sort_keys=True))

if __name__=='__main__':
    main()
