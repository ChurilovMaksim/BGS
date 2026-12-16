#!/usr/bin/env python3
"""Exact finite arithmetic replay for the full TRACE-672 window.

Integer and rational square sums and outward square roots only; stdlib;
n=3,...,55. This verifies constants of the analytic affine-closure and
dyadic Hilbert--Schmidt arguments, not an eigensolver or their asymptotic
extension. No site-killed assertion is tested.
"""
from fractions import Fraction as F
from math import isqrt

def need(ok):
    if not ok:
        raise ArithmeticError("exact replay failed")

def sqrt_up(x):
    x=F(x)
    need(x>=0)
    S=10**62
    z=x.numerator*S*S
    r=isqrt(z//x.denominator)
    return F(r+int(r*r*x.denominator!=z),S)

def ssq(a,b,lo,hi):
    if hi<lo:return 0
    H=lambda t:t*(t+1)*(2*t+1)//6
    G=lambda t:t*(t+1)//2
    return (a*a*(H(hi)-H(lo-1))
           +2*a*b*(G(hi)-G(lo-1))+b*b*(hi-lo+1))

def bn(N,q):
    ll=(5*N+4*q-1)//(4*q)
    lh=3*N//(2*q)
    hh=7*N//(4*q)
    return ssq(4*q,-5*N,ll,lh)+ssq(-4*q,7*N,lh+1,hh)

def w(t):
    return 16*(1-4*abs(t-F(3,2)))**2

A,B,tau=F(1151,1000),F(685,1000),F(1,10**80)
need(2*F(9,20)**2+F(251,1000)**2 < B*B)
need((F(251,1000)-F(1,20))**2>F(101,2500))
def exact_bare_and_cue(N, n):
    b = F(16, N**4) * (bn(N, 1) + sum(
        (7**(2*r)-7**(2*r-2)) * bn(N, 3*7**(r-1))
        for r in range(1, n+1)))
    cue = F(16*bn(N, 1), N**3)
    return b, cue

# Earlier levels: uniform nonperturbative-in-the-series affine closure bound.
Nmax = 7**48
C = F(1151,500)
need(F(7,4)*C*tau*Nmax**2 < 55)
need(F(1600*49*55*3*10**27,Nmax) < F(1,10**6))
for n in range(3,49):
    N = 7**n
    bare, cue = exact_bare_and_cue(N, n)
    physical = bare + F(1,10**6)
    need(physical < F(1643,1000) and cue - physical > F(51,50))
print("TRACE-672 exact full affine-closure bounds: 46 dimensions n=3,...,48")

for n in range(49,56):
    N=7**n
    s=tau*N
    ell=(F(5,4)/s).__floor__()
    need(1<=ell<=3*N//49)
    def g(L):
        return B*s*sqrt_up(L)+(2*A*B/3)*s*s*L*sqrt_up(L)+(A*B/2)*s*s*L
    Gell=g(ell)
    def delta(L):
        q,r=divmod(L,ell)
        return q*Gell+g(r)
    u=5*N//4+1
    M=7*N//4-u+1
    D=1<<(M-1).bit_length()
    K=D.bit_length()-1
    def R(L):
        return 1+F((2*n+1)*(L-1),N)
    base=sqrt_up(16*R(M))*delta(u)
    tail=0
    for j in range(K):
        L=1<<j
        count=(M+L-1)//(2*L)
        need(count>0)
        if count>16:
            W=F(16*D,2*L)*R(L)
        else:
            W=0
            for k in range(count):
                lo=(2*k+1)*L
                hi=min((2*k+2)*L,M)
                need(hi>lo)
                t0,t1=F(u+lo,N),F(u+hi-1,N)
                W+=w(min(t1,max(t0,F(3,2))))*R(hi-lo)
        tail+=sqrt_up(W)*delta(L)
    bare, cue = exact_bare_and_cue(N, n)
    V=(sqrt_up(bare)+base+tail)**2
    bound=F(1643,1000) if n<=54 else F(5,3)
    need(V<bound)
    need(cue-V>1)
    if n==54:
        need(base+tail<F(69564,10**9))
        need(V<F(1642950,10**6))
    if n==55:
        need(base<F(71661,10**7) and tail<F(19149,10**7))
        need(cue-V>F(2001,2000))
        need(V<F(1666131952211,10**12))
    print(f'n={n}: bare={float(bare):.12f}, sqrt-band error<={float(base+tail):.12g}, V upper {float(V):.12f}')
