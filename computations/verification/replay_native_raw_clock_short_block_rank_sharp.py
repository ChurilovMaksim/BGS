#!/usr/bin/env python3
"""Short-window rank certificate guards (exact stdlib).

The finite-field Jacobian tests are evaluations on the generator-phase
torus, not floating or finite-field substitutions for the physical kick.
Additional exact rational fixtures exercise the valuation and ties.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import isqrt, gcd
from itertools import product
from fractions import Fraction as Q
from collections import Counter


def mul(a, b):
    x, y = a
    r, s = b
    return x*r-y*s, x*s+y*r


def laurent(a, b):
    c = {}
    for (i, j), u in a.items():
        for (p, q), v in b.items():
            z = i+p, j+q
            r, s = c.get(z, (0, 0))
            x, y = mul(u, v)
            c[z] = r+x, s+y
    return c


def symbol():
    # Raw Fourier weights, scaled by 4000.
    a = {(0, 0):(2,0), (0, 7):(-1,0), (0,-7):(-1,0)}
    b = {(0, 0):(2,0), (0, 1):(1,0), (0,-1):(1,0)}
    c = {(0, 0):(100,0), (0, 1):(0,-5), (0,-1):(0,5),
         (1, 0):(-3,-4), (-1,0):(-3,4)}
    d = laurent(laurent(a, b), c)
    assert d.pop((0, 0)) == (400, 0)
    for j in [-7, 7]:
        x, y = d[0, j]
        d[0, j] = x+2000, y
    d = {v:w for v,w in d.items() if w != (0, 0)}
    assert len(d) == 32 and sum(abs(x)+abs(y) for x,y in d.values()) == 4744
    assert all(d[-i,-j] == (x,-y) for (i,j),(x,y) in d.items())
    return d



def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def mm(a,b,p):
    return [[sum(x*y for x,y in zip(row,col)) % p
             for col in zip(*b)] for row in a]


def scale(a,x,p):
    return [[v*x % p for v in row] for row in a]


def add(a,b,p):
    return [[(x+y) % p for x,y in zip(r,s)] for r,s in zip(a,b)]


def inv_rank(a,p):
    n = len(a)
    z = [r.copy()+s for r,s in zip(a,eye(n))]
    k = 0
    for j in range(len(a[0])):
        pivot = next((u for u in range(k,n) if z[u][j]),None)
        if pivot is None:
            continue
        z[k],z[pivot] = z[pivot],z[k]
        w = pow(z[k][j], -1,p)
        z[k] = [w*x % p for x in z[k]]
        for u in range(n):
            if u == k:
                continue
            w = z[u][j]
            z[u] = [(x-w*y)%p for x,y in zip(z[u],z[k])]
        k += 1
    return k,[r[-n:] for r in z]


def physical(n,p,unit):
    i = pow(unit,n,p)
    zeta = pow(unit,4,p)
    assert i*i % p == p-1 and pow(zeta,n,p) == 1 and zeta != 1
    f = symbol()
    a = [[0]*n for _ in range(n)]
    for r in range(n):
        for (u,v),(x,y) in f.items():
            c = (r+u) % n
            a[r][c] += (x+i*y)*pow(zeta,(v*(r+u*pow(2,-1,n)))%n,p)
            a[r][c] %= p
    b = [[pow(zeta,(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y)) % n,p)
          for y in range(n)] for x in range(n)]
    return a,b



def tr(a,p):
    return sum(a[j][j] for j in range(len(a))) % p


def mpow(a,k,p):
    z = eye(len(a))
    while k:
        if k & 1:
            z = mm(z,a,p)
        a = mm(a,a,p)
        k >>= 1
    return z


def jacobian(n,p,unit,roots):
    assert n in (3,5) and len(set(roots)) == n
    assert not any(p % j == 0 for j in range(2,isqrt(p)+1))
    a,c = physical(n,p,unit)
    ps = []
    for r in roots:
        z = eye(n)
        for s in roots:
            if s != r:
                f = scale(add(a,scale(eye(n),-s,p),p),pow(r-s,-1,p),p)
                z = mm(z,f,p)
        assert mm(z,z,p) == z and mm(a,z,p) == scale(z,r,p)
        assert tr(z,p) == 1
        ps.append(z)
    values = [3,5] if n == 3 else list(range(2,n+1))
    prod = 1
    for u in values:
        prod = prod*u % p
    values.append(pow(prod,-1,p))
    w = scale(eye(n),0,p)
    for x,b in zip(values,ps):
        w = add(w,scale(b,x,p),p)
    u = mm(w,c,p)
    rank,v = inv_rank(u,p)
    assert rank == n and mm(u,v,p) == eye(n)
    out = []
    for g,M in ((1,n+1),(2,2*(n+1)),(5,5*(n+1)),(3,n+2),(5,n+2)):
        rows = []
        for j in range(1,n):
            m = M+g*(j-1)
            t,y = mpow(u,m,p),mpow(v,m,p)
            dt = [tr(mm(b,t,p),p) for b in ps]
            dy = [tr(mm(b,y,p),p) for b in ps]
            df = [m*(x*tr(y,p)-z*tr(t,p)) % p for x,z in zip(dt,dy)]
            assert sum(df) % p == 0
            rows.append([(x-df[-1]) % p for x in df[:-1]])
        out.append(inv_rank(rows,p)[0])
    print("phase Jacobian N, p, ranks (three dilates, two odd steps):",n,p,out)
    assert out == [n-1]*5


def phases():
    jacobian(3,73,3,[18,43,69])
    jacobian(5,6101,638,[269,2441,2656,3253,3583])


def residue(x,p):
    t = Q(x)
    return t.numerator*pow(t.denominator,-1,p) % p


def euler():
    # For f1=x^2*y*(1+1/z), f2=y*z^2*(1+1/x), use
    # h=(1,-2,1); leading exponent rows are (2,1,0),(0,1,2).
    p = 1009
    for x,z in ((Q(1,p),Q(1,p**3)), (Q(7,p**2),Q(2,p))):
        u,v = 1/(1+z),1/(1+x)
        cx,cz = u*(2+v)/(4-u*v),v*(2+u)/(4-u*v)
        assert residue(cx,p) == residue(cz,p) == 0
        assert 2*(1+cx)-2-u*(1+cz) == 0
        assert -v*(1+cx)-2+2*(1+cz) == 0


def newton(levels,units,p):
    # Finite p-adic analogue: Lambda_i=c_i*p^(-a_i), D Lambda_i=a_i*Lambda_i.
    roots = [Q(p)**(-a)*c for a,c in zip(levels,units)]
    e,b = [Q(1)],[Q(0)]
    for a,x in zip(levels,roots):
        e.append(Q(0))
        b.append(Q(0))
        for i in range(len(e)-1,0,-1):
            b[i] += (b[i-1]+a*e[i-1])*x
            e[i] += e[i-1]*x
    for i,w in enumerate(e):
        assert residue(w*Q(p)**sum(levels[:i]),p) != 0
        assert residue(b[i]/w,p) == sum(levels[:i])%p
    n = len(roots)
    for j,x in enumerate(roots,1):
        T = [(-1)**i*w*x**(n-i) for i,w in enumerate(e)]
        assert sum(T) == 0
        assert [residue(z/T[j-1],p) for z in T] == [
            1 if i == j-1 else p-1 if i == j else 0 for i in range(n+1)]
        num = -sum(T[i]*b[i]/e[i] for i in range(n+1))
        den = sum(T[i]*(n-i) for i in range(n+1))
        assert residue(den/T[j-1],p) == 1
        assert num/den == levels[j-1]
    return roots


def filters():
    p = 1009
    count = cancelled = 0
    for levels,units in (([5,4,3,2,1,0], [1,-1,1,1,1,1]),
                         ([8,5,4,3,1,0], [1,3,-2,2,-3,2])):
        roots = newton(levels,units,p)
        for g in (1,2,5):
            pairs = [(a-b,(x/y)**g) for a,x in zip(levels,roots)
                     for b,y in zip(levels,roots)]
            for beta in sorted({a for a,x in pairs if a>0},reverse=True):
                higher = [x for a,x in pairs if a>beta]
                ties = [x for a,x in pairs if a==beta]
                # Construct P(X) for one highest-residue system per level.
                poly = [Q(1)]
                for x in higher:
                    poly = [u-v/x for u,v in zip(poly+[0],[0]+poly)]
                assert len(poly) == 1+len(higher)
                for a,x in pairs:
                    z = Q(0)
                    for c in reversed(poly):
                        z = x*z+c
                    assert z == 0 if a>beta else residue(z,p)==1
                M = 7
                t0 = ties[0]
                rows = []
                for m in range(M,M+len(ties)):
                    # Direct reduction after dividing through by t0^m.
                    u = g*beta*sum(pow(residue(x/t0,p),m,p) for x in ties)%p
                    rows.append(u)
                assert any(rows)
                cancelled += int(not rows[0])
                count += 1
    assert (count,cancelled)==(36,2)
    print("filtered ties: levels, leading cancellations:",count,cancelled)


def multiplicities():
    examples = levels_seen = 0
    for mask in range(1,2**11):
        values = [j for j in range(11) if mask & (1 << j)]
        if len(values) < 2:
            continue
        c = Counter(a-b for a in values for b in values if a>b)
        assert len(c)>=len(values)-1
        total = 0
        for j,d in enumerate(sorted(c,reverse=True),1):
            assert c[d] <= j
            total += c[d]
            assert total <= j*(j+1)//2
            levels_seen += 1
        examples += 1
    assert (examples,levels_seen) == (2036,14188)
    assert 800*Q(4744,4000)<949 and 2*949+1 == 1899
    print("integer level sets, distinct gap cases:",examples,levels_seen)


def difference(a,b):
    return tuple(x-y for x,y in zip(a,b))


def exact_rank(vectors):
    # Every tested square minor has size <=4 and entries of modulus <=2.
    # Therefore abs(det) <= 4!*2^4 < 1009.
    # Incremental row span avoids an oversized witness matrix.
    basis = []
    for v in vectors:
        row = [x % 1009 for x in v]
        if inv_rank(basis+[row],1009)[0] > len(basis):
            basis.append(row)
        if len(basis) == len(row):
            break
    return len(basis)


def ordered(points,t):
    def score(z):
        return sum(x*y for x,y in zip(z,t))
    assert len({score(z) for z in points}) == len(points)
    return sorted(points,key=score,reverse=True)


def geometry():
    totals = [0,0,0,0,0]
    for dim,bound in ((2,2),(3,1),(4,1)):
        grid = list(product(range(bound+1),repeat=dim))
        if dim == 4:
            # Hypercube, cross-polytope and translated simplex.
            clouds = [grid,
                      [tuple(s if j==i else 0 for j in range(dim))
                       for i in range(dim) for s in (-1,1)],
                      [x for x in grid if sum(x) >= dim-1]]
        else:
            clouds = [[x for j,x in enumerate(grid) if mask & (1<<j)]
                      for mask in range(1<<len(grid)) if mask.bit_count()>=dim+1]
        # Base five refines every prescribed coarse integer ordering to a
        # strict one on the distinct level differences (coordinates <=2).
        directions = [tuple(5**dim*w+5**j for j,w in enumerate(v))
                      for v in product((-1,0,1),repeat=dim)]
        for points in clouds:
            pairs = [(a,b) for a in points for b in points if a!=b]
            ds = Counter(difference(a,b) for a,b in pairs)
            if exact_rank(list(ds)) != dim:
                continue
            for t in directions:
                if exact_rank(ordered(points,t)[:dim]) == dim:
                    break
            else:
                raise AssertionError(("levels",points))
            for t in directions:
                gaps = ordered(ds,t)[:dim]
                if exact_rank(gaps) == dim:
                    break
            else:
                raise AssertionError(("gaps",points))
            top,*_,low = ordered(points,t)
            assert gaps[0] == difference(top,low)
            seen = set()
            total = 0
            for j,z in enumerate(gaps,1):
                assert 1<=ds[z]<=2
                total += ds[z]
                assert total<=min(2*j-1,len(points)-1-dim+j)
                totals[3] += 1
                totals[4] += int(ds[z]==2)
                for a,b in pairs:
                    if difference(a,b)!=z:
                        continue
                    assert a==top or b==low
                    for vertex in (a,b):
                        if vertex != top and vertex != low:
                            assert vertex not in seen
                            seen.add(vertex)
            totals[dim-2] += 1
    assert totals == [458,151,3,1381,156]
    print("clouds 2D/3D/4D, gap levels, double stars:",totals)


def ap_parity():
    fails = 0
    for M,g in product(range(1,97),repeat=2):
        odd = (g//gcd(M,g))%2 == 1
        # An exact complex root eta of order q with eta^M=-1, eta^g=1
        # exists precisely when q is even, M=q/2 mod q, and q divides g.
        collision = any(g%q==0 and M%q==q//2 for q in range(2,g+1,2))
        assert collision != odd
        fails += int(collision)
    assert fails == 3071
    print("AP tests, pairs permitting a double-residue obstruction:",96**2,fails)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    phases()
    euler()
    filters()
    multiplicities()
    geometry()
    ap_parity()


if __name__ == "__main__":
    main()
