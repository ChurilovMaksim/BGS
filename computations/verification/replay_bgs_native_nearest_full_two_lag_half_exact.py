"""Finite exact directional transfer control, independent of stationarity."""
from collections import defaultdict
from itertools import product
from math import prod

def test(A,B,k):
    d=len(A)
    pairs=list(product(range(d),repeat=2))
    words=list(product(range(d),repeat=k))
    ca=defaultdict(int); ct=defaultdict(int)
    top={x:prod(A[x[i]][x[(i+1)%k]] for i in range(k)) for x in words}
    bot={y:prod(B[y[i]][y[(i+1)%k]] for i in range(k)) for y in words}
    for x,y in product(words,repeat=2):
        u=sum(x[i]==y[i] for i in range(k))
        v=sum(x[(i+1)%k]==y[i] for i in range(k))
        ca[u,v]+=top[x]*bot[y]
    for root in pairs:
        state={(root,0,0):1}
        for _ in range(k):
            nxt=defaultdict(int)
            for ((x,y),u,v),z in state.items():
                for p,q in pairs:
                    nxt[(p,q),u+(x==y),v+(p==y)]+=z*A[x][p]*B[y][q]
            state=nxt
        for ((x,y),u,v),z in state.items():
            if (x,y)==root:
                ct[u,v]+=z
    if any(ca[u,v]!=ct[u,v] for u,v in product(range(k+1),repeat=2)):
        raise RuntimeError("contact coefficient mismatch")
    return sum(ca[u,v] for u,v in product(range((k+1)//2,k+1),repeat=2))

if __name__=="__main__":
    for A,B,kk in [
        ([[3,5],[-4,6]], [[7,-3],[2,-5]],range(1,8)),
        ([[8,-2,7],[-4,5,3],[2,-7,4]],[[-3,5,2],[5,7,-4],[7,1,6]],range(1,6)),
        ([[1,2,-3,4],[-5,6,7,8],[9,0,-1,-2],[-3,4,-5,6]],[[1,2,3,4],[5,6,7,8],[9,-1,-2,-3],[-4,5,6,7]],range(1,4))]:
        for k in kk:
            print(f"d={len(A)} k={k} hard intersection={test(A,B,k)}")
