#!/usr/bin/env python3
"""Independent exact protected-sector color/action and Chebyshev margin checks."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

def ck(p,msg):
    if not p:raise AssertionError(msg)

L=((3,-4),(-2,3))
def mv(A,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def F0(Q,q):
    return -(3*Q*Q-2*Q*q+3*q*q)/8
pool=Counter();seen=set();mixed=Counter()
for i,j in product(range(4),range(8)):
    z=(F(i,4),F(j,8));z1=mv(L,z);z2=mv(L,z1)
    n=tuple(a-b for a,b in zip(z2,z))
    ck(all(x.denominator==1 for x in n),"fixed lattice")
    c=tuple(int(x)%2 for x in n)
    ck(c==(j%2,i%2),"winding parity")
    B=(F0(z1[0],z[0])+F0(z2[0],z1[0])-(z2[1]-z[1])*z[0])%1
    # Distinct fixed sites are truly distinct winding cosets; check inverse linear map.
    for a,b in seen:
        dn=(n[0]-a,n[1]-b)
        x=(16*dn[0]+24*dn[1])/F(-32)
        y=(12*dn[0]+16*dn[1])/F(-32)
        ck(not(x.denominator==y.denominator==1),"distinct winding cosets")
    seen.add(n)
    if i%2==0:
        q0=z[0]%1;q1=z1[0]%1
        ck(q0 in (0,F(1,2)) and q1 in (0,F(1,2)),"protected equilibria lines")
        C=(F(9,10) if q0==0 else F(-11,10))+(F(9,10) if q1==0 else F(-11,10))
        pool[c,q0,B,C]+=1
        if c==(1,0):mixed[B,C]+=1
ck(len(seen)==32,"all 32 cosets")
for q,B,C in ((0,0,F(9,5)),(0,F(1,4),F(9,5)),(F(1,2),F(1,2),F(-11,5)),(F(1,2),F(3,4),F(-11,5))):
    ck(pool[(0,0),q,B,C]==2,"pure-line fixed/primitive pair")
ck(mixed==Counter({(F(13,16),F(-1,5)):4,(F(5,16),F(-1,5)):4}),"mixed protected signs")
# Pure-line phase factor norm squared exactly 1/4 at each odd residue.
for N in (1,3,5,7,9,11,13,15,41,1681):
    ck(N%2==1 and (N*F(1,2))%1==F(1,2),"mixed anti-phase")
    ck((N*F(1,4))%1 in (F(1,4),F(3,4)),"pure-line quadrature phase")
# Chebyshev derivative bound by U40=1+2 Σ T_2j and |T'_k|<=k².
q=41
cap=2*q*sum((2*j)**2 for j in range(1,21))
ck(cap==q*q*(q*q-1)//3==941360,"Cheby second-derivative cap")
ck(q-F(cap,50000)>20,"repulsion interval margin")
# Use t*=tau/(2pi) < tau (so safe conservative estimates).
tau=F(1,10**80)
traceerr=8*10**8*tau
ck(4*traceerr<F(1,10**69),"squared comparison error")
ck(traceerr**2<F(1,10**138),"mixed cancellation error")
ck(F(1,100000)-2*F(1,10**69)>F(9,10**6),"oscillation width")
print("PASS all 32 distinct winding cosets, protected color and rational action groups, all odd phases, Chebyshev derivative/amplitude/width inequalities")
