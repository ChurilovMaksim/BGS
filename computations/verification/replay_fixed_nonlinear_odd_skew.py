#!/usr/bin/env python3
"""Exact finite controls: inversion on each cycle, all residue traces, and full tent statistic.
Phase cancellation and the asymptotic law are proved analytically, not numerically.
"""
from collections import Counter
from fractions import Fraction


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def valuation(k, p):
    v = 0
    while k % p == 0:
        k //= p
        v += 1
    return v


def orbit_cycle_profile(q):
    N = q*q
    orbit = [-1]*N
    lengths = Counter()
    for start in range(N):
        if orbit[start] >= 0:
            continue
        j = start
        length = 0
        while orbit[j] < 0:
            orbit[j] = start
            x, y = divmod(j, q)
            j = ((x+4*y)%q)*q+(4*x+17*y)%q
            length += 1
        require(j == start, 'not a closed permutation cycle')
        lengths[length] += 1
    for j in range(N):
        x, y = divmod(j, q)
        require(orbit[j] == orbit[(-x%q)*q+(-y%q)], 'inversion did not preserve cycle')
    require(sum(k*c for k,c in lengths.items()) == N, 'dimension')
    return lengths


def main():
    p = 7
    expected = [Fraction(96274816,5764801), Fraction(3804324611321600,33232930569601),
                Fraction(153714297935857937241216,191581231380566414401)]
    for n in range(1,4):
        q = p**n
        N = q*q
        T = 8*p**(n-1)
        lengths = orbit_cycle_profile(q)
        require(max(lengths)==T, 'period mismatch')
        traces = [sum(k*c for k,c in lengths.items() if m%k==0) for m in range(T)]
        for m,t in enumerate(traces):
            want=N if m==0 else (1 if m%8 else p**(2*min(n,1+valuation(m//8,p))))
            require(t==want, 'full trace law')
        # Integer polynomial for 16(1-4|m/N-3/2|)_+^2 times squared trace / N^2.
        s = 0
        for m in range((5*N)//4+1, (7*N)//4+1):
            z = max(0,N-abs(4*m-6*N))
            s += 16*z*z*traces[m%T]**2
        V=Fraction(s,N**4)
        require(V==expected[n-1], 'full weighted scalar mismatch')
        print(f'q={q}; cycles={dict(sorted(lengths.items()))}; T={T}; V={V}')
    # Rational-only exact computation for the limiting coefficient.
    w0=(1-Fraction(1,p**4))/(1-Fraction(1,p**3))
    require(w0==Fraction(400,399) and Fraction(p,8)*w0*Fraction(8,3)==Fraction(400,171),
            'limit constant')
    print('PASS: exact inversion of all finite cycles and full clock traces; V_N/q -> 400/171')


if __name__ == '__main__':
    main()
