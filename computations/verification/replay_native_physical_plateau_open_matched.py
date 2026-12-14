"""Exact O11–O14 half-cell, constant and matched-polynomial checks."""
from fractions import Fraction as Fr


def require(test, label):
    if not test:
        raise ArithmeticError(label)


# Window geometry on integer grids, with duplicates and periodic seams.
half_cells = 0
for N in range(2, 19):
    for M in (4, 8, 12):
        for points in ([0]*N, [M*j for j in range(N)],
                       [(j**3+2*j+N) % (N*M) for j in range(N)]):
            def count(start, length):
                return sum((x-start) % (N*M) < length for x in points)

            for start in range(N*M):
                left = count(start, M//2)
                right = count(start + M//2, M//2)
                k, y = max(left, right), left + right - 1
                if k >= 2:
                    center = start + (-M//4 if left >= right else M//4)
                    require(abs(y) <= 2*k and 3*k-4 >= k, "bad half-cell")
                    for d in range(-M//4, M//4+1):
                        require(count(center+d, M) >= k, "centered coverage")
                elif y == 1:
                    for d in range(1-M//2, M//2):
                        require(count(start+d, M) > 0, "opposite-sign spacing")
                half_cells += 1

# O12 scalar margins using 3.14 < pi < 22/7 and the literal tau.
tau = Fr(1, 10**80)
require(4 * Fr(501, 1000)**2 * Fr(999, 1000)**3 >= 1, "derivative bound")
require(49788 * (Fr(22, 7)/125)*tau/4 < Fr(1, 1000), "small derivative domain")
require((6150-Fr(3, 2)) * Fr(314, 100)/125 > 150, "lower margin")
require((Fr(501, 1000)*12300+Fr(3, 2)) * Fr(22, 7)/125 < 160, "upper margin")
require(150*tau - (150*tau)**2/2 > 149*tau, "log margin")

# Exact aliases of powers: polynomial coefficients, then independent
# cyclic multiplication.  These checks include genuine high aliases.
alias_checks = 0
for k in range(1, 21):
    for s in (2*k+1, 4*k+3):
        h = {j: (abs(j)%4)-2 for j in range(-k,k+1) if j}
        powers, cyclic = {0:1}, [1]+[0]*(s-1)
        for d in range(1,7):
            product = {}
            for j, a in h.items():
                for u, b in powers.items():
                    product[j+u] = product.get(j+u,0) + a*b
            powers = product
            cyclic = [sum(a*cyclic[(u-j)%s] for j,a in h.items()) for u in range(s)]
            folded = [sum(b for u,b in powers.items() if u%s == j) for j in range(s)]
            require(folded == cyclic and cyclic[1:k+1] == cyclic[-1:-k-1:-1], "aliases")
            require(sum(abs(cyclic[-j]) for j in range(1,k+1))
                    <= sum(map(abs,h.values()))**d, "alias norm")
            if d == 1:
                require(all(cyclic[-j] == h[-j] for j in range(1,k+1)), "linear matching")
            alias_checks += 1

# Test O14 completion with differing odd prefix sizes. The prefix polynomial
# is a toy input, not a reconstruction of actual U. Its first trace is 3/2;
# the q-clock product is one, with variable t=2 cos(pi b).
# Integer reduction modulo t^2-3 or t^4-5t^2+5. Use z -> 2*N*z.
def model(q, modulus):
    s = 3 + 2*((q-11)//9)
    n, d = 2*q+s, len(modulus)
    R = 2*n
    unit, t, z = (1,)+(0,)*(d-1), (0,1)+(0,)*(d-2), (0,)*d

    def times(a, x):
        return tuple(a*b for b in x)

    def minus(a, b):
        return tuple(u-v for u, v in zip(a, b))

    def prod(a, b):
        c = [0]*(2*d-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                c[i+j] += u*v
        for i in range(2*d-2, d-1, -1):
            for j, v in enumerate(modulus):
                c[i-d+j] -= v*c[i]
        return tuple(c[:d])

    Q = {}
    # Prefix (1−3z/2+3z²/2−z³), also times (1+z^{s−3}) if s>3.
    for j, b in ((0, unit), (q, times(-1, t)), (2*q, unit)):
        for off in ((0,) if s == 3 else (0,s-3)):
            for i, num in enumerate((2,-3,3,-2)):
                m = i+j+off
                Q[m] = minus(Q.get(m,z), times(-num*R**m//2, b))
    require(Q[n] == times(-R**n, unit), "determinant")
    D = {k: tuple((n-k)*u//n for u in b) for k,b in Q.items()}
    require(all(times(n, D[k]) == times(n-k, b) for k,b in Q.items()), "whole scaling")

    def traces(coeff):
        seq = [z]
        for m in range(1, 3*q+1):
            value = times(-m, coeff.get(m, z))
            for k, b in coeff.items():
                if 0 < k < m:
                    value = minus(value, prod(b, seq[m-k]))
            seq.append(value)
        return seq

    closed, opened = traces(Q), traces(D)
    prefix = traces({k:b for k,b in Q.items() if k < q})
    common = closed[:q]+opened[:q]
    require(all(x[1:] == z[1:] for x in common), "common powers")
    cubic = minus(prod(prod(t,t),t), times(3,t))
    require(minus(closed[3*q], prefix[3*q]) == times(q*R**(3*q), cubic), "plateau")
    expected = z if d == 2 else minus(times(5,unit),prod(t,t))
    require(prod(cubic,cubic) == expected, "exact squared amplitude")
    return [x[0] for x in common]


for q in range(11, 51):
    require(model(q, (-3,0)) == model(q, (5,0,-5,0)), "matched open and closed")
    s = 3 + 2*((q-11)//9)
    require([j for j in range(1,6) if 5*(2*q+s)<4*j*q<7*(2*q+s)] == [3], "window")
require(9 > 5 and 3*(10-2*3) > 8, "10-2 sqrt(5) > 8/3")
print(f"PASS half_cells={half_cells} determinant_margins=5 aliases={alias_checks} matched_sizes=40")
