"""Exact arithmetic controls for consecutive Pell base blocks and their 2-adic lifts."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).resolve().with_name("even_pell_return_certificate.py")))
support = tuple(base["literal_coefficients"]())

def mkpow(q, n, modulus=None):
    x, y = 1, 0
    a, b = q
    while n:
        if n & 1:
            x, y = mul((x, y), (a, b), modulus)
        a, b = mul((a, b), (a, b), modulus)
        n //= 2
    return x, y

def mul(x, y, modulus=None):
    a, b = x
    c, d = y
    p, q = a * c + 2 * b * d, a * d + b * c
    return (p, q) if modulus is None else (p % modulus, q % modulus)

def v2(n):
    if not n:
        raise ValueError("valuation requires a nonzero integer")
    return (abs(n) & -abs(n)).bit_length() - 1

def norm(x):
    a, b = x
    return a * a - 2 * b * b

def exact_gap_split():
    pairs = 0
    # Overlaps from blocks starting at exponent 0; a gap of five
    # separates every zero into two exact zero sums.
    z = {(j, w): mul(mkpow((3, 2), j), w) for j in range(15) for w in support}
    pm = defaultdict(list)
    for a, b in product(z, repeat=2):
        A, B = z[a], z[b]
        pm[(A[0]+B[0], A[1]+B[1])].append((a,b))
    for X,P in pm.items():
        M = pm.get((-X[0], -X[1]), ())
        for (i,j),(k,l) in product(P,M):
            a,b,c,d=sorted((i,j,k,l))
            if (b[0]-a[0]>=5 or c[0]-b[0]>=5 or d[0]-c[0]>=5):
                # Every long separation must give zero on its left.
                W=(a,b,c,d)
                for h in range(1,4):
                    if W[h][0]-W[h-1][0]>=5 and any(sum(z[u][axis] for u in W[:h]) for axis in range(2)):
                        raise ValueError("long-gap subsum did not vanish")
                pairs+=1
    return pairs

def paired_lag_containment():
    tests=0
    for r,s in product((1,3,9,17),range(3,11)):
        D=1<<s
        lam=mkpow((3,2),r,D**2)
        L=[mkpow(lam,a,D**2) for a in range(D)]
        for w in support:
            # Group by truncated valuation and the norm modulo the
            # strengthened modulus D * 2**floor(val/2).
            G=defaultdict(list)
            for a,(p,q) in enumerate(L):
                x=mul(w,(1-p,-q),D**2)
                n=norm(x)%(D**2)
                v=2*s if n==0 else v2(n)
                if v<2*s:
                    G[v,n%(D<<(v//2))].append(a)
            mod=1<<max(0,s-7)
            for xs in G.values():
                a=xs[0]
                if any((b-a)%mod and (b+a)%mod for b in xs):
                    raise ValueError((r,s,w,xs))
                tests+=len(xs)
    return tests

def quarter_phases():
    tests=0
    for r,s in product((7,9,19,41,203),range(3,10)):
        N=(1<<s)*base["pell"](r)[0]
        T=(1<<s)*r
        A=mkpow((3,2),T//4,2*N)
        C=[mkpow(A,j,2*N) for j in range(4)]
        for w in support:
            z=Counter()
            for p in C:
                a,b=mul(p,w,2*N)
                a0,b0=a%N,b%N
                z[a0,b0]+=(-1)**(a0*(b//N)+b0*(a//N))
            actual={key:n for key,n in z.items() if n}
            expected={(w[0]%N,w[1]%N):4*(-1)**((w[0]%N)*(w[1]//N)+(w[1]%N)*(w[0]//N))} if w[0]==0 and w[1]%2==0 else {}
            if actual!=expected:
                raise ValueError((r,s,w,actual,expected))
            tests+=1
    return tests

if __name__=="__main__":
    print("exact clustered quadruples, 2-adic lag controls, signed quarters:",
          exact_gap_split(),paired_lag_containment(),quarter_phases())
