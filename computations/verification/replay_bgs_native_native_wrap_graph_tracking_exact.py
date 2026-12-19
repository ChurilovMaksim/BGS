"""Finite exact test of reachable-set aggregation with overlapping graph witnesses."""
from itertools import combinations, product

DIM = 3
G = ((1, -2, 0), (0, 1, 1), (-1, 0, 2))
I = tuple(tuple(int(i==j) for j in range(DIM)) for i in range(DIM))
Z = tuple(tuple(0 for _ in range(DIM)) for _ in range(DIM))
# row, column, signed weight, compatible mesh centers.
WRAPS = (
    (0, 1, -3, frozenset((0, 1))),
    (1, 2, 2, frozenset((1, 2))),
    (2, 0, 5, frozenset((0, 2))),
    (0, 2, 1, frozenset((2,))),
    (2, 1, -2, frozenset((1, 2))),
    (1, 0, 3, frozenset()),
)
COLORS = (0,1,2)

def add(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(DIM)) for i in range(DIM))

def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(DIM))
                       for j in range(DIM)) for i in range(DIM))

def powers(n):
    ps=[I]
    for _ in range(n):
        ps.append(mul(G,ps[-1]))
    return ps

def matrix(rows):
    a=[[0]*DIM for _ in range(DIM)]
    for i,j,w,_ in rows:
        a[i][j]+=w
    return tuple(map(tuple,a))

def linked(x,y,h):
    return y in ((x+h)%3,(x+1+h)%3) if h%2 else y == (x+h)%3

def feasible(edges, gaps):
    for seq in product(COLORS,repeat=len(edges)):
        if all(a in e[3] for a,e in zip(seq,edges)) and all(
                linked(x,y,h) for x,y,h in zip(seq,seq[1:],gaps)):
            return True
    return False

def brute(n,dates,ps):
    distances=[b-a for a,b in zip(dates, dates[1:])]
    result=Z
    for edges in product(WRAPS,repeat=len(dates)):
        if not feasible(edges,distances):
            continue
        a=ps[dates[0]]
        for k,e in enumerate(edges):
            if k:
                a=mul(ps[distances[k-1]-1],a)
            a=mul(matrix((e,)),a)
        result=add(result,mul(ps[n-1-dates[-1]],a))
    return result

def automaton(n,dates,ps):
    a={None:ps[dates[0]]}
    for i,t in enumerate(dates):
        h=t-dates[i-1] if i else None
        new={}
        for state,total in a.items():
            pre=mul(ps[h-1],total) if i else total
            by={}
            for edge in WRAPS:
                S=edge[3] if state is None else frozenset(
                    c for c in edge[3] if any(linked(a,c,h) for a in state))
                if S:
                    by.setdefault(S,[]).append(edge)
            for S,mask in by.items():
                new[S]=add(new.get(S,Z),mul(matrix(mask),pre))
        a=new
    b=Z
    for v in a.values():
        b=add(b,v)
    return mul(ps[n-1-dates[-1]],b)

def main():
    count=0
    for n in range(1,8):
        ps=powers(n)
        for k in range(1,min(4,n)+1):
            for dates in combinations(range(n),k):
                if automaton(n,dates,ps)!=brute(n,dates,ps):
                    raise ValueError((n,dates))
                count+=1
    print(f'exact signed reachable-set transfer vs brute existential witnesses: {count} controls')

if __name__=='__main__':
    main()
