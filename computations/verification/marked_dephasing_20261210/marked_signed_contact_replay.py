#!/usr/bin/env python3
"""Independent, deterministic replay; standard library, no data files.

Exact finite graph/occupancy checks; numerical Fourier and time-vs-pair checks.
Run both python3 FILE and python3 -O FILE. This does not test BGS universality.
"""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, pi, sin, sqrt
from random import Random


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def e(x):
    return exp(2j * pi * (float(x) % 1))


def sinc(x):
    return 1.0 if x == 0 else sin(pi*x)/(pi*x)


def cubic(z):
    """Cardinal cubic four-box spline, evaluated exactly for rational z."""
    r = abs(z)
    if r >= 2:
        return F(0)
    if r >= 1:
        return (2-r)**3 / 6
    return F(2, 3)-r*r+r**3/2


def exact_counts():
    cases = admissible = sharp = spline = schur = 0
    for n in range(1, 5):
        labels = range(n)
        off = list(combinations(labels, 2))
        for b in product(range(3), repeat=n):
            for mask in range(1 << len(off)):
                R = set()
                for k, (i, j) in enumerate(off):
                    if (mask >> k) & 1:
                        R.update(((i, j), (j, i)))
                B = {r for r, _ in R}
                require(len(B) <= len(R), "ordered-incidence bound")
                for S in (set(labels), B):
                    counts = [sum(b[r] == v for r in S) for v in range(3)]
                    C = {(r, t) for r in S for t in S if r != t and b[r] == b[t]}
                    require(sum(x*x for x in counts) == len(S)+len(C), "square mass")
                    if C <= R:
                        require(len(S)**2 <= 3*(len(S)+len(R)), "pigeonhole")
                        if S == B:
                            require(sum(x*x for x in counts) <= 2*len(R), "bad mass")
                        admissible += 1
                    cases += 1
    for L in range(2, 26):
        for s in range(L+1):
            m = [1+int(j < s) for j in range(L)]
            diag = sum(m)
            P = sum(k*(k-1) for k in m)
            require(sum(k*k for k in m)-diag == P == 2*s, "root duplicates")
            sharp += 1
    for den in range(1, 33):
        for num in range(-3*den, 3*den+1):
            z = F(num, den)
            b = sum((-1)**j*comb(4,j)*max(z+2-j,0)**3 for j in range(5))/6
            kval = F(3,2)*cubic(z)
            require(b==cubic(z) and 0 <= kval <= 1, "four box cubic spline")
            require((kval == 0) == (abs(z) >= 2), "cubic support")
            spline += 1
    rng = Random(7801)
    for k in range(1, 12):
        for _ in range(20):
            w = [[rng.randrange(10) for j in range(k)] for i in range(k)]
            x = [rng.randrange(-7,8) for i in range(k)]
            C = max(max(map(sum,w)), max(map(sum,zip(*w))))
            require(sum(w[i][j]*x[i]*x[j] for i in range(k) for j in range(k))
                    <= C*sum(t*t for t in x), "asymmetric Schur")
            schur += 1
    return cases, admissible, sharp, spline, schur


def numerical_fourier():
    checked = sandwich = 0
    for alpha in (1/128, 1/32, 1/9, 1/4):
        H = ceil(200/alpha)
        # Exact uniform omitted-tail bound, independent of the test frequency.
        tail = 1/(pi**4*alpha**3*H**3)
        kvals = [1.5*alpha*sinc(alpha*n)**4 for n in range(H+1)]
        for x in (0, alpha/3, alpha, alpha*1.98, 2*alpha, 0.3, 0.49, 0.5):
            num = kvals[0]+2*sum(kvals[n]*e(n*x).real for n in range(1,H+1))
            pred = 1.5*float(cubic(F(str(x))/F(str(alpha))))
            require(abs(num-pred) <= tail+5e-12, ("infinite-sum spectrum",alpha,x,num,pred))
            checked += 1
        for A, T in ((-27,1), (12,8), (-9,35), (77,111)):
            B=A+T-1
            for n in range(A-ceil(7/alpha), B+ceil(7/alpha)+1):
                Hn=sum(1.5*alpha*sinc(alpha*(n-i))**4 for i in range(A,B+1))
                def J(k):
                    return sinc(alpha*k)**2+sinc(alpha*k+0.5)**2
                env=3*pi*pi*(J(n-A)+J(n-B))
                require(abs(int(A<=n<=B)-Hn)<=env+1e-14, "pointwise sandwich")
                sandwich += 1
    return checked,sandwich


