"""Finite exact Q spectator and twisted boundary formulas on Walsh controls."""
from fractions import Fraction as F
from itertools import product


def need(v,what):
    if not v: raise ArithmeticError(what)


def main():
    d=4
    A=[[F((-1)**((i&j).bit_count()),2) for j in range(d)] for i in range(d)]
    B=[A[(i+1)%d] for i in range(d)]
    M=[[A[i][j]*B[i][j] for j in range(d)] for i in range(d)]
    total=sum(map(sum,M))
    rows=[sum(r) for r in M]
    cols=[sum(M[r][c] for r in range(d)) for c in range(d)]
    Q=tuple((s,t) for s,t in product(range(d),repeat=2) if s!=t)
    checks=0
    for (s,t),(u,v) in product(Q,repeat=2):
        X=[r for r in range(d) if r not in (s,t)]
        Y=[r for r in range(d) if r not in (u,v)]
        t0=A[s][u]*B[t][v]
        direct = sum(t0*M[x][y] for x,y in product(X,Y))/(d-2)
        closed = t0/(d-2)*(total-rows[s]-rows[t]-cols[u]-cols[v]
                                   +sum(M[x][y] for x,y in product((s,t),(u,v))))
        need(direct==closed,"exact slow spectator compression")
        twist = sum(A[x][u]*B[x][v]*A[s][y]*B[t][y]
                    for x,y in product(X,Y))/(d-2)
        factors = sum(A[x][u]*B[x][v] for x in X)*sum(A[s][y]*B[t][y] for y in Y)/(d-2)
        need(twist==factors,"exact twisted nuclear boundary")
        checks+=2
    print(f"{checks} exact spectator compression and boundary identities")
    print("Finite Walsh control only; no native spectral computation.")


if __name__=="__main__":
    main()
