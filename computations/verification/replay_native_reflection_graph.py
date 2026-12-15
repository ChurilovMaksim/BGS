#!/usr/bin/env python3
"""Finite reflection-graph tests for the pinned kick; no asymptotic inference."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

import mpmath as mp
from replay_native_pinned_cayley_pair_probe import native


def require(test, *context):
    if not test:
        raise ArithmeticError(context)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[0], -a[1]


def sub(a, b):
    return add(a, neg(b))


def refl(a):
    return a[0], -a[1]


def rot(a):
    x, y = a
    return 3*x+2*y, 4*x+3*y


def rtr(a):
    return refl(rot(refl(a)))


def omega(a, b):
    return a[1]*b[0]-a[0]*b[1]


def center(x, n):
    return (x+n//2) % n-n//2


def alias(a, b, n):
    x, y = sub(a, b)
    if x % n or y % n:
        return 0
    x, y = x//n, y//n
    return (-1 if (b[0]*y+b[1]*x+n*x*y) % 2 else 1)


def mode_coefficients():
    # Exact Gaussian-integer coefficients /4000 in the modular basis.
    out = {}
    def put(k, p, a, b):
        re, im = out.get((k, p), (0, 0))
        out[k, p] = re+a, im+b
    for i, a in ((-7,-1),(0,2),(7,-1)):
        for j, b in ((-1,1),(0,2),(1,1)):
            for k, p, r, s in ((0,0,100,0),(1,0,0,-5),(-1,0,0,5),
                              (0,1,-3,-4),(0,-1,-3,4)):
                put(i+j+k, p, r*a*b, s*a*b)
    put(7, 0, 2000, 0)
    put(-7, 0, 2000, 0)
    put(0, 0, -400, 0)
    # Convert modular to ordinary-half Weyls.
    out = {k: (a*(-1 if k[0]*k[1] % 2 else 1), b*(-1 if k[0]*k[1] % 2 else 1))
           for k, (a,b) in out.items() if a or b}
    require(len(out) == 32 and out[8,0] == (-100,10) and out[-8,0] == (-100,-10)
            and (4,0) not in out and (-4,0) not in out, "exact modes")
    return out


def central_replay(modes):
    # First order requires at least one shore to be a bare arrow.
    # Enumerate the finite support independently via the forcing equation:
    # (T-RTR)b = R delta_2 - delta_1 = (4p,8q).
    terms = {}
    for g, coeff in modes.items():
        for side in (0,1):
            d1, d2 = (g,(0,0)) if side == 0 else ((0,0),g)
            x, y = sub(refl(d2), d1)
            if x % 4 or y % 8:
                continue
            b = y//8, x//4
            a = add(rot(b), d1)
            base = rot(b if side == 0 else refl(b))
            re, im = coeff
            if side == 1:
                im = -im
            s = Q(-2*omega(g, base), 4000)
            require((a,b) not in terms and s, "central coefficients", a,b)
            terms[a,b] = s*re, s*im
    predicted = {
        (( 4, 6),(0, 2)): (Q(12,5), Q( 6,25)),
        ((-4, 6),(0, 2)): (Q(12,5), Q(6,25)),
        ((-4,-6),(0,-2)): (Q(12,5), Q(-6,25)),
        (( 4,-6),(0,-2)): (Q(12,5), Q(-6,25)),
    }
    require(terms == predicted, "four central entries", terms)
    sizes = {}
    for (a,b), (r,s) in terms.items():
        sizes[b] = sizes.get(b, Q(0)) + r*r+s*s
    require(len({a for a,_ in terms}) == 4 and set(sizes.values()) == {Q(36*202,625)},
            "disjoint columns and exact norm squared/pi squared")
    print("central: four phases exact; disjoint columns; norm C1/pi = 6*sqrt(202)/25")


def fixture(n, modes, cp):
    tau = mp.mpf("1e-80")
    K0, M = native(n, tau)
    U = K0*M
    root = [mp.exp(mp.pi*mp.j*k/n) for k in range(2*n)]
    centers = range(-n//2+1,n//2+1)
    h2 = pow(2,-1,n)

    @lru_cache(None)
    def phases(a):
        q,p = a
        return [root[q*(2*x+p) % (2*n)] for x in range(n)]

    @lru_cache(None)
    def transformed_rows(p,b):
        _,c = b
        wb = phases(b)
        return [mp.fsum(wb[y]*U[x,y]*mp.conj(U[(x+p)%n,(y+c)%n])
                       for y in range(n)) for x in range(n)]

    @lru_cache(None)
    def adj(a,b):
        wa, rows = phases(a), transformed_rows(a[1],b)
        return mp.fsum(mp.conj(w)*v for w,v in zip(wa,rows))/n

    @lru_cache(None)
    def graph(a,b):
        return adj(a,b)*mp.conj(adj(refl(a),refl(b)))

    def slope(a,b):
        t = rot(b)
        return mp.fsum(-2*n*mp.mpc(re, im)/4000*mp.sin(mp.pi*(omega(v,t)%(2*n))/n)
                       *alias(add(t,v), a, n)
                       for v,(re,im) in modes.items())

    errors = []
    terms = []
    for eps in (1, -1):
        for dir in (1,-1):
            a,b = (4*eps*dir,6*eps),(0,2*eps)
            p0,p1 = alias(rot(b),a,n),alias(rot(refl(b)),refl(a),n)
            want = slope(a,b)*p1+p0*mp.conj(slope(refl(a),refl(b)))
            got = (graph(a,b)-p0*p1)/tau
            errors.append(abs(got-want))
            if eps == 1:
                terms.append(mp.nstr(want, 9))
            if n == 19:
                # The lift has a unique first-order word, independent
                # of the aliases. The finite sine multiplier is exact.
                coeff = (mp.mpc(12, eps*mp.mpf(6)/5)/5)*mp.pi
                require(abs(want-coeff*mp.sin(48*mp.pi/n)/(48*mp.pi/n))
                        < mp.mpf("1e-200"), "unaliased finite sine slope",a)
    require(max(errors) < mp.mpf("1e-73"),"literal first variation",n,errors)
    if cp:
        # Independent reduced channel: C sends (x,y) to (x-y,(x+y)/2).
        # Kraus block E_{u,v}(s,t)=U_{u+s/2,v+t/2}
        #                               *conj U_{u-s/2,v-t/2}.
        cp_err = mp.mpf(0)
        pairs = list(product(range(n),repeat=2))
        tests = list(product(pairs,repeat=2)) if n<=5 else [
            ((x,(x+z)%n), ((x+2*z)%n,(2*x+z+1)%n))
            for x,z in pairs]
        for (x,y),(a,b) in tests:
            direct = mp.fsum(U[(u+h2*x)%n,(v+h2*a)%n]
                             *mp.conj(U[(u-h2*x)%n,(v-h2*a)%n])
                             *mp.conj(U[(u+h2*y)%n,(v+h2*b)%n])
                             *U[(u-h2*y)%n,(v-h2*b)%n] for u,v in pairs)/n
            p,c = center(h2*(y-x),n),center(h2*(b-a),n)
            reconstructed = mp.fsum(root[(2*q*(x+p)-2*k*(a+c))%(2*n)]
                                    *graph((q,p),(k,c)) for q in centers for k in centers)/n
            cp_err = max(cp_err, abs(direct-reconstructed))
        require(cp_err < mp.mpf("1e-200"),"relative CP kernel",n,cp_err)
        cp_note = f"{len(tests)} kernels, residual {mp.nstr(cp_err,4)}"
    else:
        cp_note = "not sampled"
    print("literal N",n,"first slopes",*terms,"slope residual",
          mp.nstr(max(errors),4),"relative CP:",cp_note,flush=True)


def monomial(labels, row, n):
    # Direct multiplication of ordinary monomial matrices, all phases
    # kept in integer units pi/N; no projective product identity used.
    exponent = 0
    for q,p in labels:
        exponent += q*(2*row+p)
        row = (row+p)%n
    return row, exponent%(2*n)


def compression():
    total = aliases = zero_tests = 0
    for n in (3,5,7,9,11,15,21):
        for seed in range(12):
            b = (seed-n, (2*seed+1)%n)
            al, be, ape = (seed, -2*seed-1), (3-seed,seed), (-seed,3-2*seed)
            bpe0 = sub(add(al,be),ape)
            for wind in ((0,0),(1,0),(0,1),(1,-1),(-1,1)):
                bpe = add(bpe0,(n*wind[0],n*wind[1]))
                c = add(b,sub(al,ape))
                d = add(neg(b),sub(be,bpe))
                v=sub(add(al,ape),add(be,bpe))
                exponent = omega(v,b)-omega(al,ape)-omega(be,bpe)
                if wind == (0,0):
                    require(exponent == 2*omega(sub(ape,be),b)
                            -omega(al,ape)-omega(be,bpe),"unwound phase")
                sign = alias(d,neg(c),n)
                require(sign != 0,"graph compression alias")
                aliases += int(sign < 0)
                ph = (exponent+(n if sign<0 else 0))%(2*n)
                for x,y in product(range(n),repeat=2):
                    xx,p=monomial((al,b,neg(ape)),x,n)
                    yy,q=monomial((be,neg(b),neg(bpe)),y,n)
                    xx0,p0=monomial((c,),x,n)
                    yy0,q0=monomial((neg(c),),y,n)
                    require((xx,yy,(p+q)% (2*n))==(xx0,yy0,(ph+p0+q0)%(2*n)),
                            "exact ordinary compression",n,wind,x,y)
                    total += 1
            for w in ((1,0),(0,1),(1,1)):
                bpe = add(bpe0,w)
                d = add(neg(b),sub(be,bpe))
                c = add(b,sub(al,ape))
                # After the relative change, the center receives
                # (c_q+d_q,(c_p+d_p)/2). Trace zero exactly: either
                # nonzero translation, or a full nontrivial character.
                ct = pow(2,-1,n)*(c[1]+d[1])%n
                cq = (c[0]+d[0])%n
                if ct == 0:
                    require(cq and (cq*n)%n == 0,"center geometric cancellation")
                else:
                    require(all((x+ct)%n != x for x in range(n)),"center no fixed rows")
                zero_tests += 1
    require(aliases > 0,"nontrivial rebase signs")
    print("exact monomial rows",total,"negative alias fixture signs",aliases,
          "off-graph zero fixtures",zero_tests)


def word_fixture(modes):
    # Four distinct actual frequencies (including unit shifts), and all
    # orderings through length three. Test endpoint availability independent
    # of phases; vanishing sine factors may further delete a unique entry.
    freqs=((8,0),(-8,0),(0,1),(0,-1),(-1,0))
    require(all(v in modes for v in freqs),"actual support")
    words=[(v, (sum(q for q,_ in v),sum(p for _,p in v)))
           for j in range(4) for v in product(freqs,repeat=j)]
    tests = available = modular = 0
    for (a,da),(b,db) in product(words,repeat=2):
        x,y = sub(refl(db),da)
        deg=len(a)+len(b)
        # Exact force bound, no Fourier contribution bounded at this step.
        require(max(abs(x),abs(y)) <= 9*deg and abs(y)<=deg,"force budget")
        found = [(q,p) for q in range(-1,2) for p in range(-12,13)
                 if 8*q==y and 4*p==x]
        expected = [(y//8,x//4)] if not (x%4 or y%8) else []
        require(found==expected,"unique integer column",a,b)
        if found:
            v=found[0]
            require(add(rot(v),da)==add(rtr(v),refl(db))
                    and 4*max(abs(v[0]),abs(v[1]))<=9*deg,"rank-one support")
            available+=1
        tests+=1
    for n in (3,5,7,9,11,15,21):
        # Independent direct modular enumeration for every forcing pair
        # drawn from ordered words through length two.
        lookup = {}
        for q,p in product(range(n),repeat=2):
            key = tuple(t%n for t in sub(rot((q,p)),rtr((q,p))))
            require(key not in lookup,"unique modular column",n)
            lookup[key] = (q,p)
        for (_,a),(_,b) in product(words[:31],repeat=2):
            x,y=sub(refl(b),a)
            require(lookup[x%n,y%n]==(y*pow(8,-1,n)%n,x*pow(4,-1,n)%n),
                    "modular forcing",n,a,b)
            modular += 1
    print("exact word pairs",tests,"integer-supported",available,"modular",modular)


def main():
    mp.mp.dps = 215
    modes = mode_coefficients()
    central_replay(modes)
    compression()
    word_fixture(modes)
    for n in (3,5,7,9,11,19):
        fixture(n,modes,n<=11)
    print("PASS: finite literal reflection-graph tests only; no large-N estimate.")


if __name__ == "__main__":
    main()
