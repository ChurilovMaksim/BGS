#!/usr/bin/env python3
"""Integer and rational replay for the index-seven cover certificate."""
import argparse
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
import runpy

DEFAULT_REPLAY = Path(__file__).with_name('even_pell_return_certificate.py')
S, I, B = (3,4,2,3), (1,0,0,1), (3,2,1,3)

def require(condition, name):
    if not condition:
        raise ValueError("certificate failed: " + name)

def mul(X, Y, d):
    a,b,c,e = X
    f,g,h,i = Y
    return ((a*f+b*h)%d,(a*g+b*i)%d,(c*f+e*h)%d,(c*g+e*i)%d)

def power(X, n, d):
    Y = I
    while n:
        if n % 2:
            Y = mul(Y, X, d)
        X = mul(X, X, d)
        n //= 2
    return Y

def bound_pi():
    def arctan(x, n):
        return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
    # alternating series and Machin's identity
    require(16*arctan(Q(1,5), 4)-4*arctan(Q(1,239), 3)>Q(6283,2000), '16*arctan(Q(1,5), 4)-4*arctan(Q(1,239), 3)>Q(6283,2000)')

def mass_bound(coeffs):
    # Each pair (a,b) is the Gaussian integer 4000*c. Round each modulus upward.
    D=10**8
    return sum(Q(1+isqrt((a*a+b*b)*D*D),4000*D) for a,b in coeffs.values())

def main(replay):
    for l in range(2):
        for k in range(2):
            x,y = 3*l+2*k,l+3*k
            require((x*y-l*k-l)%2==0, '(x*y-l*k-l)%2==0')
    bound_pi()
    e_lower=sum(Q(6,5)**j/factorial(j) for j in range(6))
    sqrt7_lower=Q(26457,10000)
    require(sqrt7_lower**2 < 7, 'sqrt7_lower**2 < 7')
    haar_mixed_lower=1-1/e_lower-Q(2,5)**3
    require(haar_mixed_lower>Q(634,1000), 'haar_mixed_lower>Q(634,1000)')
    require(haar_mixed_lower-Q(6,35)-Q(24,25)/sqrt7_lower>Q(1,10), 'haar_mixed_lower-Q(6,35)-Q(24,25)/sqrt7_lower>Q(1,10)')
    # Chord-angle conversion: (2*pi*4/25)^2 (1-1/112) > 1.
    require((2*Q(6283,2000)*Q(4,25))**2*Q(111,112)>1, '(2*Q(6283,2000)*Q(4,25))**2*Q(111,112)>1')
    coeffs=runpy.run_path(str(replay))['literal_coefficients']()
    mass=mass_bound(coeffs)
    require(mass<Q(1151,1000), 'mass<Q(1151,1000)')
    print('mass upper',mass, float(mass))
    u,v=1,0
    for r in range(1,1000):
        u,v=u+2*v,u+v
        if r%2==0 or r<3:
            continue
        L=7*u
        require((u%7==0)==(r%3==0), '(u%7==0)==(r%3==0)')
        T=(7 if r%3==0 else 3)*r
        require(power(S,T,L)==I, 'power(S,T,L)==I')
        divs=[t for t in range(1,T) if T%t==0]
        require(all(power(S,t,L)!=I for t in divs), 'all(power(S,t,L)!=I for t in divs)')
        if r not in {199,201,203,205}:
            continue
        lower=1-Q(T,L)-Q(T*u,10**80)*Q(1151,1000)/Q(6283,2000)
        tau_multiplier=(1-Q(T,L)-Q(91,500))*Q(6283,2000)/(Q(T*u,10**80)*Q(1151,1000))
        target={199:Q(9837,10000),201:Q(7765,10000),203:Q(4363,10000)}.get(r)
        if target is not None:
            require(lower>target, 'lower>target')
        factor={199:50,201:Q(36,10),203:Q(145,100)}.get(r)
        if factor is not None:
            require(tau_multiplier>factor, 'tau_multiplier>factor')
        print(r,'L=',L,'u mod 7=',u%7,'T=',T,'void lower=',float(lower),'tau / 1e-80 cap vs <.182=',float(tau_multiplier))

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--coefficient-replay', type=Path, default=DEFAULT_REPLAY)
    main(parser.parse_args().coefficient_replay)

