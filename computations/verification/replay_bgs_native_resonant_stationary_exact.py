"""Exact character Parseval, valuation counts, and limiting rational constants."""

from fractions import Fraction


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


# Rational representation of Q[zeta_3], zeta_3**2+zeta_3+1=0.
def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def conj(x):
    return x[0]-x[1], -x[1]


def sc(a, x):
    return a*x[0], a*x[1]


def total(xs):
    ans = (Fraction(0), Fraction(0))
    for x in xs:
        ans = add(ans, x)
    return ans


def main():
    grid = [(i,j) for i in range(3) for j in range(3)]
    pows = [(1,0),(0,1),(-1,-1)]
    a = [(Fraction((i+1)*(j+1),31), Fraction(i-2*j,29)) for i,j in grid]
    hvals = [total(mul(v,pows[(s*j-t*i)%3]) for (i,j),v in zip(grid,a))
             for s,t in grid]
    for (i,j),v in zip(grid,a):
        inv = sc(Fraction(1,9),total(mul(w,pows[(t*i-s*j)%3])
                 for (s,t),w in zip(grid,hvals)))
        require(inv==v, "character inverse")
    require(total(mul(v,conj(v)) for v in a)
            == sc(Fraction(1,9),total(mul(w,conj(w)) for w in hvals)), "Parseval")

    p=41
    checks=0
    for level in range(1,13):
        N=p**level
        a0=(5*N+3)//4
        b0=(7*N)//4
        def count(s):
            return b0//s-(a0-1)//s
        for e in range(1,level):
            g=p**e
            # Integer interval contains floor density with endpoint error <=2.
            expected=Fraction(b0-a0+1)*8/g
            actual=count(5*p**(e-1))-count(5*p**e)
            require(abs(actual-expected)<=2, "shell count")
            checks+=1
        require(sum(count(5*p**(e-1))-count(5*p**e) for e in range(1,level))
                    +count(5*p**(level-1))==count(5), "exact shell partition")
    r=Fraction(8,3)
    stat=r*(Fraction(1,5)-Fraction(8,p**3-1))
    same=r*Fraction(8,p**3-1)
    require(stat==Fraction(4592,8615) and same==Fraction(8,25845), "rational constants")
    print(f"9 exact character inverses, Parseval, {checks} shell count controls")
    print("canonical state-diagonal cross / same:", stat, same)
    print("Finite arithmetic only; no native spectral computation or full band conclusion.")


if __name__=="__main__":
    main()
