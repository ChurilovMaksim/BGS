#!/usr/bin/env python3
"""Exact finite checks for the log-scale switched-sector hard exclusions."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from functools import lru_cache
from itertools import combinations, product
from random import Random


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & mask


def connected_from_components(n, present):
    """Independent coefficient via enumeration of the component of vertex zero."""
    @lru_cache(maxsize=None)
    def all_graphs(A):
        return int(not any(A >> a & 1 and A >> b & 1 for a, b in present))

    @lru_cache(maxsize=None)
    def connected(A):
        least = A & -A
        return all_graphs(A) - sum(
            connected(least | s) * all_graphs(A ^ least ^ s)
            for s in subsets(A ^ least)
            if s != A ^ least
        )
    return connected((1 << n) - 1)


def kruskal(n, edges, G):
    parent = list(range(n))
    def root(a):
        while parent[a] != a:
            a = parent[a]
        return a
    tree = 0
    for i, (a, b) in enumerate(edges):
        if G >> i & 1:
            a, b = root(a), root(b)
            if a != b:
                parent[a] = b
                tree |= 1 << i
    return tree if tree.bit_count() == n - 1 else None


def interval_top(n, edges, present, tree):
    # A non-tree edge is optional precisely when its endpoints connect using
    # earlier tree edges, i.e. its weight is greater than its path maximum.
    parent = list(range(n))
    def root(a):
        while parent[a] != a:
            a = parent[a]
        return a
    top = tree
    for i, (a, b) in enumerate(edges):
        a,b = root(a),root(b)
        if tree >> i & 1:
            assert a != b
            parent[a] = b
        elif present >> i & 1 and a == b:
            top |= 1 << i
    return top


def penrose_graphs():
    rng = Random(20261208)
    masks = spans = intervals = 0
    for n in range(2,7):
        edges = tuple(combinations(range(n),2))
        full = (1 << len(edges)) - 1
        check = tuple(range(full+1)) if n<=5 else (
            0,full,*rng.sample(range(1,full),64)
        )
        for present in check:
            groups = {}
            alt = 0
            for G in subsets(present):
                tree = kruskal(n,edges,G)
                if tree is None:
                    continue
                groups.setdefault(tree,set()).add(G)
                alt += (-1)**G.bit_count()
                spans += 1
            for tree, group in groups.items():
                top = interval_top(n,edges,present,tree)
                assert group == {tree|s for s in subsets(top ^ tree)}
                assert sum((-1)**G.bit_count() for G in group) == (
                    (-1)**tree.bit_count() if top == tree else 0
                )
                intervals += 1
            pc = connected_from_components(
                n,tuple(e for j,e in enumerate(edges) if present>>j&1)
            )
            assert pc == alt and abs(pc) <= len(groups)
            masks += 1
    return masks,spans,intervals


def seeded_trees():
    """Compare exact conditional tree probabilities to the leaf-product bound."""
    rng = Random(22122026)
    W = tuple(product(range(3),repeat=4))
    weight = tuple((2,3,5)[a]*(2,3,5)[b]*(2,3,5)[c]*(2,3,5)[d] for a,b,c,d in W)
    total = sum(weight)
    sub = tuple({w[:3],w[1:]} for w in W)
    bad = tuple(tuple(bool(s&t) for t in sub) for s in sub)
    cap = max(sum(q for q,b in zip(weight,edges) if b) for edges in bad)
    assert 0 < 4*cap < 4*total
    checked = 0
    for h in range(1,10):
        for seeds in range(5): # 0: a completely unrooted component.
            for _ in range(15):
                frozen = tuple(rng.randrange(len(W)) for _ in range(seeds))
                root_edges = tuple(any(bad[j][i] for j in frozen) for i in range(len(W)))
                pre = [None] + [rng.randrange(i) for i in range(1,h+1)]
                if seeds == 0:
                    nodes = range(h) # h ordinary vertices, root word remains free.
                else:
                    nodes = range(1,h+1)
                children = [[j for j in nodes if pre[j]==i] for i in range(h+1)]
                @lru_cache(maxsize=None)
                def message(i,parent_word):
                    numerator = 0
                    for j,q in enumerate(weight):
                        if parent_word == -2 and not root_edges[j]:
                            continue
                        if parent_word >= 0 and not bad[parent_word][j]:
                            continue
                        f = q
                        for c in children[i]:
                            f *= message(c,j)
                        numerator += f
                    return numerator
                if seeds:
                    value = 1
                    for i in children[0]:
                        value *= message(i,-2)
                    assert value <= (seeds*cap)**h
                else:
                    value = message(0,-1)
                    assert value <= total*cap**(h-1)
                if h<=2:
                    direct = 0
                    for word in product(range(len(W)),repeat=h):
                        if seeds and any(not root_edges[word[j-1]] if pre[j]==0
                                         else not bad[word[j-1]][word[pre[j]-1]]
                                         for j in nodes):
                            continue
                        if not seeds and any(not bad[word[j]][word[pre[j]]]
                                             for j in range(1,h)):
                            continue
                        f = 1
                        for j in word:
                            f *= weight[j]
                        direct += f
                    assert value==direct
                checked += 1
    return checked


def set_partitions(vertices):
    if not vertices:
        yield ()
        return
    first,*other = vertices
    for P in set_partitions(other):
        yield ((first,),)+P
        for i,C in enumerate(P):
            yield P[:i]+((first,)+C,)+P[i+1:]


def marked_network():
    """Group before integrating on a noncommuting, seed-dependent tensor sample."""
    p=1019
    z,o=(0,0),(1,0)
    add=lambda a,b:((a[0]+b[0])%p,(a[1]+b[1])%p)
    mul=lambda a,b:((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    bar=lambda a:(a[0],-a[1]%p)
    I=(o,z,z,o)
    def mm(A,B):
        return tuple(add(mul(A[2*i],B[j]),mul(A[2*i+1],B[j+2]))
                     for i in range(2) for j in range(2))
    def moment(X):
        return tuple(mul(X[2*a+x],bar(X[2*b+y]))
                     for a,b,x,y in product(range(2),repeat=4))
    def plus(A,B):
        return tuple(add(a,b) for a,b in zip(A,B))
    def scale(w,A):
        return tuple(mul((w%p,0),x) for x in A)
    q=lambda a:(a*pow(5,-1,p)%p,0)
    D=(o,z,z,(0,1))
    R=(q(3),q(4),q(-4),q(3))
    W=(I,D,R,mm(D,R))
    assert mm(D,R)!=mm(R,D)
    Q=tuple(map(moment,W))
    weights=(2,3,4,8)
    def forbid(i,j,x,y):
        return ((x+y+2*i+2*j)%5==0) or (x==y)
    def self_ok(i,x):
        return (i+2*x)%5!=1
    ordinary_names=(0,1,2)
    alpha,beta=(1,2,0),(2,0,1)
    rng=Random(3712026)
    count=nonreal=0
    for _ in range(26):
        a=rng.randrange(3)
        A=tuple(sorted(rng.sample(ordinary_names,a)))
        B=tuple(i for i in ordinary_names if i not in A)
        other_seed=rng.randrange(4)
        def network(moments,seed):
            tag=(sum(seed.values())+other_seed)%4
            RR=(W[0],W[1],W[2])
            SS=(W[tag],mm(W[(tag+1)%4],D),mm(R,W[(tag+2)%4]))
            T=z
            for a0,a1,a2,b0,b1,b2 in product(range(2),repeat=6):
                aa,bb=(a0,a1,a2),(b0,b1,b2)
                term=o
                for i in ordinary_names:
                    val=z
                    for a,b in product(range(2),repeat=2):
                        v=moments[i][8*a+4*b+2*aa[i]+bb[i]]
                        val=add(val,mul(v,mul(RR[i][2*aa[alpha[i]]+a],
                                             bar(SS[i][2*bb[beta[i]]+b]))))
                    term=mul(term,val)
                T=add(T,term)
            return T
        direct=z
        for x in product(range(4),repeat=3):
            if all(self_ok(i,x[i]) for i in ordinary_names) and all(
                not forbid(i,j,x[i],x[j]) for i,j in combinations(ordinary_names,2)
            ):
                ww=weights[x[0]]*weights[x[1]]*weights[x[2]]
                direct=add(direct,mul((ww,0),network(tuple(Q[j] for j in x),{i:x[i] for i in A})))
        grouped=z
        S={}
        for i in B:
            S[i]=tuple(z for _ in range(16))
            for j in range(4):
                if self_ok(i,j):
                    S[i]=plus(S[i],scale(weights[j],Q[j]))
        for seed_values in product(range(4),repeat=len(A)):
            seed=dict(zip(A,seed_values))
            if not all(self_ok(i,seed[i]) for i in A) or any(
                forbid(i,j,seed[i],seed[j]) for i,j in combinations(A,2)
            ):
                continue
            root=-1
            V=((root,)+B) if A else B
            for P in set_partitions(V):
                touched=tuple(sorted(i for C in P if len(C)>1 for i in C if i!=root))
                for vals in product(range(4),repeat=len(touched)):
                    v=seed|dict(zip(touched,vals))
                    if not all(self_ok(i,v[i]) for i in touched):
                        continue
                    fac=1
                    for i in v:
                        fac*=weights[v[i]]
                    for C in P:
                        if len(C)<2:
                            continue
                        actual=[]
                        for l,h in combinations(range(len(C)),2):
                            i,j=C[l],C[h]
                            if i==root:
                                badj=any(forbid(t,j,v[t],v[j]) for t in A)
                            elif j==root:
                                badj=any(forbid(i,t,v[i],v[t]) for t in A)
                            else:
                                badj=forbid(i,j,v[i],v[j])
                            if badj:
                                actual.append((l,h))
                        fac*=connected_from_components(len(C),tuple(actual))
                    if fac:
                        moments=tuple(Q[v[i]] if i in v else S[i] for i in ordinary_names)
                        grouped=add(grouped,mul((fac%p,0),network(moments,seed)))
        assert grouped==direct
        nonreal+=grouped[1]!=0
        count+=1
    assert nonreal
    return count,nonreal


def alternative_seed_geometry():
    """Intersecting original windows really require at most two prior names."""
    rng=Random(1086251)
    cases=wrap=0
    for m in range(22,87):
        for h in range(7,(m-1)//3+1):
            k=m//h
            extra=m-k*h
            gaps=[0]*k
            for _ in range(extra):
                gaps[rng.randrange(k)]+=1
            at=rng.randrange(m)
            named=[]
            for g in gaps:
                named.append({(at+j)%m for j in range(h)})
                at=(at+h+g)%m
            for u in range(m):
                cand={(u+j)%m for j in range(h)}
                seeds=sum(bool(cand&w) for w in named)
                assert seeds<=2
                wrap+=int(u+h>m and seeds==2)
                cases+=1
    assert wrap
    return cases,wrap


if __name__=="__main__":
    graphs,connected,intervals=penrose_graphs()
    trees=seeded_trees()
    nets,nonreal=marked_network()
    windows,wrap=alternative_seed_geometry()
    print(f"PASS: {graphs} forbidden graphs, {connected} connected subgraphs, "
          f"{intervals} Penrose intervals, {trees} seeded leaf bounds, "
          f"{nets} noncommutative tensor comparisons ({nonreal} nonreal), "
          f"{windows} alternative starts ({wrap} wrapping two-name cases).")
