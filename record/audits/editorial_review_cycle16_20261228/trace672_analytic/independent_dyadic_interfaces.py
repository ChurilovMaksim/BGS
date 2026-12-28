#!/usr/bin/env python3
"""Independent exact controls for the analytic interfaces of TRACE672.

These verify integer/Bessel-frame counts, binary increments, and ordered
Abel summation; the physical upper bounds remain the source's analytic
argument and its separately verified exact arithmetic budgets.
"""
import argparse
from fractions import Fraction as F
import random
import json

P=7


def require(condition,msg):
    if not condition:raise ArithmeticError(msg)


def period_content(m,n):
    if m%3:return 1
    x=m//3;v=0
    while x%7==0 and v<n:
        x//=7;v+=1
    return 7**min(n,1+v)


def row_sum(d,m,n):
    N=7**n
    return F(N+sum(period_content(abs(i-m),n) for i in range(d) if i!=m),N)


def row_bound(d,n):
    return 1+F((2*n+1)*(d-1),7**n)


def exact_frame_counts():
    cases=0
    for n in range(3,7):
        N=7**n
        for d in (1,2,3,7,8,21,31,49,100,257, min(612,N//2)):
            for m in {0,d//2,d-1}:
                a=row_sum(d,m,n)
                # Independent layer identity, without summing clocks:
                b=N+d-1
                for r in range(1,n+1):
                    T=3*7**(r-1)
                    b+=6*7**(r-1)*(m//T+(d-1-m)//T)
                require(a==F(b,N),"frame row exact layer count")
                require(a<=row_bound(d,n),"frame row upper bound")
                cases+=1
    return cases


def cells_for_clock(r,M,bad=False):
    D=1<<(max(1,M)-1).bit_length()
    pairs=[]
    for j in range(D.bit_length()-1):
        L=1<<j
        if r&L:
            k=r//(2*L)
            lo=2*k*L
            hi=(2*k+1)*L
            if bad:lo+=1
            right_hi=min((2*k+2)*L,M)
            require(hi<=r<right_hi and hi-lo==L,"right-cell containment")
            pairs.append((lo,hi))
    # Ascending binary pieces are not chronologically ordered; sort by their
    # actual start. They must tile [0,r] without gaps or overlaps.
    cursor=0
    for lo,hi in sorted(pairs):
        require(lo==cursor,"binary increment telescoping")
        cursor=hi
    require(cursor==r,"all increments reconstruct clock")
    return pairs


def check_cells(bad=False):
    rng=random.Random(672)
    cases=0
    for M in list(range(1,65))+[7**n//2+1 for n in range(3,56)]:
        for r in sorted({0,M-1,M//2,*[rng.randrange(M) for _ in range(32)]}):
            cells_for_clock(r,M,bad)
            cases+=1
        D=1<<(max(1,M)-1).bit_length()
        for j in range(D.bit_length()-1):
            L=1<<j
            # Nonempty cells start at odd multiples of L strictly below M.
            number=max(0,(M-1+L)//(2*L))
            require(number<=D//(2*L),"coarse right-cell count")
    return cases


def mat(a,b,c,d):
    return ((F(a),F(b)),(F(c),F(d)))


ZERO=mat(0,0,0,0)
IDENT=mat(1,0,0,1)


def add(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))


def sub(a,b):
    return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))


def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def ordered_abel_checks(bad=False):
    rng=random.Random(41)
    count=0
    for L in range(1,61):
        As=[mat(*(rng.randint(-5,5) for _ in range(4))) for _ in range(L)]
        Ps=[IDENT]
        # Noncommuting exact rational orthogonal controls.
        for j in range(L-1):
            t=F(j+1,j+2)
            c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
            u=mat(c,-s,s,c) if j%2 else mat(c,s,s,-c)
            Ps.append(mul(Ps[-1],u))
        S=[ZERO]
        for a in As:S.append(add(S[-1],a))
        lhs=ZERO
        for p,a in zip(Ps,As):lhs=add(lhs,mul(p,a))
        rhs=mul(Ps[-1],S[-1])
        for j in range(1,L):
            B=sub(Ps[j-1],Ps[j])
            rhs=add(rhs,mul(S[j],B) if bad else mul(B,S[j]))
        require(lhs==rhs,"ordered Abel telescoping exact matrix equality")
        count+=1
    return count


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--bad-cell",action="store_true")
    parser.add_argument("--bad-abel",action="store_true")
    args=parser.parse_args()
    print(json.dumps({"scope":"finite controls of exact combinatorial and algebraic interfaces; no asymptotic inference",
                      "gram_row_count_checks":exact_frame_counts(),
                      "dyadic_clock_partition_checks":check_cells(args.bad_cell),
                      "ordered_abel_matrix_checks":ordered_abel_checks(args.bad_abel)},indent=2))


if __name__=="__main__":
    main()
