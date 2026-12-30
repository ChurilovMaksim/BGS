#!/usr/bin/env python3
"""Finite exact Gram/permanent and cluster entropy controls; no native asymptotic simulation."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, factorial, prod


def require(x, label):
    if not x: raise ArithmeticError(str(label))


def perm(A):
    return sum(prod(A[i][p[i]] for i in range(len(A))) for p in permutations(range(len(A))))


def compositions(n,k):
    if k==1:
        yield (n,);return
    for a in range(n+1):
        for b in compositions(n-a,k-1): yield (a,)+b


def main():
    rng=range(3);labels=list(product(rng,repeat=2));v=[F(1),F(2),F(3)];v2=sum(x*x for x in v)
    U=[[(F(1) if i==j else F(0))-2*v[i]*v[j]/v2 for j in rng] for i in rng]
    V=[[U[a][c]*U[b][d] for c,d in labels] for a,b in labels]
    gram_cases=0;inject_cases=0
    for L in (1,2,3):
        for aas in combinations(range(9),L):
            bbs=[(a*3+2*l+1)%9 for l,a in enumerate(aas)]
            B=[[V[a][c]*V[c][b] for c in range(9)] for a,b in zip(aas,bbs)]
            G=[[sum(B[i][c]*B[j][c] for c in range(9)) for j in range(L)] for i in range(L)]
            for i,j in product(range(L),repeat=2):
                x,y=labels[aas[i]];xp,yp=labels[aas[j]];z,w=labels[bbs[i]];zp,wp=labels[bbs[j]]
                f1=sum(U[x][c]*U[c][z]*U[xp][c]*U[c][zp] for c in rng)
                f2=sum(U[y][c]*U[c][w]*U[yp][c]*U[c][wp] for c in rng)
                require(G[i][j]==f1*f2,'composite Gram factorization');gram_cases+=1
            pg=perm(G);require(0<=pg<=prod(sum(abs(t) for t in row) for row in G),'Gram permanent row sum')
            for J in [tuple(range(9)),tuple(range(0,9,2)),tuple(range(L))]:
                S=sum(prod(B[i][s[i]] for i in range(L)) for s in permutations(J,L))
                require(S*S<=pg*comb(len(J),L),'injective Gram bound');inject_cases+=1
    print(f'{gram_cases} exact composite Gram factors and {inject_cases} signed injection/Gram bounds PASS')
    # Full Gram off-diagonal can vanish while restricted Gram off-diagonal is nonzero.
    a=(1,1);b=(1,-1);require(sum(x*y for x,y in zip(a,b))==0 and a[0]*b[0]==1,'restriction warning')
    print('Restricted Gram entrywise comparison negative control PASS')
    ent=0;types=0
    for Q in (2,3,4,5):
        for L in range(1,8):
            count=0
            for ns in compositions(L,Q):
                count+=1;p=[F(n,L) for n in ns]
                for delta in (F(1,10),F(1,3),F(1)):
                    ts=[sum(p[b] for b in range(Q) if min((b-a)%Q,(a-b)%Q)<=1) for a in range(Q)]
                    Z=sum(ts)+Q*delta;D=min(Q,3)
                    require(Z<=D+Q*delta,'neighbor sum')
                    lhs=prod((ts[a]+delta)**ns[a] for a in range(Q))
                    rhs=Z**L*prod(p[a]**ns[a] for a in range(Q) if ns[a])
                    require(lhs<=rhs,'exact entropy inequality raised to L')
                    multin=factorial(L)//prod(factorial(n) for n in ns)
                    require(multin*prod(p[a]**ns[a] for a in range(Q) if ns[a])<=1,'multinomial entropy count')
                    ent+=1
            require(count==comb(L+Q-1,Q-1),'weak compositions count');types+=1
    print(f'{ent} exact rational cluster entropy bounds and {types} type-count identities PASS')

if __name__=='__main__':main()
