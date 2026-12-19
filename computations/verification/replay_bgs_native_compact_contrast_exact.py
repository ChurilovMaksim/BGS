"""Exact congruence and finite literal sign checks for four canonical fibres."""
from fractions import Fraction


def require(condition):
    if not condition:
        raise ArithmeticError("canonical four-fibre replay")


def matrix():
    groups = (((100, 2), (900, 98)), ((-6, -1), (3, 71), (3, 127)), ((-6, 1), (6, 97)))
    moments = (1, 3, 5)
    d = (0, 31, 13, 28, 10)
    a, b = 1, 0
    for m in range(1, 6):
        a, b = (3*a+4*b) % 41, (2*a+3*b) % 41
        require((a, b) == (1, 0) if m == 5 else b*pow(4*(a-1), -1, 41) % 41 == d[m])
    require(pow(41, 2, 820) == 41)
    ms = tuple(sum(m**3*d[m % 5]**j for m in range(52, 72)) % 41 for j in moments)
    t = tuple(tuple(sum(w*q**j for w, q in g) % 41 for g in groups) for j in moments)
    row0, row1, row2 = t
    det = sum(row0[j]*(row1[(j+1)%3]*row2[(j+2)%3]-row1[(j+2)%3]*row2[(j+1)%3]) for j in range(3)) % 41
    require(ms == (20, 38, 17) and t == ((4, 26, 2), (29, 18, 31), (0, 35, 37)) and det == 8)
    print("Cayley order, CRT residual moments and parity determinant: exact")


def arctan(q):
    ans = sum((Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(24)), Fraction())
    return ans, ans + Fraction(1, 49*q**49)


S = 10**18
P = 314159265358979323846
D = 10**20


def sin_int(r, n):
    if 2*r < n:
        u, sign = r, 1
    else:
        u, sign = n-r, -1
    v = 2*u if 4*u <= n else n-2*u
    x = P*v*S // (D*n)
    term = x
    ans = x
    for j in range(1, 12):
        term = term*x*x // (S*S*(2*j)*(2*j+1))
        ans += (-1)**j * term
    return sign*ans


def derivative(n):
    lo, hi = 5*n//4+1, 7*n//4
    a, b = 1, 0
    value = mass = 0
    terms = ((100, 2), (900, 98), (3, 71), (6, 97), (3, 127))
    for m in range(1, hi+1):
        a, b = (3*a+4*b) % n, (2*a+3*b) % n
        if m < lo or m % 5 == 0:
            continue
        c = b*pow(4*(a-1), -1, n) % n
        v = (4*m-5*n) if 4*m <= 6*n else (7*n-4*m)
        w = m*v*v
        value += w*sum(f*sin_int(c*q % n, n) for f, q in terms)
        mass += w
    rad = 32*sum(f for f, _ in terms)*mass
    scale = Fraction(-32, 1000*n**3*S)
    tail = Fraction(768*n**5, 10**80)
    return (value+rad)*scale-tail, (value-rad)*scale+tail


def main():
    matrix()
    al, au = arctan(5)
    bl, bu = arctan(239)
    require(Fraction(P, D) < 16*al-4*bu < 16*au-4*bl < Fraction(P+1, D))
    require(Fraction(8, 5)**25 / 15511210043330985984000000 < Fraction(1, S))
    for n, a, b in ((41, -5438, -5436), (1681, -2139, -2137), (68921, 21663, 21666)):
        low, high = derivative(n)
        require(Fraction(a, 1000) < low <= high < Fraction(b, 1000))
        print(f"N={n}: literal contrast divided by tau in ({a}/1000,{b}/1000)")


if __name__ == "__main__":
    main()
