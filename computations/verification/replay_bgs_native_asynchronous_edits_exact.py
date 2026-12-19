"""Exact finite controls for native asynchronous return bookkeeping.

The toy matrices and word enumerations are not a native spectral
calculation and do not prove the asymptotic statements.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product

def embeddings(x, y):
    """Oriented embedding, with fixed indices of short word."""
    k, m = len(x), len(y)
    for indices in combinations(range(m), k):
        for i in range(k):
            hit = indices[i:] + indices[:i]
            if tuple(y[t] for t in hit) == x:
                yield hit


def lifts(i, j, m):
    """Strictly between i and j, in forward cyclic direction."""
    if j <= i:
        j += m
    return tuple(t % m for t in range(i + 1, j))


def update(x, y, hit):
    """Move any chosen hit closer to the next hit without skipping a hit."""
    for i, t in enumerate(hit):
        gap = lifts(t, hit[(i+1) % len(x)], len(y))
        optional = [s for s in gap if y[s] == x[i]]
        if optional:
            yield hit[:i] + (optional[-1],) + hit[i+1:]


def require(is_true, reason):
    if not is_true:
        raise ArithmeticError(reason)

F = tuple(tuple(Fraction(j, 5) for j in row) for row in ((3,4),(4,-3)))


def weight(word, t):
    n=len(word)
    a=1
    for i,x in enumerate(word):
        a *= F[x][word[(i+1)%n]] * t**(1+x)
    return a


def link(x,y,q,t):
    ans=0
    for extra in product(range(len(F)), repeat=q):
        if x in extra:
            continue
        v=(x,*extra,y)
        summand=1
        for a,b in zip(v,v[1:]):
            summand*=F[a][b]*t**(1+a)
        ans+=summand
    return ans


def comps(total,k):
    if k==1:
        yield (total,)
    else:
        for i in range(total+1):
            for rem in comps(total-i,k-1):
                yield (i,*rem)


def direct(k,d,u,v):
    out=defaultdict(Fraction)
    for x in product(range(len(F)), repeat=k):
        wx=weight(x,u)
        for y in product(range(len(F)), repeat=k+d):
            wy=weight(y,v)
            for hit in embeddings(x,y):
                if not tuple(update(x,y,hit)):
                    r=sum(bool(lifts(a,hit[(j+1)%k], k+d)) for j,a in enumerate(hit))
                    out[r]+=wx*wy
    return out


def sewn(k,d,u,v):
    out=defaultdict(Fraction)
    for q in comps(d,k):
        r=sum(vv>0 for vv in q)
        # Require that the first matched edge is a distinguished nonempty gap.
        if not q[0]:
            continue
        for x in product(range(len(F)),repeat=k):
            wx=weight(x,u)
            for j,a in enumerate(x):
                wx*=link(a,x[(j+1)%k],q[j],v)
            out[r]+=wx*Fraction(k*(k+d),r)
    return out

def two_delete_embeddings(x,y):
    n=len(x)
    out=[]
    for a,b in product(range(n),repeat=2):
        i=tuple((a+j)%n for j in range(1,n))
        q0=tuple((b+j)%n for j in range(1,n))
        xx=tuple(x[j] for j in i)
        for t in range(n-1):
            q=q0[t:]+q0[:t]
            if xx==tuple(y[j] for j in q):
                edges=frozenset(zip(i,q))
                out.append((a,b,edges))
    return out

nF=len(F)


def base(x,y,u):
    return u**(1+x)*F[x][y]


def pair(x,y,u,v):
    return base(x,y,u)*base(x,y,v)


def joint(x,y,u,v):
    return sum(base(x,a,u)*base(a,y,u)*base(x,b,v)*base(b,y,v)
               for a,b in product(range(nF),repeat=2) if a!=b and a!=x and b!=x)


def joint_inclusion(x,y,u,v):
    unconstrained = sum(base(x,a,u)*base(a,y,u)*base(x,b,v)*base(b,y,v)
                        for a,b in product(range(nF),repeat=2) if a!=b)
    left = base(x,x,u)*base(x,y,u)*link(x,y,1,v)
    right = base(x,x,v)*base(x,y,v)*link(x,y,1,u)
    return unconstrained-left-right


def evaluate_direct(n,u,v):
    joint_ans=separate_ans=Fraction(0)
    words=tuple(product(range(nF),repeat=n))
    for x,y in product(words,repeat=2):
        wx=weight(x,u)
        wy=weight(y,v)
        for a,b,edges in two_delete_embeddings(x,y):
            if x[a]==x[(a-1)%n] or y[b]==y[(b-1)%n]:
                continue
            if ((a-1)%n,(b-1)%n) not in edges:
                separate_ans+=wx*wy
            elif x[a]!=y[b]:
                joint_ans+=wx*wy
    return joint_ans,separate_ans


def evaluate_sewn(n,u,v):
    ja=sa=Fraction(0)
    k=n-1
    for c in product(range(nF),repeat=k):
        ab=tuple(zip(c,c[1:]+c[:1]))
        local=joint(*ab[0],u,v)
        for a,b in ab[1:]:
            local*=pair(a,b,u,v)
        ja+=local*n*n
        for ell in range(1,k):
            a,b=ab[0]
            local=link(a,b,1,u)*base(a,b,v)
            for i,(a,b) in enumerate(ab[1:],1):
                local*=base(a,b,u)*link(a,b,1,v) if i==ell else pair(a,b,u,v)
            sa+=local*n*n
    return ja,sa

def run_one_way():
    checks=0
    for q in range(1,8):
        for x in range(len(F)):
            got=sum(F[x][y]*link(x,y,q,1) for y in range(len(F)))
            require(got==0, f"exact right null: q={q}, x={x}")
            checks+=1
    for k in range(1,6):
        for d in range(1,4):
            for u,v in [(Fraction(1),Fraction(1)),(Fraction(2,3),Fraction(-3,4))]:
                a,b=direct(k,d,u,v),sewn(k,d,u,v)
                for r in range(1,d+1):
                    require(a[r]==b[r],f"root count and exact sewing: {k,d,r,u,v,a[r],b[r]}")
                    checks+=1
    return checks


def run_joint():
    checks=0
    for u,v in [(Fraction(1),Fraction(1)),(Fraction(2,3),Fraction(-3,4))]:
        for x,y in product(range(nF),repeat=2):
            require(joint(x,y,u,v)==joint_inclusion(x,y,u,v), "joint veto inclusion-exclusion")
            checks+=1
        for n in range(2,7):
            require(evaluate_sewn(n,u,v)==evaluate_direct(n,u,v), "joint/separate root factors")
            checks+=2
    for x in range(nF):
        require(sum(joint(x,y,1,1) for y in range(nF))==0,"joint right null")
        checks+=1
    return checks


def test_typed_nonminimal():
    x = (2, 0, 0, 1, 0, 3)
    y = (2, 0, 0, 1, 0, 1, 3)
    # A full match exists but there is also a bona fide minor scan with
    # multiple backwards changes, invalidating a constant-run-only rule.
    g = ((0, 0), (1, 2), (2, 4), (3, 5), (5, 6))
    full = ((0,0), (1,1), (2,2), (3,3), (4,4), (5,6))
    need = require
    for (i,j),(i1,j1) in zip(g,g[1:]+g[:1]):
        A=set(x[a] for a in lifts(i,i1,len(x)))
        B=set(y[b] for b in lifts(j,j1,len(y)))
        need(x[i]==y[j] and x[i] not in A and y[j] not in B and not A&B,
             "typed nonmaximal local pattern")
    need(all(x[i]==y[j] for i,j in full), "full augmentation witness")
    need(len(set(g)-set(full)) == 3, "the propagation exceeds one move")
    return 3


if __name__=="__main__":
    print(f"{run_one_way()} exact one-way rooted sewing and local nulls")
    print(f"{run_joint()} exact joint veto and separate-gap/rooting identities")
    print(f"{test_typed_nonminimal()} exact typed nonmaximal correction guards")
    print("Finite controls only; no native spectral computation.")
