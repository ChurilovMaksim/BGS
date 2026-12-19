"""Finite Euler path, repeated multiplicity, and signed log-det controls."""
from itertools import permutations, product
from math import factorial, prod
from collections import Counter


def require(x):
    if not x:
        raise ArithmeticError("Euler selector replay")


def main():
    matrices=cycles=0
    for n in range(2,7):
        idx=tuple(range(n))
        perms=tuple(permutations(idx))
        for seed in range(12):
            A=[[0 if i==j else (17*i+31*j+13*seed+i*j)%7-3 for j in idx] for i in idx]
            one_cycle=0
            for p in perms:
                seen=set()
                x=0
                while x not in seen:
                    seen.add(x)
                    x=p[x]
                if len(seen)==n and x==0:
                    one_cycle += prod(A[i][p[i]] for i in idx)
            roots=sum(prod(A[p[i]][p[(i+1)%n]] for i in idx) for p in perms)
            require(roots==n*one_cycle)
            matrices+=1
            cycles+=len(perms)
    count=0
    for edges,w,z in ((((0,1,1),(1,0,2),(0,1,1),(1,2,4),(2,1,5)),0,1),
                      (((0,0,1),(0,1,2),(1,0,3),(0,1,2),(1,0,4)),0,0)):
        labeled=[]
        for p in permutations(range(len(edges))):
            if edges[p[0]][0]==w and edges[p[-1]][1]==z and all(edges[p[i]][1]==edges[p[i+1]][0] for i in range(len(p)-1)):
                labeled.append(p)
        words={tuple(edges[i] for i in p) for p in labeled}
        outer={tuple((edges[i][0],edges[i][1]) for i in p) for p in labeled}
        mult=prod(factorial(n) for n in Counter(edges).values())
        outer_mult=prod(factorial(n) for n in Counter((a,b) for a,b,_ in edges).values())
        require(len(labeled)==len(words)*mult==len(outer)*outer_mult)
        # Add root-fixed dummy and enumerate outgoing last-exit trees.
        base=edges+((z,w,-1),)
        V=sorted(set(a for a,_,_ in base)|set(b for _,b,_ in base))
        others=[v for v in V if v!=z]
        out={v:[i for i,(a,_,_) in enumerate(base) if a==v] for v in V}
        trees=0
        for picks in product(*(out[v] for v in others)):
            nxt={v:base[i][1] for v,i in zip(others,picks)}
            ok=True
            for v in others:
                seen=set()
                while v!=z and v not in seen:
                    seen.add(v)
                    v=nxt[v]
                ok &= v==z
            trees+=int(ok)
        require(len(labeled)==trees*prod(factorial(len(out[v])-1) for v in V))
        count+=len(labeled)
    print(f"Signed one-cycle selector: {matrices} matrices, {cycles} exact rooted enumerations")
    print(f"Fixed-root open BEST and label quotient: {count} enumerated paths")


if __name__ == "__main__":
    main()
