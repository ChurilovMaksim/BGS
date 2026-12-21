#!/usr/bin/env python3
"""Directed rational guard for the finite punctured native positional tubes."""
from fractions import Fraction as F
from math import factorial, isqrt
import json

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

from math import isqrt
SCALE=10**120
def upper_sqrt(x):
    return F(isqrt((x.numerator*SCALE*SCALE)//x.denominator)+1,SCALE)
def transport(n):
    N=41**n; T=5*N//41; tau=F(1,10**80); L=10**(22 if n==30 else 24)
    s=N*tau; sigma=F(66037,160000); kappa=s*s*T
    H=F(9,8)+128*(n-1); G=F(9,8)+32*(n-1)
    a=F(1151,1000); pi_lo=F(157,50)
    guard=a*a*(upper_sqrt(2*H)+upper_sqrt(2*G)*(1+F(6*L,T)))
    if not (T%2==1 and T<10**51 and 4*41**(n//2)*L<T and guard<180 and 125*a<150 and 150*s<F(1,10)):
        raise ValueError("native dynamic cutoff")
    b=150*s
    h=s*upper_sqrt(sigma*T/(8*L))
    d2=2*b*h+b*s
    c=s+d2
    h2=F(900,14)*s*s*T/L # 180/2.8
    e_dyn=T*(2*b**3+2*b*h*h+4*b*b*h+h2*(2*c+d2)+c*d2)
    # At this exact square L, use its integer root, not the upper root.
    gamma=upper_sqrt(sigma*kappa)+180*kappa/isqrt(L)
    e_bridge=42*L*gamma*upper_sqrt(F(2*L+1))/T
    e_static=0
    S=L
    while S>0:
        C=(S+15)//16 if S>1 else 0
        f=gamma*upper_sqrt(F(2*C+1))
        g=gamma*upper_sqrt(F(2*(S-C)))
        k=gamma*upper_sqrt(F(1,2*C))/pi_lo if C else gamma/pi_lo
        e_static+=k*(2*f+g)
        S=C
    return (e_dyn+e_bridge+e_static)/4+gamma/(2*pi_lo)



def sinc_lower_squared(k):
    x, offset = F(k, 4), F(k, 10**6)
    polynomial = sum(((-1)**j * x**(2*j+1) / factorial(2*j+1)
                      for j in range(32)), F(0))
    remainder = x**64 / factorial(64)
    lower = max(F(0), abs(polynomial) - remainder - offset)
    return (lower / (x + offset))**2

def check(n, delta, c, ipr_guard, punctured_guard):
    N, R = 41**n, 41**(n//2)
    T = 5*N//41
    require(T >= 10**6, "arcsin/angle remainder guards")
    require(transport(n) < delta, "directed multicut transport")
    K = 2*(41**9-1)
    require(41**9 > 16*1024**4 and 41**(n-9)-2 > 4, "TRACE-826 threshold")
    d_up = F(1, c*R)
    epsilon_d_sq = F((79*c)**2 * N**3, 2500*10**160)
    require(epsilon_d_sq < F(1,25), "relative resolvent")
    decay = F(625,256)*(F(1,c)/(1-d_up)+F(2*(1+8*n),R))
    require(decay < ipr_guard, "IPR upper")
    S = F(0)
    for k in range(1,49):
        q = 1-F(44*k,7)*delta
        require(q>0, "angular witness")
        S += 2*sinc_lower_squared(k)*(2*q**4-F(1,N))
    full = F(287,440)*(2-F(1,N)+S)
    pairs = 2*ipr_guard**2+2*ipr_guard/R
    ex = F(2*K*K,N)+4*K*(ipr_guard/R+F(1,N))
    punctured = full-pairs-ex
    late = F(410,157)*(1+F(1,10**12))+ex
    require(punctured>punctured_guard, "punctured lower")
    require(late<F(2612,1000), "late upper")
    return {"n":n, "angular_transport_upper":str(delta), "tested_harmonics":48, "relative_resolvent_guard":"1/5",
            "ipr_upper_over_sqrt_N":str(ipr_guard),
            "punctured_center_lower_over_N":str(punctured_guard),
            "own_cesaro_punctured_upper_over_N":"653/250"}

def main():
    base_u, base_v = 1, 0
    for _ in range(5):
        base_u, base_v = 3*base_u+4*base_v, 2*base_u+3*base_v
    require((base_u,base_v)==(3363,2378) and base_v%41==0 and
            base_v%(41**2)!=0 and pow(37,5,41)==1 and 37%41!=1,
            "Pell valuation onset")
    for args in [(30,F(1345,10**12),3000000,F(82,10**8),F(15977,1000)),
                 (31,F(353,10**9),12000,F(204,10**6),F(15976,1000)),
                 (32,F(193,2000000),48,F(51,1000),F(157825,10000))]:
        print(json.dumps(check(*args), sort_keys=True))

if __name__ == "__main__":
    main()
