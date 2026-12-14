"""Exact deterministic checks for rooted first returns and cyclic rank windows.

Integer matrix A is a nonsymmetric scalar multiple of a real unitary.
A length-m check is homogeneous of degree m, so normalization cancels.
No physical asymptotic or long-clock sampling claim follows from the checks.
"""
from itertools import product
from math import prod
from collections import Counter

n = 3
v = (1, 2, -3)
D = sum(x*x for x in v)
A = [[D*int(i == (j+1)%n) - 2*v[i]*v[(j+1)%n] for j in range(n)]
     for i in range(n)]
I = [[int(i == j) for j in range(n)] for i in range(n)]

def check(ok, label):
    if not ok:
        raise ArithmeticError(label)

def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]

def trace(a):
    return sum(a[i][i] for i in range(n))

def amp(x, cyclic=True):
    return prod(A[x[i]][x[i-1]] for i in range(0 if cyclic else 1, len(x)))

def gaps(L):
    return tuple(t - u for t, u in zip(L, [0]+L))

def rooted(m, W, B):
    H = (m-1)//2
    exact = Counter()
    direct = Counter()
    for x in product(range(n), repeat=m):
        y = amp(x)
        forward = [t for t in range(1, m) if x[t] == x[0]]
        backward = [m-t for t in reversed(forward)]
        exact[sum(t<=H for t in forward),sum(t<=H for t in backward)] += y
        fs, bs = gaps(forward), gaps(backward)
        for a in range(len(fs)+1):
            for b in range(len(bs)+1-a):
                direct[fs[:a],bs[:b]] += y
    tail = Counter()
    total = 0
    for both, val in direct.items():
        f, b = both
        d = sum(f)+sum(b)
        check(d<m, "no wraparound overlap")
        formula = sum(prod(B[r][j] for r in f+b)*W[m-d][j][j] for j in range(n))
        check(val == formula, ("rooted",m,both))
        total += 1
        if sum(f)<=H and sum(b)<=H:
            tail[len(f),len(b)] += formula
    recovered = {}
    for a,b in product(range(H+1),repeat=2):
        recovered[a,b] = tail[a,b]-tail[a+1,b]-tail[a,b+1]+tail[a+1,b+1]
        check(recovered[a,b]==exact[a,b], ("directional",m,a,b))
    for k in (2,3):
        q = sum(w*u for i,w in recovered.items() for j,u in recovered.items()
                if sum(i+j)>=k)
        check(q==sum(w*u for i,w in exact.items() for j,u in exact.items()
                     if sum(i+j)>=k), ("threshold",m,k))
    return total, (H+1)**2

def rank(window):
    return len(window)-len(set(window))

def zeta(t):
    for k in range(len(t).bit_length()-1):
        for i in range(len(t)):
            if not (i>>k)&1:
                t[i] += t[i|(1<<k)]

def kernels(m, r, J):
    K = {}
    for d in range(r,m):
        size = 1 << (d-r+1)
        bins = [[[0]*size for _ in range(n)] for _ in range(n)]
        for x in product(range(n),repeat=d+1):
            mask = sum((rank(x[i:i+r+1])>=J)<<i for i in range(d-r+1))
            bins[x[-1]][x[0]][mask] += amp(x,False)
        for row in bins:
            for t in row:
                zeta(t)
        for mask in range(1,size):
            if mask&1 and mask >= size//2:
                K[d,mask] = [[bins[i][j][mask] for j in range(n)] for i in range(n)]
    return K

def clumps(m, r, mask):
    starts = [i for i in range(m) if (mask>>i)&1]
    first = [x for i,x in enumerate(starts) if (x-starts[i-1])%m>r]
    if len(starts)==1:
        first = starts
    if not first:
        return []
    a = first[0]
    groups = []
    t = []
    for i in sorted((i-a)%m for i in starts):
        if t and i-t[-1]>r:
            groups.append(t)
            t = []
        t.append(i)
    groups.append(t)
    return groups

