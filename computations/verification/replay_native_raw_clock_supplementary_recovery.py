#!/usr/bin/env python3
"""Exact finite fixtures for supplementary-clock recovery.

The finite-field example tests the formal jets at two distinct, regular
three-point branches over the same pair of base observations. It is not
a claim of genericity in positive characteristic or spectral conditioning.
Integer tests below separately check the valuation and exponent budgets.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations
from math import gcd, factorial

P = 211
M = (4,5)
A = (2,44,1)
B = (3,43,1)
D = 11
EDGES = tuple(permutations(range(3),2))


def plus(*series):
    return [sum(a)%P for a in zip(*series)]


def mul(u,v):
    return [sum(u[j]*v[k-j] for j in range(k+1))%P for k in range(min(len(u),len(v)))]


def scale(c,u):
    return [(c*z)%P for z in u]


def der(u):
    return [k*x%P for k,x in enumerate(u) if k]


def exp0(u):
    assert u[0] == 0
    out = [1]
    for n in range(1,len(u)):
        out.append(sum(j*u[j]*out[n-j] for j in range(1,n+1))*pow(n,-1,P)%P)
    return out


def ratio(x,i,j):
    return x[i]*pow(x[j],-1,P)%P


def edge(x,w,i,j,m):
    h = plus(w[i],scale(-1,w[j]))
    return scale(pow(ratio(x,i,j),m,P),exp0(scale(m,h)))


def data(x,w,m):
    return plus([3]+[0]*D,*(edge(x,w,i,j,m) for i,j in EDGES))


def jacobian(x,w):
    return [[plus(*(scale(m*((i==q)-(j==q)),edge(x,w,i,j,m)) for i,j in EDGES))
             for q in range(2)] for m in M]


def det2(j):
    return plus(mul(j[0][0],j[1][1]),scale(-1,mul(j[0][1],j[1][0])))


def lift(x,gammas):
    w = [[0]*(D+1) for _ in range(3)]
    J = jacobian(x,w)
    c = pow(det2(J)[0],-1,P)
    target = [scale(data(x,w,m)[0],exp0([0,g]+[0]*(D-1)))
              for m,g in zip(M,gammas)]
    assert [v[0] for v in target]==[185,189]
    for k in range(1,D+1):
        a,b = [(t[k]-data(x,w,m)[k])%P for m,t in zip(M,target)]
        w[0][k] = (c*(J[1][1][0]*a-J[0][1][0]*b))%P
        w[1][k] = (c*(J[0][0][0]*b-J[1][0][0]*a))%P
    assert all(data(x,w,m)==t for m,t in zip(M,target))
    j = jacobian(x,w)
    delta = det2(j)
    for r,g in enumerate(gammas):
        assert plus(*(mul(der(w[q]),j[r][q]) for q in range(2)))==scale(g,target[r][:-1])
    return x,w,delta


def jets(branch,i,j,m,b):
    x,w,delta = branch
    h = plus(w[i],scale(-1,w[j]))
    f = ratio(x,i,j)
    raw = plus(*(scale(c,edge(x,w,i,j,m+l)) for l,c in enumerate(b)))
    col = [factorial(l)*a*pow(f,-m,P)%P for l,a in enumerate(raw)]
    hdot = der(h)
    numer = plus(*(scale(c,edge(x,w,i,j,l)) for l,c in enumerate(b)))
    for l in range(D+1):
        q = max(0,2*l-1)
        assert numer[0] == col[l]*pow(delta[0],q,P)%P
        if l==D:
            break
        if l==0:
            numer = mul(delta,plus(der(numer),scale(m,mul(hdot,numer))))
        else:
            numer = mul(delta,plus(mul(delta,der(numer)),
                         scale(m,mul(mul(delta,hdot),numer)),
                         scale(-q,mul(der(delta),numer))))
    return col


def determinant(a):
    n = len(a)
    out = 1
    a = [row[:] for row in a]
    for col in range(n):
        pivot = next((i for i in range(col,n) if a[i][col]),None)
        if pivot is None:
            return 0
        if pivot!=col:
            a[pivot],a[col] = a[col],a[pivot]
            out = -out
        x = a[col][col]
        out = out*x%P
        for i in range(col+1,n):
            c = a[i][col]*pow(x,-1,P)%P
            a[i] = [(t-c*s)%P for t,s in zip(a[i],a[col])]
    return out


def branches():
    gamma = (1,9)
    x,y = lift(A,gamma),lift(B,gamma)
    assert len({ratio(z,i,j) for z in (A,B) for i,j in EDGES})==12
    print("bare logarithmic determinants:",x[2][0],y[2][0])
    for b in ((1,),(7,-3,0,4),(2,0,0,3,-1,3,0,1)):
        m = 6*10**2*sum(M)+12*(len(b)-1)+1
        cols = [jets(branch,i,j,m,b) for branch in (x,y) for i,j in EDGES]
        det = determinant(cols)
        assert det!=0
        print("m, width, joint 12-class Wronskian mod 211:",m,len(b)-1,det)



def heights():
    vals = pairs = 0
    for n in range(3,9):
        for u in product(range(4),repeat=n):
            span = max(u)-min(u)
            mass = sum(max(a-b,0) for a,b in permutations(u,2))
            assert mass>=(n-1)*span
            vals += 1
        edges = [[(k==i)-(k==j) for k in range(n)]
                 for i,j in permutations(range(n),2)]
        for a,b in permutations(edges,2):
            d = [s-t for s,t in zip(a,b)]
            i,j = d.index(max(d)),d.index(min(d))
            assert d[i]-d[j]>=2
            e = d[:]
            e[i],e[j] = e[j],e[i]
            assert all(d[k]-e[k]==(d[i]-d[j])*((k==i)-(k==j)) for k in range(n))
            pairs += 1
    assert (vals,pairs)==(87360,6214)
    print("valuation tuples / transposed directed differences:",vals,pairs)


def exponents():
    cases = 0
    for h in range(1,20):
        for m in range(1,12):
            for n in range(1,9):
                for q in range(-8,9):
                    for support in ((0,),(1,3),(0,2,7)):
                        exps = [m+j for j in support]
                        assert (sorted(q*t for t in exps)==sorted(n*t for t in exps))==(q==n)
                        for g in (1,5,6,9):
                            assert (all(t%h==0 for t in [g]+exps))==(gcd(g,*exps)%h==0)
                        cases += 1
    for n in range(3,102):
        r = 2*n*(n-1)
        s = sum(range(n+1,2*n))
        assert 2*n*(r-2)**2*s==3*n*n*(n-1)*(r-2)**2
        assert sum(2*l-1 for l in range(1,r-1))==(r-2)**2
    print("packet support/gcd cases, aperture range:",cases,"3..101")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    branches()
    heights()
    exponents()


if __name__=="__main__":
    main()
