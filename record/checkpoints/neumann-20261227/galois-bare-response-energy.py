#!/usr/bin/env python3
"""Exact signed-fold energy integral; all breakpoints lie on (1/820)Z."""
from fractions import Fraction as F
def folded_energy():
    Q=820; D=6*Q; Z=41*D; p=41
    H=[]
    for k in range(D):
        nums=(5*(q*D+k) for q in range(10,16))
        H.append(sum(16*a*max(0,Z-abs(4*a-6*Z))**2 for a in nums))
    eta=[H[k]-H[-k%D] for k in range(D)]
    resid=[p*eta[k]-sum(eta[(k+j*(D//p))%D] for j in range(p)) for k in range(D)]
    w=[41,216,27,272,27,216,41]
    for deg in range(8):
        assert sum(F(c,840)*F(j,6)**deg for j,c in enumerate(w)) == F(1,deg+1)
    B=F(sum(c*resid[(6*i+j)%D]**2 for i in range(Q) for j,c in enumerate(w)), Q*840*(p*Z**3)**2)
    assert B>0
    return B
if __name__=="__main__":
    B=folded_energy(); sq=F(sum(d*d for d in [100,-50,900,-50,3,6,3]),1000**2)
    print("B",B,float(B))
    print("N variance of bare canonical derivative:", B*sq/10,float(B*sq/10))
