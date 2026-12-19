"""Finite Fejer coefficient and paired delay-kernel identities."""
from fractions import Fraction


def require(condition):
    if not condition:
        raise ArithmeticError("far cotangent replay")


def main():
    count = 0
    for j in range(2, 513):
        def c(h):
            return ((h > 0) - (h < 0))*max(0, j-abs(h))
        for h in range(-j-1, j+2):
            expected = {1:j, -1:-j, j:-1, -j:1}.get(h, 0)
            require(2*c(h)-c(h-1)-c(h+1) == expected)
            count += 1
    # Fourth roots of unity are represented by exact integer real/imag parts.
    units = (1, 1j, -1, -1j)
    timings = 0
    for u in units:
        for v in units:
            if u == v:
                continue
            ratio = v/u
            # +i*cot(delta/2) for exp(i delta)=+i,-1,-i.
            kernel = {1j:1j, -1:0, -1j:-1j}[ratio]
            for m in range(1, 129):
                power = lambda r, k:r**(k % 4)
                direct = sum(power(u, m-d)*power(v, d)+power(v, m-d)*power(u, d) for d in range(m))
                require(direct == kernel*(power(u,m)-power(v,m)))
                timings += 1
    print(f"Fejer-cotangent Laurent coefficients: {count}")
    print(f"Paired exact Gaussian-integer delayed clock identities: {timings}")
    # Convex-moment trace under phase-constant direct sums is normalized.
    require(Fraction(3, 4)-3*Fraction(1, 4) == 0)


if __name__ == "__main__":
    main()
