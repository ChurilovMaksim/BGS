"""Finite exact binomial-sieve and tensor-fold verification."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod


def require(ok):
    if not ok:
        raise ArithmeticError("majority cyclic union control")


def main():
    sieve=0
    for m in range(1,51):
        for r in range(1,m+1):
            for g in range(m+1):
                s=sum((-1)**(j-r)*comb(j-1,r-1)*comb(g,j)
                      for j in range(r,m+1))
                require(s==int(g>=r))
                sieve+=1
    graphs=0
    for m in range(2,7):
        for delta in range(1,m):
            q=m//gcd(m,delta)
            masks=range(1<<m)
            for a,b in product(masks,repeat=2):
                adj=[[] for _ in range(2*m)]
                for t in range(m):
                    for z,h in ((a,0),(b,delta)):
                        if (z>>t)&1:
                            u=m+(t+h)%m
                            adj[t].append(u)
                            adj[u].append(t)
                seen=set()
                cyc=0
                for t in range(2*m):
                    if t in seen:
                        continue
                    todo=[t]
                    seen.add(t)
                    members=[]
                    while todo:
                        p=todo.pop()
                        members.append(p)
                        for u in adj[p]:
                            if u not in seen:
                                seen.add(u)
                                todo.append(u)
                    if all(len(adj[u])==2 for u in members):
                        require(len(members)==2*q)
                        cyc+=1
                require(2*q*cyc<=a.bit_count()+b.bit_count())
                graphs+=1
    U=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
    m=4
    q=2
    n=m//q
    w=tuple(product(range(2),repeat=m))
    direct=lambda x:prod(U[x[(t+1)%m]][x[t]] for t in range(m))
    def folded(x):
        return tuple(tuple(x[a*n+j] for a in range(q)) for j in range(n))
    mask0=(0,1,3)
    mask1=(0,2,3)
    def cost(X):
        return prod(U[X[j+1][a]][X[j][a]] for a in range(q) for j in range(n-1))*prod(
            U[X[0][(a+1)%q]][X[-1][a]] for a in range(q))
    lhs=sum(direct(x)*direct(y) for x,y in product(w,repeat=2)
            if all(x[t]==y[t] for t in mask0) and all(x[t]==y[(t+n)%m] for t in mask1))
    seq=tuple(product(tuple(product(range(2),repeat=q)),repeat=n))
    rhs=F(0)
    for X,Y in product(seq,repeat=2):
        if all(X[t%n][t//n]==Y[t%n][t//n] for t in mask0) and all(
           X[t%n][t//n]==Y[t%n][(t//n+1)%q] for t in mask1):
            rhs+=cost(X)*cost(Y)
    require(lhs==rhs and all(direct(x)==cost(folded(x)) for x in w))
    print(f"Equality-only binomial sieve: {sieve} exact integer checks")
    print(f"Cyclic two-matching components: {graphs} exhaustive small graphs")
    print("Signed tensor-fold and seam reindexing: exact rational check")


if __name__=="__main__":
    main()
