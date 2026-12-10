#!/usr/bin/env python3
"""Finite controls for moving-window radius/height recovery. Standard library only.

Integer and Gaussian-rational checks are exact. Only explicitly marked
illustrations use binary64 transcendental functions; they prove no limit.
Explicit guards remain active under Python optimization.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement
from math import comb, cos, exp2, log, pi, sin
from pathlib import Path
import json
import platform
import time


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


def den_c(g, m):
    return (2**(g+1))*g*m*comb(2*g*m+g, g-1)


# Gaussian rationals as coordinate pairs.
def z(a=0, b=0): return (Q(a), Q(b))
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def a2(w): return w[0]*w[0]+w[1]*w[1]
def plus(seq): return (sum(v[0] for v in seq), sum(v[1] for v in seq))


def disk_checks():
    zero, one = z(), z(1)
    atoms = (one, z(-1), z(0, 1), z(), z(Q(1,2)),
             z(Q(3,5), Q(4,5)), z(Q(-3,5), Q(4,5)), z(Q(1,2),Q(1,2)))
    powers = {}
    starts = (1, 2, 7)
    for w in atoms:
        v = [one]
        for j in range(2*5*max(starts)):
            v.append(mul(v[-1],w))
        powers[w] = v
    cases = positivity = recurrence = 0
    for r in range(1, 5):
        for rest in combinations_with_replacement(atoms, r-1):
            ws = (one,)+rest
            # The recurrence denominator B(t)=prod(1-wt).
            den = [one]
            for w in ws:
                den.append(zero)
                for j in range(len(den)-1, 0, -1):
                    den[j] = sub(den[j],mul(w,den[j-1]))
            for M in starts:
                G = r + int(M==2)
                K = 2*G*M
                c = Q(1,den_c(G,M))
                weights = [Q(K+1-j,K+1) for j in range(K+1)]
                for w in ws:
                    kf = 1+2*sum(weights[j]*powers[w][j][0] for j in range(1,K+1))
                    need(kf>=0 and (w!=one or kf==K+1),"harmonic Fejer test")
                    positivity += 1
                sm = [plus([powers[w][j] for w in ws]) for j in range(K+1)]
                tail = sum(weights[j]*sm[j][0] for j in range(M,K+1))
                need(tail>=Q(G+1,2),"Fejer mass after deleted prefix")
                need(max(map(a2,sm[M:K+1]))>=Q(1,4*M*M),"Fejer moved time")
                need(max(map(a2,sm[M:M+r]))>=c*c,"compressed window")
                for k in range(r,K-M+1):
                    need(plus([mul(den[j],sm[M+k-j]) for j in range(r+1)])==zero,
                         "exact denominator recurrence")
                    recurrence += 1
                cases += 1
    return {"r_range":[1,4],"starts":list(starts),"exact_disk_configuration_windows":cases,
            "individual_harmonic_kernel_evaluations":positivity,
            "recurrence_coefficients_exactly_zero":recurrence}


def large_complex_spread():
    # z_i = D (a very large integer) and b unit roots. Exact rational
    # F_m/D^m computed independently from the two raw power sums.
    units = (z(1),z(-1),z(0,1),z(0,-1),z(Q(3,5),Q(4,5)))
    cases = 0
    for n in range(2,7):
        G = n*n//4
        for M in (1,2,7):
            cden = den_c(G,M)
            D = (2*n*n*cden+1)**(n-1)
            need(D**M > (2*n*n*cden)**(n-1),"large-spread regime")
            selected = units[:n-1]
            pw = [z(1) for _ in selected]
            norms = []
            for m in range(1,M+G):
                pw = [mul(x,w) for x,w in zip(pw,selected)]
                if m<M:
                    continue
                A = plus([z(D**m),*pw])
                B = plus([z(Q(1,D**m)),*[(x,-y) for x,y in pw]])
                f = mul(A,B)
                norms.append(a2(f)/(D**(2*m)))
            need(max(norms)>=Q(1,4*cden*cden),"actual normalized form factor")
            cases += 1
    return {"N_range":[2,6],"starts":[1,2,7],"strict_archimedean_threshold_cases":cases}


def vp(n, p):
    if n==0:
        raise ValueError("valuation of zero not requested")
    v=0
    while n%p==0:
        v+=1; n//=p
    return v


def floor_log(G,p):
    x=1; v=0
    while x*p<=G:
        x*=p; v+=1
    return v


def finite_places():
    # For rational atoms sign*p^e, clear the two denominators independently
    # as integers and compute p-adic valuations, not a floating p-adic proxy.
    tally = Counter()
    atoms=tuple((e,s) for e in (-1,0,1) for s in (-1,1))
    primes=(2,3,5,7,11)
    for p in primes:
        for n in range(2,8):
            G=n*n//4
            J=13+G
            tab={(d,j):p**(d*j) for d in (0,1,2) for j in range(1,J)}
            for nodes in combinations_with_replacement(atoms,n):
                lo=min(t[0] for t in nodes); hi=max(t[0] for t in nodes)
                spread=hi-lo
                exponents=[]
                for j in range(1,J):
                    A=sum((s if j%2 else 1)*tab[e-lo,j] for e,s in nodes)
                    B=sum((s if j%2 else 1)*tab[hi-e,j] for e,s in nodes)
                    if A and B:
                        exponents.append(max(Q(0), spread-Q(vp(A,p)+vp(B,p),j)))
                    else:
                        exponents.append(Q(0)) # equals log_p max(1, |0|^(1/j))
                for M in (1,2,7,13):
                    H=max(exponents[M-1:M+G-1])
                    need(spread>=H>=spread-Q((n-1)*floor_log(G,p),M),
                         "two-sided finite-place norm window")
                    if p>=n:
                        need(H==spread,"good-place exact equality")
                        tally["good_prime_windows"]+=1
                    else:
                        tally["bad_prime_windows"]+=1
                        if H<spread:
                            tally["bad_windows_with_strict_loss"]+=1
    fs=[(2*Q(1,2)**m+1)*(2*Q(2)**m+1) for m in (1,2)]
    need(fs==[Q(10),Q(27,2)],"bad-place concrete example")
    need(max(Q(0),*[-Q(vp(f.numerator,2)-vp(f.denominator,2),j)
                     for j,f in enumerate(fs,1)])==Q(1,2),
         "strict example log_2 H")
    return {"primes":list(primes),"N_range":[2,7],"starts":[1,2,7,13],
            "atom_set":"{±p^(-1),±1,±p}",**dict(tally)}


def arch_sharp_illustration():
    # Stable evaluation: compute log D-log H directly, not the difference
    # of two almost identical logs. Never evaluate 2^m as a large float.
    results={}
    for n in (3,4,6):
        b=n-1; G=n*n//4
        row=[]
        for M in (10**3,10**6,10**12):
            deficit=log(2.0) # F_M=1 exactly
            for k in range(1,G):
                m=M+k
                theta=pi*(1+k/M)/b         # z^j has angle 2j theta
                amp=-sin(pi*k/M)/sin(theta)
                S=amp*complex(cos((b-1)*theta),sin((b-1)*theta))
                tiny=exp2(-m) if m<1075 else 0.0
                scaled=abs((1+tiny*S)*(tiny+S.conjugate()))
                deficit=min(deficit,-log(scaled)/m)
            row.append(round(deficit*M/log(M),8))
        results[n]=row
    return {"description":"illustrative binary64 M(log 2 - log H)/log M, not a limit proof",
            "starts":[10**3,10**6,10**12],"per_N":results}


def rational_global_illustration():
    nodes=(Q(2),-Q(3,2),Q(1,5)); g=2
    pset=(2,3,5)
    def v(f,p): return vp(f.numerator,p)-vp(f.denominator,p)
    def lq(w): return log(w.numerator)-log(w.denominator)
    maxabs=max(map(abs,nodes)); minabs=min(map(abs,nodes))
    spreads=[max(v(x,p) for x in nodes)-min(v(x,p) for x in nodes) for p in pset]
    hratio=maxabs/minabs
    for p,d in zip(pset,spreads): hratio*=p**d
    need(hratio==600,"exact multiplicative ratio height")
    rows={}
    for M in (1,2,8,32,128):
        f=[sum(x**j for x in nodes)*sum(x**(-j) for x in nodes) for j in range(M,M+g)]
        # Select the archimedean winner by exact rational power comparison.
        val,best=Q(1),1
        for j,x in enumerate(f,M):
            if abs(x)**best>val**j: val,best=abs(x),j
        exps=[max([Q(0)]+[-Q(v(x,p),j) for j,x in enumerate(f,M) if x])
              for p in pset]
        h=lq(val)/best+sum(float(e)*log(p) for p,e in zip(pset,exps))
        rows[M]={"finite_base_p_exponents":list(map(str,exps)),
                 "illustrative_log_height_minus_log600":round(h-log(600),12)}
    return {"rational_nodes":["2","-3/2","1/5"],"finite_primes":list(pset),
            "multiplicative_spread_height":"600","windows":rows}


def main():
    start=time.monotonic()
    report={"scope":"finite controls, not proofs of universality, asymptotics, or BGS",
            "exact_disk":disk_checks(),"exact_complex_raw":large_complex_spread(),
            "exact_finite":finite_places(),
            "arch_sharp_illustration":arch_sharp_illustration(),
            "rational_global_illustration":rational_global_illustration()}
    report["elapsed_seconds"]=round(time.monotonic()-start,4)
    report["python"]=platform.python_version()
    report["self_sha256"]=sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
