"""Finite exact Pell norm, exchange-cube and seam bookkeeping."""
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("dense exchange replay")


def apply(x, mask, pairs):
    x = list(x)
    for k, (a, b) in enumerate(pairs):
        if (mask >> k) & 1:
            x[a], x[b] = x[b], x[a]
    return tuple(x)


def main():
    a, b = 1, 0
    for _ in range(128):
        require(a*a-2*b*b == 1)
        a, b = 3*a+4*b, 2*a+3*b
    norm = 0
    for a,b in product(range(-50,51),repeat=2):
        if (a,b) != (0,0):
            require(abs(a*a-2*b*b)>=1)
            norm += 1
    tested=0
    for r in range(1,7):
        x=tuple(range(3*r))
        pairs=tuple((3*k,3*k+2) for k in range(r))
        tag=set(pairs)
        cells=tuple(j%4 for j in x)
        y=[apply(x,i,pairs) for i in range(1<<r)]
        require(len(set(y))==1<<r and len(tag)==r)
        for v in y:
            require(sorted(cells[i] for i in v)==sorted(cells))
        for i,j in product(range(1<<r),repeat=2):
            require(apply(y[i],j,pairs)==y[i^j])
            tested += 1
    print(f"Integral Pell displacement nonzero norms: {norm}")
    print(f"Distinct labelled exchange cubes and exact xor identities: {tested}")


if __name__ == "__main__":
    main()
