"""Finite exact arithmetic behind TRACE-790, not the analytic estimates."""
from fractions import Fraction


def require(condition):
    if not condition:
        raise ArithmeticError("macroscopic coarse commutant arithmetic")


def transpose_step(v):
    x, y = v
    return (3*x - 2*y, -4*x + 3*y)


seeds = ((7, 0), (0, 1))
expected = ((23541, -33292), (-2378, 3363))
checks = 0
for d, last in zip(seeds, expected):
    v = d
    for _ in range(5):
        v = transpose_step(v)
        require(abs(v[1]) > 1)
        checks += 1
    require(v == last and all((a-b) % 41 == 0 for a,b in zip(v,d)))
    checks += 1

for a in range(41):
    for b in range(41):
        if a or b:
            require(any((x*a + y*b) % 41 for x,y in expected))
            checks += 1

G = sum(7**i for i in range(5))
C = G*(2000*7*20*G + 20000)
tau = Fraction(1, 10**80)
require(G == 2801 and C == 2196824300000)
require(Fraction(1, 200) - C*tau > Fraction(1, 400))
require(Fraction(4, 41*400) == Fraction(1, 4100))
checks += 3

for k in range(1,5):
    q = 41**k
    v, w = (1,0),(0,1)
    for _ in range(5):
        v,w = transpose_step(v),transpose_step(w)
    # Binary exact application to the two columns at the predicted period,
    # expressed directly as modular matrix powering.
    def compose(A,B):
        return tuple(tuple(sum(A[i][l]*B[l][j] for l in range(2)) % q for j in range(2)) for i in range(2))
    I = ((1,0),(0,1))
    L = ((3,-2),(-4,3))
    def power(m):
        A, B = I, L
        while m:
            if m & 1:
                A = compose(A,B)
            B=compose(B,B)
            m >>= 1
        return A
    T = 5*q//41
    require(power(T) == I and power(T//5) != I)
    if k>1:
        require(power(T//41) != I)
        checks += 1
    checks += 2
print(f"macroscopic coarse commutant: {checks} exact arithmetic controls")
