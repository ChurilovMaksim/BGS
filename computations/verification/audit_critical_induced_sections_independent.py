#!/usr/bin/env python3
"""Independent exact marked cocycle/Følner checks for C(2m) over C(m)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product


def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def tr(A):
    return sum(row[j] for j,row in enumerate(A))


def plus(A,B,k=1):
    return [[a+k*b for a,b in zip(row,s)] for row,s in zip(A,B)]


def shift(m,epsilon):
    return [[int(t==(s+1)%m)*(epsilon if s==m-1 else 1) for s in range(m)] for t in range(m)]


def diag(xs):
    return [[int(s==t)*x for s in range(len(xs))] for t,x in enumerate(xs)]


def run(m):
    # Non-split when m is even; no flat periodic section for chi=-1.
    G=shift(2*m,1); C=[shift(m,k) for k in (1,-1)]; count=0
    for g,h,a in product(range(2*m),range(2*m),range(m)):
        c=lambda k,b: ((k+b)//m)%2
        assert c((g+h)%(2*m),a)==(c(g,(h+a)%m)+c(h,a))%2
        count+=1
    marker=[(x*3+1)%7-1 for x in range(m)]
    def poly(U,D):
        return plus(plus(mul(D,U),mul(U,D),-2),mul(U,U))
    def normpow(P,k):
        A=mul(list(zip(*P)),P); R=diag([1]*len(P))
        for _ in range(k): R=mul(R,A)
        return R
    for k in (1,2,4):
        full=poly(G,diag(marker*2));T=normpow(full,k)
        fibers=[normpow(poly(z,diag(marker)),k) for z in C]
        assert tr(T)==sum(map(tr,fibers))
        for j in range(m):
            shifted=marker[j:]+marker[:j]
            for i,z in enumerate(C):
                assert normpow(poly(z,diag(shifted)),k)[0][0]==fibers[i][j][j]
    # Dropping the wrap would erase the nontrivial signed sector.
    assert C[0][0][-1]==1 and C[1][0][-1]==-1
    return count


if __name__=='__main__':
    print('PASS exact induced cocycles:',sum(run(m) for m in (2,4,6)))
    print('PASS nine exact full trace powers versus marked fibers, every diagonal vs translated marker, nonsplit signed wrap.')