def cyclic(m,r,J,W):
    t = [0]*(1<<m)
    for x in product(range(n), repeat=m):
        y = x+x
        mask = sum((rank(y[i:i+r+1])>=J)<<i for i in range(m))
        t[mask] += amp(x)
    union = sum(t[1:])
    check(sum(t)==trace(W[m]), "matrix closure")
    zeta(t)
    K = kernels(m,r,J)
    stats = Counter()
    by_shape = Counter()
    alt = 0
    for mask in range(1,1<<m):
        sign = 1 if mask.bit_count()%2 else -1
        parts = clumps(m,r,mask)
        if not parts:
            stats["full"] += 1
            L = [i for i in range(m-r) if (mask>>i)&1]
            packed = []
            for i in L:
                if not packed or i>packed[-1]+r:
                    packed.append(i)
            if m>=4*r:
                check(4*r*len(packed)>=m, "full circle packing")
            alt += sign*t[mask]
            continue
        M = I
        for j,g in enumerate(parts):
            d = g[-1]-g[0]+r
            B = sum(1<<(i-g[0]) for i in g)
            gap = (parts[j+1][0] if j+1<len(parts) else m) - g[0]-d
            check(gap>=1, "free edge")
            packed = []
            for i in g:
                if not packed or i>packed[-1]+r:
                    packed.append(i)
            check(2*r*len(packed)>=d, "proper packing")
            M = mm(W[gap],mm(K[d,B], M))
            if len(parts)==1:
                by_shape[d,B]+=1
                stats["proper_one"]+=1
                if d==m-1:
                    stats["single_free_edge"]+=1
        if len(parts)>1:
            stats["proper_multi"]+=1
        check(trace(M)==t[mask], ("exact cyclic product",m,r,J,mask))
        alt += sign*trace(M)
    check(all(u==m for u in by_shape.values()), "m starts per proper shape")
    check(alt==union, "inclusion-exclusion")
    return stats

def geometry():
    stats = Counter()
    for m in range(7,15):
        for r in range(2,1+m//2):
            for mask in range(1,1<<m):
                parts = clumps(m,r,mask)
                if not parts:
                    if m>=4*r:
                        T = [i for i in range(m-r) if (mask>>i)&1]
                        check(T[0]<r and T[-1]>=m-2*r,"cut seam")
                        B = []
                        for i in T:
                            if not B or i>B[-1]+r:
                                B.append(i)
                        check(4*r*len(B)>=m,"full arc packing")
                        stats["full_cut"]+=1
                    continue
                ds = [g[-1]-g[0]+r for g in parts]
                gap = [b[0]-a[-1]-r for a,b in zip(parts,parts[1:]+[[m]])]
                check(sum(ds)+sum(gap)==m and min(gap)>0,"length split")
                stats["proper_shapes"]+=1
    return stats

def main():
    check(mm(A,list(zip(*A)))==[[D*D*v for v in row] for row in I],"unitary")
    W = [I]
    B = [[0]*n]
    for r in range(1,10):
        W.append(mm(A,W[-1]))
        B.append([W[r][j][j]-sum(B[k][j]*W[r-k][j][j] for k in range(1,r))
                  for j in range(n)])
    totals = Counter()
    for m in range(2,10):
        R,T = rooted(m,W,B)
        check(R==(m+1)*(1<<(m-2)), "all paired lists by compositions")
        totals["rooted_bins"]+=R
        totals["two_direction_thresholds"]+=T
    for m in (7,8,9):
        for r,J in [(2,2),(3,3),(4,3),(4,4),(5,5)]:
            totals.update(cyclic(m,r,J,W))
    totals.update(geometry())
    check(dict(totals)=={"rooted_bins":2303,"two_direction_thresholds":84,
                         "proper_one":1559,"proper_multi":222,"single_free_edge":712,
                         "full":2684,"proper_shapes":74782,"full_cut":11458},
          "exact count controls")
    print(dict(totals))

if __name__=="__main__":
    main()