def numerical_windows():
    rng=Random(471511)
    Q=1200
    roots=[e(t/Q) for t in range(Q)]
    checked=0
    ratio=0
    def ph(t):
        return roots[t%Q]
    for trial in range(96):
        N=rng.randrange(2,18)
        if trial%4 == 0:
            phases=[rng.randrange(5)*Q//5 for _ in range(N)]
        elif trial%4 == 1:
            phases=[(rng.choice([0, Q//4, Q//2])+rng.choice([-1,0,0,2]))%Q for _ in range(N)]
        elif trial%4 == 2:
            phases=[i*Q//N for i in range(N)]
        else:
            phases=[rng.randrange(Q) for _ in range(N)]
        def sign():
            return rng.choice((0., 0.5, 1., -1., 1j, -1j, 0.3+0.4j))
        a=[sign() for _ in phases]; b=[sign() for _ in phases]
        h=rng.choice((2,6,16,30,72,200,600))  # delta=h/Q
        alpha=F(h,2*Q)
        A=rng.choice((-39,-1,0,17,93))
        d=rng.choice((-29,-1,0,2,33))
        T=rng.choice((1,5,16,47,129,257))
        B=A+T-1
        u=[zz*ph(d*p) for zz,p in zip(a,phases,strict=True)]
        def S(m,w):
            return sum(c*ph(m*p) for c,p in zip(w,phases,strict=True))
        direct=sum(S(m,u)*S(m,b).conjugate() for m in range(A,B+1))/(N*T)
        diag=sum(x*y.conjugate() for x,y in zip(u,b,strict=True))/N
        pairs=pred=0j
        Ea=Eb=0.
        P=Ph=0
        Uend=Vend=0j
        for i,p in enumerate(phases):
            for j,q in enumerate(phases):
                r=(p-q+Q//2)%Q-Q//2
                D=sum(ph(m*r) for m in range(A,B+1))/T
                c=u[i]*b[j].conjugate()/N
                pairs+=c*D
                pred+=c*D*float(F(3,2)*cubic(F(2*r,h)))
                P += (i != j and abs(r)<=h)
                if 2*abs(r)<=h:
                    Ph += (i != j)
                    Ea+=abs(a[i]*a[j]); Eb+=abs(b[i]*b[j])
                    z=F(2*r,h)
                    # Convention here is sum_n J(n)e(nx), hence the negative half shift.
                    J=float((1-abs(z))/alpha)*(1+e(-z/2))
                    J*=ph(A*r)+ph(B*r)
                    Uend+=u[i]*u[j].conjugate()*J
                    Vend+=b[i]*b[j].conjugate()*J
        require(abs(pairs-direct)<2e-12, "direct time versus uncut pairs")
        require(abs(Uend.imag)+abs(Vend.imag) < 1e-8 and min(Uend.real,Vend.real)>=-1e-9,
                "positive endpoint energies")
        endpoint = 3*pi*pi*sqrt(max(0,Uend.real)*max(0,Vend.real))/(N*T)
        coarse = 24*pi*pi*sqrt(Ea*Eb)/(N*T*float(2*alpha))
        require(abs(direct-pred)<=endpoint+2e-11 and endpoint<=coarse+2e-8,"two-bandwidth error")
        require(abs(direct-diag) <= P/N+24*pi*pi/(T*float(2*alpha))*(1+Ph/N)+1e-10,
                "linear collision corollary")
        if endpoint:
            ratio=max(ratio,abs(direct-pred)/endpoint)
        checked+=1
    # True window means for duplicated roots; complete periods remove distinct-root pairs.
    sharp=0
    for L in range(3,24):
        rts=[e(j/L) for j in range(L)]
        for s in (0,1,L//2,L):
            m=[1+int(j<s) for j in range(L)]; N=sum(m)
            value=sum(abs(sum(m[j]*rts[(j*n)%L] for j in range(L)))**2
                      for n in range(-L,2*L))/(3*L*N)
            require(abs(value-1-2*s/N)<1e-13, "sharp equality by direct time averaging")
            sharp+=1
    return checked,sharp,ratio


if __name__=="__main__":
    print("counts: ordered-graph/subsets, covered, sharp, rational-spline, Schur =",exact_counts())
    print("Fourier-transform and endpoint checks =", numerical_fourier())
    n, h, eta = numerical_windows()
    print(f"direct weighted windows={n}, exact-period sharp replays={h}, max endpoint-bound ratio={eta:.6g}")
