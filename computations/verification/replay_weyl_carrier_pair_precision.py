"""Finite exact and floating checks for the Weyl echo resolution examples.

No numerical claim about the pinned map or the asymptotic proof is made.
Standard library only.  The integer Singer and phase checks are exact.
Matrix, echo, and spectral tests below use ordinary floating point.
"""
import cmath
from math import log, pi, sin
from random import Random


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def divisors(n):
    k = 2
    while k * k <= n:
        if n % k == 0:
            yield k
            while n % k == 0:
                n //= k
        k += 1
    if n > 1:
        yield n


def singer(q):
    # F_q[t]/(t^3+a*t+b); a cubic without a root is irreducible.
    require(list(divisors(q)) == [q], "prime")
    a, b = next((a, b) for a in range(q) for b in range(1, q)
                if all((t**3 + a*t + b) % q for t in range(q)))
    one = (1, 0, 0)

    def mul(x, y):
        c = [0] * 5
        for i in range(3):
            for j in range(3):
                c[i+j] += x[i]*y[j]
        for j in (4, 3):
            c[j-2] -= a*c[j]
            c[j-3] -= b*c[j]
        return tuple(v % q for v in c[:3])

    def power(x, n):
        y = one
        while n:
            if n % 2:
                y = mul(x, y)
            x = mul(x, x)
            n //= 2
        return y

    factors = tuple(divisors(q**3-1))
    g = next(x for k in range(q, q**3)
             for x in [(k % q, k//q % q, k//(q*q))]
             if all(power(x, (q**3-1)//d) != one for d in factors))
    require(power(g, q**3-1) == one, "field generator")
    N = q*q+q+1
    x = one
    S = []
    for j in range(N):
        if not x[2]:
            S.append(j)
        x = mul(g, x)
    require(x[1:] == (0, 0) and len(S) == q+1, "projective plane")
    count = [0]*N
    for i in S:
        for j in S:
            count[(i-j) % N] += 1
    require(count[0] == q+1 and all(t == 1 for t in count[1:]),
            "every nonzero shift has one pair")
    return S


def cis(x):
    return cmath.exp(1j*x)


def complement_angles(q):
    N, L, r = q*q+q+1, q*q, q+1
    J = int(log(N))
    out = []
    for k in range(L):
        t = 2*pi*k/L
        out.append(t+(2*r/L)*sum(sin(j*t)/j for j in range(1, J+1)))
    if 2*r*J < L:
        require(all(a < b for a, b in zip(out, out[1:])), "simple complement")
    return out


def checks(q, S, m):
    N, L, r = q*q+q+1, q*q, q+1
    rng = Random(3217*q+m)
    R = sorted(set(range(N))-set(S))
    rng.shuffle(R)
    phase = [cis(2*pi*rng.randrange(3)/3) for _ in R]
    theta = complement_angles(q)
    lam = [cis(m*t) for t in theta]
    d = sum(lam)/L
    # C^m in a permuted, phase-conjugated Fourier eigenbasis.
    col = [sum(z*cis(-2*pi*j*k/L) for k, z in enumerate(lam))/L
           for j in range(L)]
    block = [[0j]*N for _ in range(N)]
    for i, x in enumerate(R):
        for j, y in enumerate(R):
            block[x][y] = phase[i]*phase[j].conjugate()*col[(i-j) % L]
    require(max(abs(block[i][i]-d) for i in R) < 1e-12, "warped diagonal")
    require(max(abs(sum(block[i][k]*block[j][k].conjugate() for k in R)
                    - int(i == j)) for i in R for j in R) < 2e-11,
            "unitary complement")
    # Use small nonzero perturbations on S, avoiding coincidences.
    A, B = ([row[:] for row in block] for _ in range(2))
    for t, M in enumerate((A, B)):
        angles = list(theta)
        for j, i in enumerate(S):
            w = 2*pi*t*j/N + (j+1)/(r+1)/N**4
            require(all(abs(cis(w)-cis(y)) > 1e-12 for y in angles),
                    "no S coincidences")
            angles.append(w)
            M[i][i] = cis(m*w)
    # Calculate every echo directly by grouping raw matrix products
    # according to i-j; do not assume any diagonal difference.
    root = [cis(2*pi*i/N) for i in range(N)]

    def echo(M, a):
        coeff = [0j]*N
        for i in range(N):
            for j in range(N):
                coeff[(i-j) % N] += M[i][j]*M[(i+a) % N][(j+a) % N].conjugate()
        return [sum(c*root[(b*t) % N] for t, c in enumerate(coeff))/N
                for b in range(N)]

    sums = [0j, 0j]
    peak = crosspeak = 0
    for a in range(N):
        e, f = echo(A, a), echo(B, a)
        sums[0] += sum(e)
        sums[1] += sum(f)
        internal = cross = 0j
        for i in range(N):
            j = (i+a) % N
            if i in S and j in S:
                internal += A[i][i]*A[j][j].conjugate()-B[i][i]*B[j][j].conjugate()
            elif i in S:
                cross += (A[i][i]-B[i][i])*d.conjugate()
            elif j in S:
                cross += d*(A[j][j]-B[j][j]).conjugate()
        crosspeak = max(crosspeak, abs(cross))
        require(abs(cross) <= 4*(r-1)*abs(d)+1e-10, "two cross orientations")
        for u, v in zip(e, f):
            require(abs(N*(u-v)-internal-cross) < 2e-10, "literal echo comparison")
            peak = max(peak, N*abs(u-v))
    require(peak <= 2+4*(r-1)*abs(d)+2e-10, "carrier bound")
    for e, M in zip(sums, (A, B)):
        require(abs(e-abs(sum(M[i][i] for i in range(N)))**2) < 5e-9,
                "complete echo identity")
    return N*N, crosspeak


def phase_expectation():
    # The phase exponent vector for off-diagonal entries is nonzero
    # modulo three, even when a power has 2-cycles.
    tests = 0
    for L in (4, 9, 25, 49):
        for p in range(1, L):
            for i in range(L):
                for j in range(L):
                    Q = [0]*L
                    for a, s in (((i+p) % L, 1), (i, -1), ((j+p) % L, -1), (j, 1)):
                        Q[a] += s
                    require(any(u % 3 for u in Q) == (i != j), "diagonal phases")
                    tests += 1
    return tests


def scale(q):
    N, L, r = q*q+q+1, q*q, q+1
    theta = complement_angles(q)
    for p in (1, 2, 3):
        low = sum(cis(p*t) for t in theta)
        # Exact Taylor bound includes the next term and the S correction.
        J = int(log(N))
        bound = p*p*r*r/L*sum(1/(j*j) for j in range(1, J+1))
        require(abs(low+r) <= bound+1e-7, "fixed-lag cancellation")
    peaks = []
    for m in ((5*N+3)//4, (3*N+1)//2, (7*N)//4):
        w = sum(cis(m*t) for t in theta)
        d = w/L
        a = abs(w+r)**2/N
        b = abs(w+sum(cis(2*pi*j*m/N) for j in range(r)))**2/N
        peaks.append((abs(d), a, b))
        if q == 127 and m == (7*N)//4:
            # At this finite size the maximal warped slope is still high
            # enough to hit the second alias; convergence is not uniform
            # down to small dimensions.
            require(.007 < abs(d) < .008 and b > .90,
                    "finite edge alias witness")
        if q in (191, 257):
            require(abs(d) < 1e-7 and abs(a-1) < .02 and b < .001,
                    "finite large-q plateau check")
    return tuple(format(max(x[i] for x in peaks), ".8g") for i in range(3))


if __name__ == "__main__":
    total = shifts = 0
    cross = 0
    for prime in (3, 5, 7, 11, 13, 17, 23, 31, 43, 61):
        points = singer(prime)
        size = prime**2+prime+1
        shifts += size-1
        if prime <= 7:
            for clock in ((5*size+3)//4, (3*size+1)//2, 7*size//4):
                t, z = checks(prime, points, clock)
                total += t
                cross = max(cross, z)
    require(cross > 1e-4, "nontrivial mixed terms actually tested")
    print("Exact Singer shifts", shifts, "exact phase-exponent tests", phase_expectation())
    print("Direct complex echo pairs", total, "mixed terms tested")
    for prime in (61, 127, 191, 257):
        print("q, max |d|, max K_U, max K_V:", prime, *scale(prime))
