"""Finite hereditary permanent and touched-row expansion in exact rationals."""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from math import factorial, prod


def require(condition):
    if not condition:
        raise ArithmeticError("multiway permanent control")


def permanent(a, rows, cols):
    return sum((prod(a[r][c] for r,c in zip(rows,p)) for p in permutations(cols)), Q())


def main():
    cases=0
    for k in range(2,7):
        idx=tuple(range(k))
        A=[[Q((11*i+7*j+3*i*j)%13-6,9) for j in idx] for i in idx]
        for n in range(1,k+1):
            for touched in combinations(idx,n):
                def f(vals):
                    return Q(sum((j+3)*v for j,v in zip(touched,vals))%17-8,20)
                direct=0
                for pi in permutations(idx):
                    direct+=f(tuple(pi[j] for j in touched))*prod(A[i][pi[i]] for i in idx)
                expansion=0
                left_rows=tuple(i for i in idx if i not in touched)
                for assignment in permutations(idx,n):
                    left_cols=tuple(i for i in idx if i not in assignment)
                    expansion+=f(assignment)*prod(A[i][j] for i,j in zip(touched,assignment))*permanent(A,left_rows,left_cols)
                require(direct==expansion)
                cases+=1
        for n in range(1,min(4,k)+1):
            sub=tuple(range(n))
            coefficient=sum(prod(A[i][j] for i,j in zip(p,q))
                            for p,q in product(permutations(sub),repeat=2))
            require(Q(coefficient,factorial(n))==permanent(A,sub,sub))
    require(1-2*Q(22,100)/Q(7,10)==Q(13,35))
    print(f"Exact arbitrary touched-row permanent expansions: {cases}")
    print("Normalized symmetric matrix coefficient and protected entropy fraction: exact")


if __name__ == "__main__":
    main()
