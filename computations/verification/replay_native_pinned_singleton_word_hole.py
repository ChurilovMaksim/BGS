#!/usr/bin/env python3
"""Finite replay of the exact word-hole identities G2 and G6's baseline.
The integer layer uses scaled rational orthogonal matrices. The
mpmath layer uses the actual zero-character chirp up to a global scalar.
There is no finite threshold test of the asymptotic TRACE-750 input.
"""
from itertools import product
from collections import Counter, defaultdict

def require(test, label):
    if not test:
        raise ArithmeticError(label)

def powers(B, L):
    n = len(B)
    A = [[[int(i == j) for j in range(n)] for i in range(n)]]
    for _ in range(L):
        A.append([[sum(A[-1][i][k]*B[k][j] for k in range(n))
                   for j in range(n)] for i in range(n)])
    return A

def edge_product(U, w):
    p = 1
    for i in range(1, len(w)):
        p *= U[w[i]][w[i-1]]
    return p

def coefficient(U, P, w, m):
    # Return m[z^m] log(1+C_w+D_w) without divisions.
    R = len(w)-1
    c = edge_product(U, w)
    B = [0]
    for g in range(1, m+1):
        if g < R:
            B.append(edge_product(U, w[:g+1]) if w[g:] == w[:-g] else 0)
        else:
            B.append(c * P[g-R][w[0]][w[-1]])
    ell = [0]
    for j in range(1, m+1):
        ell.append(j*B[j] - sum(ell[k]*B[j-k] for k in range(1,j)))
    return ell[m]

def integer_tests():
    tests = baseline = paths = 0
    # Positive denominators are suppressed: every expression is homogeneous.
    for U,den,L in (([[3,4],[-4,3]],5,9), ([[4,-1,8],[7,-4,-4],[4,8,-1]],9,8)):
        n = len(U)
        for i,j in product(range(n),repeat=2):
            require(sum(a*b for a,b in zip(U[i],U[j])) == den**2*(i==j),
                    ('orthogonal',i,j))
        P = powers(U, L)
        W = powers([[a*a for a in row] for row in U], L)
        for m in range(2,L+1):
            t = sum(P[m][i][i] for i in range(n))
            observed = defaultdict(int)
            for x in product(range(n),repeat=m):
                paths += 1
                val = edge_product(U, x + (x[0],))
                xx = x+x
                for r in range(2,m+1):
                    for w in set(xx[i:i+r] for i in range(m)):
                        observed[w] += val
            for r in range(2,m+1):
                a_sum = a_square = 0
                for w in product(range(n),repeat=r):
                    require(coefficient(U,P,w,m) == observed[w], ('hole',m,w))
                    tests += 1
                    a = edge_product(U,w)*P[m-r+1][w[0]][w[-1]]
                    a_sum += a; a_square += a*a
                require(a_sum == t, ('trace',m,r))
                require(a_square == sum(W[r-1][b][a]*P[m-r+1][a][b]**2
                                        for a,b in product(range(n),repeat=2)),
                        ('baseline',m,r))
                baseline += 1
    print('integer paths',paths,'word tests',tests,'baseline identities',baseline)

def physical_tests():
    import mpmath as p
    p.mp.dps = 115
    def r(q):
        return (1-p.cos(14*p.pi*q))*(1+p.cos(2*p.pi*q))
    def literal(n,t):
        A=p.matrix(n); M=p.matrix(n)
        for j in range(n):
            q=p.mpf(j)/n
            A[j,j]=p.cos(14*p.pi*q)+r(q)/10+r(q)*p.sin(2*p.pi*q)/100-p.mpf(1)/10
            a=r(q+p.mpf(1)/2+1/(2*p.mpf(n))) * (-3-4*p.j)/1000
            A[j,(j+1)%n]=a; A[(j+1)%n,j]=p.conj(a)
            for k in range(n):
                M[j,k]=p.exp(2*p.pi*p.j*((-pow(8,-1,n)*(3*j*j-2*j*k+3*k*k))%n)/n)/p.sqrt(n)
        B = p.expm(p.j*t*n*A)*M
        require(p.norm(B*B.H-p.eye(n)) < p.mpf('1e-105'), 'unitarity')
        return B.tolist()
    count = 0; worst = p.mpf(0)
    for n,m in [(3,4),(3,5),(5,7)]:
        # All constant words plus representative overlap/aperiodic words.
        words = set()
        for r0 in range(2,m+1):
            for k in range(n):
                words.add((k,)*r0)
                words.add(tuple((k+i%2)%n for i in range(r0)))
                words.add(tuple((k+i)%n for i in range(r0)))
                words.add(tuple((k+i*i)%n for i in range(r0)))
        grouped = {w:Counter() for w in words}
        for x in product(range(n),repeat=m):
            xx = x+x
            signature = tuple(sorted((x[j],x[j-1]) for j in range(m)))
            seen = set(xx[i:i+r0] for i in range(m) for r0 in range(2,m+1))
            for w in seen.intersection(words):
                grouped[w][signature] += 1
        for t in (p.mpf('1e-80'),p.mpf('0.009')):
            U = literal(n,t)
            P = powers(U,m)
            cache = {}
            for w in words:
                observed = 0
                for sig,c in grouped[w].items():
                    if sig not in cache:
                        cache[sig]=p.fprod(U[i][j] for i,j in sig)
                    observed += c * cache[sig]
                err = abs(observed-coefficient(U,P,w,m))
                require(err < p.mpf('1e-100'), ('physical log',n,m,w,err))
                worst=max(worst,err)
                count+=1
    print('115-dps literal + stress word tests',count,'max residual',p.nstr(worst,8))

if __name__ == '__main__':
    integer_tests()
    physical_tests()
