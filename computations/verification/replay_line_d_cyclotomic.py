"""TRACE-153. Integer periodic recurrence and exact roots of unity, m=3..7.
Uses D3 and the strong-kick grouping rule. No sampling or gap estimates.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd
from sympy import Matrix, Poly, cyclotomic_poly, symbols, isprime, primitive_root


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def fixed(m,d):
    for a in range(d):
        for b in range(d):
            w=[a,b]
            for _ in range(m):
                w.append((6*w[-1]-w[-2])%d)
            if w[-2:]==[a,b]:
                yield tuple(w[:-2])


def lift(w,d):
    v=[6*x-w[i-1]-w[(i+1)%len(w)] for i,x in enumerate(w)]
    require(all(x%d==0 for x in v),'nonperiodic vector')
    return tuple(x//d for x in v)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def orbit(w):
    return {v[i:]+v[:i] for v in (w,w[::-1]) for i in range(len(w))}


def strong_limit(points,d,group,sizes,B):
    # For w=w0+4y modulo d and h=Hy/d, shifting n by h in D3 gives
    # relative phase h.(2y-w)/d at s=1. Multiply by inverse(s) at a unit s.
    w0=group[0]
    phases={}
    for y in points:
        w=tuple((a+4*b)%d for a,b in zip(w0,y))
        if w in group:
            h=lift(y,d)
            k=(2*dot(h,y)-dot(h,w))%d
            require(phases.setdefault(w,k)==k,'phase depends on lift')
    require(len(phases)==len(group),'missing phase')
    cross=Counter()
    for w in group:
        for v in group:
            if w!=v:
                cross[(phases[w]-phases[v])%d]+=sizes[w]*sizes[v]
    X=symbols('X')
    phi=Poly(cyclotomic_poly(d,X),X)
    values=Counter()
    for u in range(d):
        if gcd(d,u)==1:
            coeff={(u*k%d,):v for k,v in cross.items()}
            r=Poly.from_dict(coeff,X).rem(phi)
            values[str(r.as_expr())]+=1
    expected=({'-16':32} if len(w0)==4 else
              {'-1008*X**168 + 1008*X**112 - 744':96,
               '1008*X**168 - 1008*X**112 - 1752':96})
    require(dict(values)==expected,'wrong exact residue or multiplicity')
    print('K=1 limit',B,'+ polynomial /',sum(sizes.values()),dict(sorted(values.items())))


def replay(m,expected,collision_size):
    H=Matrix(m,m,lambda i,j:6 if i==j else -int((i-j)%m in (1,m-1)))
    D=int(H.det())
    d=D//gcd(D,*map(int,H.adjugate()))
    points=set(fixed(m,d))
    require(len(points)==D,'determinant count')
    radical=[(lift(y,4),y) for y in fixed(m,4)]
    def supported(w):
        return all((d*dot(g,y)-2*dot(g,w))%(2*d)==0 for g,y in radical)
    q=1+d*(10**10//d+1)
    while not isprime(q):
        q+=d
    z=pow(int(primitive_root(q)),(q-1)//d,q)
    powers=[pow(z,i,q) for i in range(d)]
    require(len(set(powers))==d and pow(z,d,q)==1,'root order')
    remaining,multisets,pairs=points.copy(),set(),set()
    sizes,by_first={},defaultdict(list)
    while remaining:
        w=min(orbit(remaining.pop()))
        o=orbit(w)
        require(o<=points,'orbit escaped')
        remaining.difference_update(o)
        key=tuple(sorted(w))
        require(key not in multisets,'multiset fails to separate')
        multisets.add(key)
        a,b=[sum(powers[k*x%d] for x in w)%q for k in (1,2)]
        require((a,b) not in pairs,'two frequencies inconclusive')
        pairs.add((a,b))
        if supported(w):
            sizes[w]=len(o)
            by_first[a].append(w)
    total=sum(sizes.values())
    require(total*len(radical)==D,'support mass')
    B=Fraction(sum(n*n for n in sizes.values()),total)
    require(B==expected,'dihedral moment')
    bad=[g for g in by_first.values() if len(g)>1]
    require(sorted(map(len,bad))==([collision_size] if collision_size else []),'collisions')
    print(m,D,d,q,z,len(multisets),total,B,sorted(map(len,bad)))
    for group in bad:
        for w in group:
            require(d%2==0 and sorted(w)==sorted((x+d//2)%d for x in w),'nonzero sum')
        strong_limit(points,d,sorted(group),sizes,B)


if __name__=='__main__':
    print('m D d prime root classes support B collision-sizes')
    for m,(value,size) in enumerate(zip(
            ('235/49','61/12','15801/1681','27417/2450','788019/57121'),
            (0,2,0,26,0)),3):
        replay(m,Fraction(value),size)
