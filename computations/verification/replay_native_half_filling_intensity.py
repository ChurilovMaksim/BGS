#!/usr/bin/env python3
"""Exact finite maximal simple-disjoint native coherent sector at half filling."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations
from math import comb, factorial, isqrt
import json


def need(v, why):
    if not v:
        raise ArithmeticError(why)


def labels(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b


def permutation_hist(A, p):
    # Independent from the packed recurrence: direct native edge action.
    inv8 = pow(8,-1,p)
    q = [[-inv8*(3*x*x-2*x*y+3*y*y)%p for y in range(p)]
         for x in range(p)]
    ans = [0]*p
    first = A[0]
    for tail in permutations(A[1:]):
        x, exponent = first, 0
        for y in tail:
            exponent += q[x][y]
            x = y
        ans[(exponent+q[x][first])%p] += 1
    return tuple(ans)


def packed_held_karp(A, p):
    """Integer histogram of cyclic orderings anchored at the least vertex."""
    root, vertices = A[0], A[1:]
    k = len(vertices)
    inv4 = pow(4,-1,p)
    B = factorial(k).bit_length()
    width = p*B
    space = (1<<width)-1
    digit = (1<<B)-1
    halfweights = [B*(inv4*root*a % p) for a in vertices]
    weights = [[B*(inv4*a*b % p) for b in vertices] for a in vertices]
    # The low digit is residue zero. Cyclic bit rotation operates in pB bits;
    # every transition shifts by a whole number of B-bit slots.
    def rot(h,s):
        return ((h<<s)&space)|(h>>(width-s))

    M = (1<<k)-1
    cycles = [[0]*k for _ in range(M+1)]
    for j in range(k):
        cycles[1<<j][j] = 1<<halfweights[j]
    for mask in range(1,M+1):
        vv = mask
        row = cycles[mask]
        while vv:
            z = vv & -vv
            vv ^= z
            prev = mask ^ z
            if prev:
                j = z.bit_length()-1
                prior = cycles[prev]
                weight = weights[j]
                H = 0
                bits = prev
                while bits:
                    a = bits & -bits
                    bits ^= a
                    i = a.bit_length()-1
                    h = prior[i]
                    s = weight[i]
                    H += ((h<<s)&space)|(h>>(width-s))
                row[j] = H
    closed = sum(rot(cycles[M][j],halfweights[j]) for j in range(k))
    shift = -3*inv4*sum(x*x for x in A)%p
    closed = rot(closed, B*shift)
    ans = tuple((closed>>(B*j))&digit for j in range(p))
    need(sum(ans)==factorial(k), "anchored Hamilton-cycle mass")
    return ans


def scale(hist, u2, p):
    out = [0]*p
    for i,c in enumerate(hist):
        out[(i*u2)%p] = c
    return tuple(out)


def convolve_difference(h,g,p):
    return tuple(sum(h[i]*g[(i-d)%p] for i in range(p)) for d in range(p))


def arctan_bounds(d, n=14):
    a = sum((F((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(n+1)),F(0))
    b = a+F((-1)**(n+1),(2*n+3)*d**(2*n+3))
    return min(a,b),max(a,b)


def cos_poly(x,n):
    out,term = F(1),F(1)
    for k in range(1,n+1):
        term *= -x*x/F((2*k-1)*(2*k))
        out += term
    return out


def gauss_positive(p, residue):
    """Certify +sqrt(p) for the chosen exp(+2*pi*i/p) without a sign theorem."""
    l,u=arctan_bounds(5)
    L,U=arctan_bounds(239)
    pi_lo,pi_hi = 16*l-4*U,16*u-4*L
    lo,hi = F(0),F(0)
    for r in range(1,p):
        w = F(2*min(r,p-r),p)
        x,y = w*pi_lo,w*pi_hi
        need(0<=x<=y<pi_lo<4 and y*y<12, "cosine Taylor interval")
        a,b = cos_poly(y,15),cos_poly(x,14)
        if r in residue:
            lo,hi = lo+a,hi+b
        else:
            lo,hi = lo-b,hi-a
    need(lo>0,"positive real quadratic Gauss sum sign")
    # Norm |G|=sqrt(p) follows from the invertible substitution
    # (x,y) -> (x-y,x+y) in |sum_x zeta^(x*x)|^2.
    return coarse_outward(lo,hi,12)


def floor_scaled(q,n):
    return (q.numerator*n)//q.denominator


def format_scaled_integer(x,k):
    n = 10**k
    a,b = divmod(abs(x),n)
    return ('-' if x<0 else '')+str(a)+'.'+str(b).zfill(k)


def coarse_outward(lo,hi,k=18):
    n = 10**k
    L = floor_scaled(lo,n)
    U = -floor_scaled(-hi,n)
    return [format_scaled_integer(L,k), format_scaled_integer(U,k)]


def fixture(p):
    m = (p-1)//2
    full = (1<<p)-2
    residue = {x*x%p for x in range(1,p)}
    valid = []
    for A in combinations(range(1,p),m):
        if sum(A)%p==0:
            valid.append(sum(1<<a for a in A))
    L = len(valid)
    need(L == (comb(p-1,m)+(p-1)*(-1)**m)//p,
         "independent balanced-subset count")
    translation = [[1<<(u*x%p) for x in range(p)] for u in range(p)]
    owner, reps = {}, []
    stabilizer_duplicates = []
    sizes = Counter()
    for ref in sorted(valid):
        if ref in owner:
            continue
        A = tuple(labels(ref))
        orb = {}
        for u in range(1,p):
            dest = sum(translation[u][x] for x in A)
            u2 = u*u%p
            if dest not in orb:
                orb[dest] = u2
            else:
                stabilizer_duplicates.append((ref, u2, orb[dest]))
        for dst,u2 in orb.items():
            need(dst not in owner, "disjoint multiplicative orbits")
            owner[dst] = ref,u2
        reps.append((ref,A,orb))
        sizes[len(orb)] += 1
    need(set(owner)==set(valid), "dilation orbits exhaust exactly balanced sets")
    hist = {}
    check_count = 0
    digest = sha256()
    for pos,(ref,A,_) in enumerate(reps):
        H = hist[ref] = packed_held_karp(A,p)
        # Check one full anchored Hamilton sector independently at p≥17.
        if p>=17 and pos==0:
            need(H == permutation_hist(A,p), "direct full Hamilton-cycle check")
            check_count += 1
        digest.update(repr((ref,H)).encode('ascii')+b'\n')
    for ref,u2,v2 in stabilizer_duplicates:
        need(scale(hist[ref],u2,p) == scale(hist[ref],v2,p),
             "stabilizer leaves computed native action histogram invariant")

    if p==13:
        # At the smallest fixture, also replay every actual set independently
        # of its orbit representative and every pair independently of the
        # multiplicative orbit summation.
        direct = {a: permutation_hist(tuple(labels(a)),p) for a in valid}
        for a,(ref,u2) in owner.items():
            need(direct[a] == scale(hist[ref],u2,p), "direct dilation crosscheck")
            check_count += 1

    unrooted = [0]*p
    for ref,A,orbit in reps:
        repB,u2B = owner[full ^ ref]
        H,G = hist[ref],scale(hist[repB],u2B,p)
        C = convolve_difference(H,G,p)
        need(sum(C)==factorial(m-1)**2, "one ordered pair of occupied sets")
        for u2 in orbit.values():
            for d,c in enumerate(C):
                unrooted[(d*u2)%p] += c
    if p==13:
        tally = [0]*p
        for A,H in direct.items():
            for d,c in enumerate(convolve_difference(H,direct[full^A],p)):
                tally[d] += c
        need(tally == unrooted, "direct pair convolution without dilation")
    roots = [m*m*c for c in unrooted]
    need(sum(roots)==L*factorial(m)**2,
         "ordered rooted balanced pair count after translation quotient")
    nr = {roots[e] for e in residue}
    nd = {roots[e] for e in range(1,p) if e not in residue}
    need(len(nr)==1 and len(nd)==1,"exact square-class uniformity")
    n0,nr,nd = roots[0],nr.pop(),nd.pop()
    nu,delta = 2*n0-nr-nd,nr-nd
    if p%4==3:
        need(nr==nd,"swap interchanges squares and nonsquares")
        slo,shi = F(0),F(0)
        gauss = None
    else:
        gauss = gauss_positive(p,residue)
        n = 10**38
        w = isqrt(p*n*n)
        need(w*w < p*n*n < (w+1)**2,"strict rational sqrt bracket")
        slo,shi = F(w,n),F(w+1,n)
    a,b = sorted((F(nu,2)+F(delta,2)*slo,F(nu,2)+F(delta,2)*shi))
    bare = a*F(1,p**(m-1)), b*F(1,p**(m-1))

    # |A_p|_op < 2 via explicit row sums, hence scaled entry error < epsilon.
    # There are (p)_(2m)=p! ordered rooted pairs here, without the bare filter.
    eps = F(2*p*p,10**80)
    need((2*m-1)*eps < F(1,2), "geometric bound of the telescoping factor")
    error = F(4*m*factorial(p),p**m)*eps
    need(error < F(1,10**67), "uniform bound for the four literal transfers")
    low,high = bare[0]-error,bare[1]+error
    need(low>0 or high<0,"literal sign and magnitude are certified")
    sign = 1 if low>0 else -1
    # Compare every earlier displayed exact residue with the exact sum of
    # translation classes. For an m-subset, H_m is reduced modulo p.
    harmonic = sum(pow(j,-1,p) for j in range(1,m+1))%p
    need(sum(roots)%p == factorial(2*m-1)*(harmonic-1)%p,
         "independent harmonic residue from the general bare theorem")
    return dict(p=p, m=m, sector_normalization="original unnormalized |Tr U^m|^2 subtotal",
                balanced_ordered_first_sets=L, dilation_orbits=len(reps),
                dilation_orbit_size_histogram=dict(sorted(sizes.items())),
                direct_cycle_controls=check_count,
                directly_enumerated_anchored_cycles=check_count*factorial(m-1),
                packed_cycles_sha256=digest.hexdigest(),
                quotient_rooted_action_histogram=roots, action_class_per_exponent=[n0,nr,nd],
                exact_bare_formula=dict(a=nu,b=delta,denominator=2*p**(m-1),
                                        convention="(a+b sqrt(p))/denominator"),
                gauss_sign_rational_interval=gauss,
                bare_display_interval=coarse_outward(*bare),
                transfer_error_bound=dict(numerator=error.numerator,denominator=error.denominator),
                literal_sign=sign, literal_display_interval=coarse_outward(low,high),
                literal_magnitude_display_interval=coarse_outward(
                    low if sign>0 else -high, high if sign>0 else -low))


def main():
    out = [fixture(p) for p in (13,17,19,23)]
    print(json.dumps(dict(fixtures=out,
                          scope="Exact finite coherent maximal simple-disjoint subtotal, not its squared Fourier power, a phase average, or a full form factor."),
                     indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
