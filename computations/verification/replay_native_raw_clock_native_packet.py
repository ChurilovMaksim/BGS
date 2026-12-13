#!/usr/bin/env python3
"""Exact checks for all-rank native packet recovery.

The one-parameter diagonal examples are deliberately rank-deficient
toy tori, not a replacement of the pinned matrix in the theorem.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from itertools import product
from math import isqrt


def prime_divisors(n):
    out = []
    p = 2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n //= p
        p += 1
    return out+([n] if n>1 else [])


def divisors(q):
    return sorted({d for j in range(1,isqrt(q)+1) if q%j==0 for d in (j,q//j)})


def orders():
    count = peak = 0
    largest = (0,0,0)
    for n in range(3,4096,2):
        if n%7==0:
            continue
        cap = n
        for p in prime_divisors(n):
            cap = (cap//p)*(p+1)
        a,b,c,d = 1,0,0,1
        for q in range(1,cap+1):
            a,b,c,d = (3*a+2*b)%n,(4*a+3*b)%n,(3*c+2*d)%n,(4*c+3*d)%n
            if (a,b,c,d)==(1,0,0,1):
                break
        else:
            raise AssertionError("missing order")
        assert q <= cap <= n*len(divisors(n))
        peak = max(peak,q)
        largest = max(largest,(1+len(divisors(q)),n,q))
        count += 1
    print("N through 4095: count, maximal Q, maximal sparse support/N/Q:",count,peak,largest)


def covariance():
    count = 0
    for n in range(3,32,2):
        if n%7==0:
            continue
        h,u = pow(2,-1,n),pow(8,-1,n)
        # T(a,b)M = M T(c,d), (c,d)=S^{-1}(a,b); compare all entries.
        def phase(x,y):
            return -u*(3*x*x-2*x*y+3*y*y)
        for a,b in product(range(n),repeat=2):
            c,d = (3*a-4*b)%n,(-2*a+3*b)%n
            for x,y in product(range(n),repeat=2):
                left = b*(x+h*a)+phase(x+a,y)
                right = d*(y-h*c)+phase(x,y-c)
                assert (left-right)%n==0
                count += 1
    print("exact raw modular covariance entries:",count)


def reduce_poly(x,p):
    assert p[-1]==1
    x = x[:]
    n = len(p)-1
    q = [0]*max(0,len(x)-n)
    for i in reversed(range(len(q))):
        c = x[i+n]
        q[i] = c
        if c!=0:
            for j,z in enumerate(p):
                x[i+j] -= c*z
    assert not any(x[n:])
    return q,x[:n]+[0]*max(0,n-len(x))


def cyclotomics(cap):
    polynomials = {}
    for q in range(1,cap+1):
        f = [-1]+[0]*(q-1)+[1]
        for j in divisors(q)[:-1]:
            f,r = reduce_poly(f,polynomials[j])
            assert not any(r)
        polynomials[q] = f
    return polynomials


def modular_rank(rows,p):
    rows = [[x%p for x in r] for r in rows]
    n = len(rows[0])
    k = 0
    for j in range(n):
        i = next((a for a in range(k,len(rows)) if rows[a][j]),None)
        if i is None:
            continue
        rows[i],rows[k] = rows[k],rows[i]
        v = pow(rows[k][j],-1,p)
        for a in range(k+1,len(rows)):
            if rows[a][j]:
                c = rows[a][j]*v
                rows[a] = [(x-c*y)%p for x,y in zip(rows[a],rows[k])]
        k += 1
    return k


def packet_dft():
    polynomials = cyclotomics(120)
    for q in range(1,121):
        # Row i = coefficients of all primitive-order remainders of T^i.
        matrix = []
        for i in range(q):
            row = []
            for j in divisors(q):
                row.extend(reduce_poly([0]*i+[1],polynomials[q//j])[1])
            matrix.append(row)
        assert len(matrix[0])==q and modular_rank(matrix,1009)==q
    print("integer divisor-sampling matrices, full rank mod 1009: Q=1..120")
    return polynomials


def native_examples(polynomials):
    # V=diag(c_i*z^i), c_i Q-th roots. Compare z with zeta_Q^s*z.
    # At m divisible by Q, K_m is identical for all s. Test one packet
    # of active divisor shifts, exactly in the Laurent ring.
    total = equal = 0
    first,local = Counter(),Counter()
    for q,n in ((6,5),(8,5),(12,4)):
        for phases in product(range(q),repeat=n-1):
            c = (0,)+phases
            classes = [[(c[i+d]-c[i])%q for i in range(n-d)] for d in range(1,n)]
            for s in range(1,q):
                witnesses = []
                same = True
                for d,values in enumerate(classes,1):
                    counts = [0]*q
                    assert len(values)<=n-1
                    for a in values:
                        counts[a] += 1
                        counts[(a+s*d)%q] -= 1
                    if any(counts):
                        same = False
                        js = [j for j in divisors(q)
                              if any(reduce_poly(counts,polynomials[q//j])[1])]
                        assert js
                        witnesses.append(js[0])
                total += 1
                if same:
                    equal += 1
                else:
                    first[min(witnesses)] += 1
                    local.update(witnesses)
    print("rank-one toy profiles: total / same all clocks / first separating shifts:",
          total,equal,dict(sorted(first.items())))
    assert total==sum(first.values())+equal and any(j>1 for j in local)
    print("first separating shifts within individual positive classes:",
          dict(sorted(local.items())))



def add(*maps):
    r = Counter()
    for z in maps:
        r.update(z)
    return {e:c for e,c in r.items() if c}


def scale(c,p):
    return {e:c*a for e,a in p.items() if c*a}


def mul(p,q):
    r = Counter()
    for (i,j),a in p.items():
        for (u,v),b in q.items():
            r[(i+u,j+v)] += a*b
    return {e:c for e,c in r.items() if c}


def euler(p,i):
    return {e:e[i]*a for e,a in p.items() if e[i]}


def jets():
    count = 0
    for a in (1,2,3,5):
        # Implicit P=T^(2a)+(2-K)T^a+1, K=T^a+2+T^(-a).
        A = {(1,a):1}
        B = {(0,2*a):2*a,(0,a):2*a,(1,a):-a}
        k = {(0,a):1,(0,0):2,(0,-a):1}
        powers = [{(0,0):1}]
        def subst(p):
            v = []
            for (i,j),c in p.items():
                while len(powers)<=i:
                    powers.append(mul(powers[-1],k))
                v.append(mul({(0,j):c},powers[i]))
            return add(*v)
        def lift(p):
            return add(mul(B,euler(p,0)),mul(A,euler(p,1)))
        aa,bb = subst(A),subst(B)
        assert mul(aa,euler(k,1))==mul(bb,k)
        for m in (17,10**125+3):
            p = {(0,0):5,(0,3):-2,(0,6):7}
            w = subst(p)
            for ell in range(11):
                q = max(0,2*ell-1)
                assert all(i<=q and j<=2*a*q+6 for i,j in p)
                assert subst(p)==w
                lhs = add(lift(p),scale(m,mul(A,p)))
                rhs = mul(aa,add(euler(w,1),scale(m,w)))
                if ell==0:
                    p,w = lhs,rhs
                else:
                    p = add(mul(B,lhs),scale(-q,mul(p,lift(B))))
                    w = add(mul(bb,rhs),scale(-q,mul(aa,mul(w,euler(bb,1)))))
                count += 1
    print("implicit vs direct cleared Laurent jets:",count)


def bounds():
    count = 0
    for n in range(3,50,2):
        if n%7==0:
            continue
        R = 2*n*(n-1)
        for d in range(1,n):
            S = sum(range(n+1,n+d+1))
            D = n*n*(3796*(S+1)+1)**d
            assert n*n*(3796*D*(S+1)+1)**d <= D**(d+1) < (D+1)**(d+1)
            B = 2*n-3
            threshold = R*d*D**3*((R-2)**2*(1+D)+B)
            for r in {2,3,R-1,R}:
                assert threshold+1 > D**2*(r*d*D*((r-2)**2*(1+D)+B))
            count += 1
    print("packing and aperture checks:",count)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    orders()
    covariance()
    native_examples(packet_dft())
    jets()
    bounds()


if __name__=="__main__":
    main()
