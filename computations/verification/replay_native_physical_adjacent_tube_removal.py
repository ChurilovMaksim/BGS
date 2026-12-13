#!/usr/bin/env python3
"""A1-A5 exact finite identities and high-precision literal diagnostics.

No finite check certifies a uniform constant, stationary phase, or spectral limit.
"""
from collections import Counter
from itertools import product
from math import gcd


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def exact():
    counts = Counter()
    for n in (3, 5, 7, 9, 11, 13, 15, 21):
        G = list(product(range(n), repeat=2))
        for a,b in G:
            # Additive orthogonality: image is the multiples of g;
            # summing their phases gives zero unless g=n.
            p = Counter((a*x+b*y)%n for x,y in G)
            g = gcd(n, a, b)
            require(p == {j:n*g for j in range(0,n,g)}, "additive subgroup")
            counts["additive_residues"] += n*n
            for i,j in product((-1,0,1), repeat=2):
                k,l = a+n*i, b+n*j
                for x in range(n):
                    require((k*(2*x+l)-a*(2*x+b)-n*(i*b+j*a+n*i*j))%(2*n)==0, "ordinary alias sign")
                    counts["seam_entries"] += 1
            for c,d in G:
                # The product sign is the bracket b*c-a*d with order (q,p).
                require((a*b+c*(2*b+d)-(a+c)*(b+d)-(b*c-a*d))%(2*n)==0, "Weyl product")
                counts["weyl_products"] += 1
        # The four bare sheets below are periodic only after permutation.
        for x,y in G:
            polynomial = 3*x*x-2*x*y+3*y*y
            iv = pow(8,-1,n)
            phases = [(3*n*n-(3*x*x-2*x*(y+n*j)+3*(y+n*j)**2)+8*iv*polynomial)%(8*n)
                      for j in range(4)]
            require(all(h%n == 0 for h in phases), "eighth roots")
            p = Counter(h//n for h in phases)
            require([p[j]-p[j+4] for j in range(4)] == [2,0,0,0], "bare four-sheet sum")
            counts["bare_four_sheet"] += 1
    print("PASS exact",dict(sorted(counts.items())))



def exact_tubes(n,p):
    """Integer group-ring transforms, evaluated exactly modulo Phi_{p^k}."""
    G = list(product(range(n),repeat=2))
    def dot(v,w):
        return v[0]*w[0]+v[1]*w[1]
    def sub(v,w):
        return ((v[0]-w[0])%n,(v[1]-w[1])%n)
    def cyc(a,b):
        return [sum(a[i]*b[(j-i)%n] for i in range(n)) for j in range(n)]
    def conj(a):
        return [a[-j] for j in range(n)]
    def total(terms):
        return [sum(x) for x in zip(*terms)]
    def eq(vec,value,label):
        # Phi_{p^k}(X)=1+X^(n/p)+...+X^((p-1)n/p).
        v = list(vec)
        v[0] -= value
        require(all(v[i]==v[i%(n//p)] for i in range(n)),label)
    def fourier(weights,positions,sig):
        D = {}
        for k in G:
            q = [0]*n
            for v in G:
                q[sig*dot(positions[v],k)%n] += weights[v]
            D[k] = q
        return D
    row_count = 0
    W = {(x,y):int(min(x,n-x)**2+min(y,n-y)**2<=n)+(x-2*y)%5 for x,y in G}
    Id = {v:v for v in G}
    H = fourier(W,Id,-1)  # n^2 hat(Psi)
    for m in range((5*n+3)//4,7*n//4+1):
        d = {(x,y):(m*x+3*y*y+2*x*y)%17-8 for x,y in G}
        d[0,0]=0
        F = fourier(d,Id,1)
        prod = {k:cyc(F[k],H[k]) for k in G}
        P = {t:sum(d[v]*W[sub(v,t)] for v in G) for t in G}
        for t in G:
            eq(total(([prod[k][(j+dot(t,k))%n] for j in range(n)] for k in G)),
               n*n*P[t],"inverse aperture and n^2 normalization")
        eq(total(cyc(x,conj(x)) for x in prod.values()),
           n*n*sum(x*x for x in P.values()),"aperture energy")
        for collapse in (1,2,3):
            pi = {(x,y):((x//collapse+y*y+m)%n,y) for x,y in G}
            D = max(Counter(pi.values()).values())
            require(D==collapse,"adaptive fibre count")
            g = {v:d[v]*(-1)**(v[0]+m*v[1]) for v in G}
            Y = fourier(g,pi,-1)
            rows = sum(g[u]*P[pi[u]] for u in G)
            eq(total(cyc(prod[k],Y[k]) for k in G),n*n*rows,"permuted tube transform")
            fibrewise = sum(sum(g[u] for u in G if pi[u]==t)**2 for t in G)
            eq(total(cyc(y,conj(y)) for y in Y.values()),n*n*fibrewise,"fibre Parseval")
            require(fibrewise<=D*sum(x*x for x in g.values()),"fibre Cauchy")
            L = sum(abs(d[u]*P[pi[u]]) for u in G)
            require(L**2<=D*sum(x*x for x in d.values())*sum(x*x for x in P.values()),"row Cauchy")
            row_count += len(G)
    return row_count


def literal(n, mp):
    root = [mp.expjpi(mp.mpf(j)/n) for j in range(2*n)]
    G = list(product(range(n), repeat=2))
    def e(v):
        return root[(2*v)%(2*n)]
    def mid(x,k,l):
        return root[(k*(2*x+l))%(2*n)]
    def tr(U):
        return sum(U[i,i] for i in range(n))/n
    def coeff(U,k,l):
        return sum(mp.conj(mid(x,k,l))*U[x,(x+l)%n] for x in range(n))/n
    def dot(v,w):
        return v[0]*w[0]+v[1]*w[1]
    def sub(v,w):
        return ((v[0]-w[0])%n,(v[1]-w[1])%n)
    def sq(z):
        return z.real**2+z.imag**2
    iv = pow(8,-1,n)
    M = mp.matrix([[e(-iv*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n) for y in range(n)] for x in range(n)])
    A = mp.zeros(n)
    def r(q):
        return (1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for j in range(n):
        q = mp.mpf(j)/n
        A[j,j] = mp.cospi(14*q)+(r(q)-1)/10+r(q)*mp.sinpi(2*q)/100
        h = mp.mpf((j+pow(2,-1,n))%n)/n
        c = mp.mpc(-3,-4)*r(h)/1000
        A[j,(j+1)%n] = c
        A[(j+1)%n,j] = mp.conj(c)
    U = mp.expm(mp.j*n*mp.mpf("1e-80")*A)*M
    require(mp.norm(U-M)>mp.mpf("1e-83"), "literal kick is resolved")
    u = {v:coeff(U,*v) for v in G}
    # A non-even real window tests the sign of the Fourier phase.
    W = {(x,y):int(min(x,n-x)**2+min(y,n-y)**2<=n)+(x-2*y)%5 for x,y in G}
    WH = {k:sum(W[v]*e(-dot(v,k)) for v in G)/(n*n) for k in G}
    err = mp.mpf(0)
    row_tests = aperture_tests = 0
    for m in range((5*n+3)//4, 7*n//4+1):
        V = U**(m+1)
        B = V-tr(V)*mp.eye(n)
        d = {v:mp.conj(u[v])*coeff(B,*v) for v in G}
        err = max(err, abs(sum(d.values())+mp.conj(tr(U))*tr(V)-tr(U**m)))
        for x,y in G:
            err = max(err, abs(mp.conj(coeff(U,x+n,y-2*n))*coeff(B,x+n,y-2*n)-d[x,y]))
        F = {k:sum(d[v]*e(dot(v,k)) for v in G) for k in G}
        P = {t:sum(d[v]*W[sub(v,t)] for v in G) for t in G}
        for t in G:
            err = max(err,abs(P[t]-sum(WH[k]*F[k]*e(-dot(t,k)) for k in G)))
            aperture_tests += 1
        err = max(err,abs(sum(map(sq,P.values()))-n*n*sum(sq(WH[k]*F[k]) for k in G)))
        # A lifted aperture straddles the modular cut in both directions.
        t = (n-1,n-1)
        Q = mp.zeros(n)
        for a,b in G:
            k,l = a+t[0], b+t[1]
            c = coeff(U,k,l)*W[a,b]
            for x in range(n):
                Q[x,(x+l)%n] += c*mid(x,k,l)
        err = max(err,abs(tr(Q.H*B)-P[t]))
        for collapse in (1,2):
            pi = {(x,y):((x//collapse+y*y+m)%n,y) for x,y in G}
            D = max(Counter(pi.values()).values())
            require(D==collapse, "clock-dependent fibres")
            g = {v:e(m*v[0]+v[1]**2)*mp.conj(d[v]) for v in G}
            Y = {k:sum(g[v]*e(-dot(pi[v],k)) for v in G) for k in G}
            err = max(err, abs(sum(g[v]*P[pi[v]] for v in G)-sum(Y[k]*F[k]*WH[k] for k in G)))
            require(sum(map(sq,Y.values()))<=n*n*D*sum(map(sq,g.values()))+mp.mpf("1e-95"), "fibre Parseval")
            row_tests += len(G)
    require(err<mp.mpf("1e-95"), "adjacent literal or Fourier normalization")
    return aperture_tests,row_tests


if __name__=="__main__":
    exact()
    rows = sum(exact_tubes(n,p) for n,p in ((3,3),(5,5),(7,7),(9,3)))
    require(rows==1764,"coverage")
    print("PASS exact permuted rows=%d, fibres=1,2,3"%rows)
    import mpmath as mp
    with mp.workdps(120):
        trials = [literal(n,mp) for n in (3,5,7,9)]
    print("PASS literal 120-digit diagnostic: apertures=%d rows=%d, error < 1e-95" %
          tuple(sum(x) for x in zip(*trials)))
