#!/usr/bin/env python3
"""Directed guards for the level-28 physical linear-plus-residual comparison."""
from fractions import Fraction as F
import json
from math import isqrt

N=41**28
T=5*N//41
L=10**16
SCALE=10**140
pilo=F(157,50)
a=F(1151,1000)
s=F(N,10**80)
root=41**14
fourth=41**7

def ck(p,m):
    if not p: raise RuntimeError(m)

def up(x):
    x=F(x)
    q=(x.numerator*SCALE*SCALE+x.denominator-1)//x.denominator
    z=isqrt(q)
    return F(z+(z*z!=q),SCALE)

def ceil(x,d=10**12):
    x=F(x)
    return (x.numerator*d+x.denominator-1)//x.denominator

def main():
    H=F(9,8)+128*27
    G=F(9,8)+32*27
    ck(T%2==1 and 4*L<T<10**51 and 4*root*L<T and 2*L<root,
       "dynamic cutoff and exact alias-free weighted energy")
    ck(a*a*(up(2*H)+up(2*G)*(1+F(6*L,T)))<180 and 125*a<150,
       "native coarse orbit guard")
    sig=F(66037,160000)
    b=150*s
    ck(b<F(1,10), "small skew gauge")
    hd=s*up(sig*F(T,8*L))
    d2=2*b*hd+b*s
    h2=180*s*s*T/F(14*L,5)
    c=s+d2
    ed=T*(2*b**3+2*b*hd*hd+4*b*b*hd+h2*(2*c+d2)+c*d2)
    ga=up(sig*s*s*T)+180*s*s*T/isqrt(L)
    eb=42*L*ga*up(2*L+1)/T
    Gamma=root*ga
    xi=180*root*s*s*T/isqrt(L)
    energy=2*(1+8*14)
    C4=a*up(up(energy))*s*fourth*up(T)
    J=2*C4+xi
    width=L; K4=F(0); K2=F(0); static=F(0); count=0
    while width:
        cut=(width+15)//16 if width>1 else 0
        factor=(up(F(1,2*cut)) if cut else 1)/pilo
        K=J*factor
        K4+=K; K2+=Gamma*factor
        static+=K*J*(2*up(2*cut+1)+up(2*(width-cut)))
        width=cut; count+=1
    e=N*(ed+4*eb)
    dyn_phys=2*root*(hd+h2)
    seam=up(4*count*Gamma*Gamma*40/(2*pilo*pilo*T))
    ck(1+16*F(7,3)<40, "harmonic bound")
    ck(dyn_phys<33 and static<3 and up(2*e)<F(654,10)*10**6,
       "dynamical powers and static unnormalized Hilbert-Schmidt")
    ck(K4<F(24,100) and C4+xi<F(17,100) and seam<F(1,10**10)
       and xi<F(3,10**9), "Taylor and cyclic gauge bounds")
    ck(2*root*(hd+h2)+2*K2+up(2*e)/2<7*10**9
       and Gamma+static+up(2*e)/2<6*10**9, "uniform physical A_r")
    ck(up(2*e)/2 < F(33,10)*10**7
       and 33+3+2*seam+xi*(1+2/pilo)+F(1,2)*(2*K4+C4+xi)**2<40,
       "linearization residual")
    ck(4/pilo**2<1 and a*a*s*s*T*up(energy)<F(1,10**24),
       "entry fourth-moment constant")
    print(json.dumps({
        "Lambda":L,
        "weighted_additive_energy_factor":energy,
        "sqrt_2_N_dynamic_bridge_ceil_1e12":ceil(up(2*e)),
        "static_HS_Hamiltonian_ceil_1e12":ceil(static),
        "static_gauges_S4_sum_ceil_1e12":ceil(K4),
        "gauge_cyclic_seam_difference_sum_ceil_1e12":ceil(seam),
        "n":28,
        "power_envelope":"7e9+6e9t",
        "linear_entry4_squared":"<1e-24 sqrt(g)(1+t)^2",
        "residual_HS":"<3.3e7(1+t)+40(1+t)^2"},
        sort_keys=True))

if __name__=="__main__":
    main()
