"""Finite exact kernels and explicit numerical controls for TRACE-2031.

The native weak sine law and the analytic comparison are not finite checks.
Closed paths and matrix powers below use Gaussian integer pairs exactly.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, log1p, prod

Z = (0, 0)
O = (1, 0)
ROOT = (O, (0, 1), (-1, 0), (0, -1))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])


def bar(x):
    return (x[0], -x[1])


def total(xs):
    a = Z
    for b in xs:
        a = add(a, b)
    return a


def mm(a, b):
    return [[total(mul(x,y) for x,y in zip(row,col)) for col in zip(*b)]
            for row in a]


def opening_checks():
    n = 3
    v = [1,2,-1]
    h = [[mul(ROOT[i], (6*int(i == j)-2*v[i]*v[j],0))
          for j in range(n)] for i in range(n)]
    # h/6 is a dense complex unitary, not a phase-averaged ensemble.
    adj = [[bar(h[j][i]) for j in range(n)] for i in range(n)]
    assert mm(h,adj) == [[(36*int(i==j),0) for j in range(n)] for i in range(n)]
    path_cases = nonreal = 0
    for m in range(1,7):
        coeff = {}
        for word in product(range(n),repeat=m):
            phase_exponents = tuple(word.count(k) for k in range(n))
            a = O
            for i,j in zip(word, (*word[1:],word[0])):
                a = mul(a,h[i][j])
            coeff[phase_exponents] = add(coeff.get(phase_exponents,Z),a)
        tr = []
        for mask in range(1<<n):
            selected = [k for k in range(n) if mask>>k & 1]
            projected = total(a for degree,a in coeff.items()
                              if all(degree[k] == 0 for k in selected))
            # Compare an independent principal-minor matrix-power calculation.
            keep = [k for k in range(n) if k not in selected]
            b = [[h[i][j] for j in keep] for i in keep]
            power = [[(int(i==j),0) for j in keep] for i in keep]
            for _ in range(m):
                power = mm(power,b)
            value = total(power[i][i] for i in range(len(keep)))
            assert projected == value
            tr.append(value)
            path_cases += 1
        for a,b in product(tr,repeat=2):
            nonreal += mul(a,bar(b))[1] != 0
    assert path_cases == 48 and nonreal > 15
    # Reusing the same phase in the two slots fails for U=I:
    # m=1, three states, first port open: independent gives 4; same gives 5.
    same = total(mul(add((2,0),z),bar(add((2,0),z))) for z in ROOT)
    assert same == (20,0) and same != (16,0)
    # Roots C4 kill positive degree up to 3 only; m=4 aliases to 1.
    assert total(ROOT[(4*k)%4] for k in range(4)) == (4,0)
    return path_cases, nonreal


def monomial_traces(p,ph,m):
    cycles = []
    for u in range(len(p)):
        i,degree,visited = u,0,0
        for _ in range(m):
            visited |= 1<<i
            degree += ph[i]
            i = p[i]
        if i == u:
            cycles.append((visited,ROOT[degree%4]))
    return [total(a for occ,a in cycles if not occ&mask)
            for mask in range(1<<len(p))]


def exact_projection():
    size = 8
    good = alias = 0
    for m in range(1,5):
        e = [[Z]*size for _ in range(size)]
        for p in permutations(range(3)):
            for ph in product(range(4),repeat=3):
                t = monomial_traces(p,ph,m)
                for j,k in product(range(size),repeat=2):
                    e[j][k] = add(e[j][k],mul(t[j],bar(t[k])))
        for j,k in product(range(size),repeat=2):
            equality = e[j][k] == e[j|k][j|k]
            if m < 4:
                assert equality
                good += 1
            else:
                alias += not equality
    assert good == 192 and alias > 0
    return good,alias


def mask_check():
    keep_a, keep_b, z = F(2,3), F(3,5), F(4,9)
    cnt = 0
    for n in range(1,7):
        def law(p):
            return [p**(n-j.bit_count())*(1-p)**j.bit_count() for j in range(1<<n)]
        la,lb = law(keep_a),law(keep_b)
        independent = sum(a*b*z**((j|k).bit_count())
                          for j,a in enumerate(la) for k,b in enumerate(lb))
        same = sum(a*z**j.bit_count() for j,a in enumerate(la))
        assert independent == (keep_a*keep_b + (1-keep_a*keep_b)*z)**n
        assert same == (keep_a + (1-keep_a)*z)**n and independent != same
        cnt += len(la)*len(lb)
    return cnt


def ratio_checks():
    cnt = 0
    for n in range(2,12):
        for d in range(1,n):
            for m in range(n+1,2*n+1):
                for j in range(n-d):
                    r = F(factorial(j+m)*factorial(j+d),
                          factorial(j)*factorial(j+m+d))
                    s = prod(F(j+k,j+m+k) for k in range(1,d+1))
                    assert r == s and 0 < r <= 1
                    cnt += 1
    return cnt


def weight(t):
    return 16*max(0.,1-4*abs(t-1.5))**2


def limiting(d):
    def inner(t):
        result = 1.
        for k in range(1,d+1):
            integral = (log1p(1/t) if k==1 else
                        ((1+t)**(1-k)-t**(1-k))/(1-k))
            result += comb(d,k)*(-t)**k*integral
        return result
    n = 4000
    return sum(weight(t)*inner(t) for i in range(n)
               for t in (1.25+(i+.5)/(2*n),))/(2*n)


def compare_riemann():
    values = []
    for d in range(1,4):
        target = limiting(d)
        errors = []
        for n in (48,96,192):
            finite = sum(weight(m/n)*sum(prod((j+k)/(j+m+k)
                                  for k in range(1,d+1)) for j in range(n-d))
                         for m in range(5*n//4,7*n//4+1))/n**2
            errors.append(abs(finite-target))
        assert 0 < target < (8/3)*(4/9)**d
        assert errors[2] < errors[1] < errors[0] and errors[2] < .012
        values.append((d,round(target,8),round(errors[2],8)))
    return values


def main():
    print("dense closed-path/kernel cases and complex crossed witnesses:", opening_checks())
    print("finite invariant torus cases and out-of-band alias adversaries:", exact_projection())
    print("independent mask pairs checked exactly:", mask_check())
    print("exact disk moment ratios:", ratio_checks())
    print("numerical (d, continuum c_d, N=192 absolute error):", compare_riemann())


if __name__ == "__main__":
    main()
