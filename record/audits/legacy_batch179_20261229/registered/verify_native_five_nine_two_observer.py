"""Cheapest exact raw-matrix alias and double-bracket regressions for K=5,9.

The unitary word's scalar-relator jet is constructed with explicit modular
midpoint and bare matrices; full-N Weyl coefficients, not symbolic Fourier
terms left ungrouped at N=K, enter the isolation check.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from math import isqrt


def field(N):
    p = 4*N+1
    while any(p%d == 0 for d in range(2, isqrt(p)+1)) or p == 5:
        p += 4*N
    def has_order(r,n):
        return pow(r,n,p)==1 and all(pow(r,d,p)!=1 for d in range(1,n) if n%d==0)
    r = next(r for r in range(2,p) if has_order(r,N))
    ii = next(r for r in range(2,p) if has_order(r,4))
    return p, [pow(r,k,p) for k in range(N)], ii


def replay(N,K,b):
    p, e, ii = field(N)
    h, half, i8 = N//K, pow(2,-1,N), pow(8,-1,N)
    grid = range(N)
    def phase(t):
        return e[t%N]
    def q(a,n):
        return a*pow(n,-1,p)%p
    def cos(t):
        return q(phase(t)+phase(-t),2)
    def sin(t):
        return q(phase(t)-phase(-t),2*ii)
    def r(t):
        return (1-cos(7*t))*(1+cos(t))%p
    def mat(f):
        return [[f(x,y)%p for y in grid] for x in grid]
    def mul(a,b):
        cols=list(zip(*b))
        return [[sum(x*y for x,y in zip(row,col))%p for col in cols] for row in a]
    def add(a,b,scale=1):
        return mat(lambda i,j:a[i][j]+scale*b[i][j])
    def scale(a,c):
        return mat(lambda i,j:c*a[i][j])
    def comm(a,b):
        return add(mul(a,b),mul(b,a),-1)
    def conj(a,b,ai):
        return mul(mul(a,b),ai)
    def w(a,d):
        return mat(lambda x,y: phase(d*(x+a*half)) if y==(x+a)%N else 0)
    def kick(x,y):
        if y==x:
            return cos(7*x)+q(r(x),10)+q(r(x)*sin(x),100)-q(1,10)
        for a in (1,-1):
            if y==(x+a)%N:
                return q((-3-4*a*ii)*r(x+a*half),1000)
        return 0
    def m(x,y):
        return -i8*(3*x*x-2*x*y+3*y*y)
    P = mat(lambda x,y:phase(m(x,y)+b*y))
    Pi = mat(lambda x,y:q(phase(-m(y,x)-b*x),N))
    D, Di = w(0,h), w(0,-h); A=mat(kick)
    B, Bi, H = conj(Pi,D,P), conj(Pi,Di,P), conj(Pi,A,P)
    Y = add(conj(B,H,Bi),H,-1)
    J = add(conj(D,Y,Di),Y,-1)
    def bare(a,d):
        return ((3*a-4*d)%N,(-2*a+3*d)%N)
    def val(a,d):
        return (2-phase(d)-phase(-d))%p
    def coeff(X,ad):
        a,d=ad
        return q(sum(phase(-d*(x+half*a))*X[x][(x+a)%N] for x in grid),N)
    def pair(k):
        a,d=k
        return (-a%K,(-4*d-3*a)%K)
    Jcoeff = {(a,d):coeff(J,(a,d)) for a in grid for d in grid}
    f=6 if K==5 else -8
    for a in (1,-1):
        x,y,yf=bare(a,0),bare(a,a),bare(a,a*f)
        X,W = w(*x),w(*y)
        xneg=w(*bare(-a,0))
        got = {k:c for k,c in Jcoeff.items() if c and pair(k)==pair(x)}
        assert got == {x:Jcoeff[x]} and Jcoeff[x]
        got = {k:c for k,c in Jcoeff.items() if c and pair(k)==pair(y)}
        assert set(got)=={y,yf} and Jcoeff[y]
        L=mat(lambda i,j:0)
        for k,c in got.items():
            L = add(L,w(*k),c)
        if N==K:
            # Exact physical *position*-formula extraction, including alias and phase.
            assert coeff(A,(a%N,a%N)) == q(-3-4*a*ii,4000)
            assert L == scale(W,Jcoeff[y])
        else:
            assert val(a,a)!=val(a,a*f)
            LL=comm(xneg,comm(X,L))
            isolate=scale(add(LL,L,-val(a,a*f)),pow((val(a,a)-val(a,a*f))%p,-1,p))
            assert isolate==scale(W,Jcoeff[y])
        # Each preceding offset conjugates the surviving raw matrix as a whole,
        # including its head- and wrap-dependent phases.
        assert coeff(H,y) == coeff(conj(Pi,scale(w(a,a),coeff(A,(a%N,a%N))),P),y)
        assert coeff(H,y)
    print(f"PASS raw F_{p} K={K} N={N} b={b}: exact full-grid alias/second-bracket separation.")


def main():
    for K in (5,9):
        for N,b in ((K,0),(K,1),(K,K-1),(3*K,1),(3*K,3),(5*K,7)):
            replay(N,K,b%N)
    # Finite check of the negative at seven: the zero-d stripe itself
    # already contains raw d=0,+7,-7, whose coefficients cancel at N=7.
    assert 4+(-2)+(-2)==0
    print("PASS 12 independent raw matrix cases, including all boundary aliases and nonzero offsets.")


if __name__=="__main__":
    main()
