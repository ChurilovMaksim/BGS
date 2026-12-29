if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite integral and centered-moment fixtures only; not a native orbit simulation."""
import json
from pathlib import Path
from math import cos, exp, log, pi, sqrt, factorial
from fractions import Fraction
from scipy.special import gammaln, gammainc
from scipy.integrate import quad


def main():
    rows=[]
    for N in (41,1681):
        S0=N*N/2
        for rho in (.2,.5,2/3,.85,.95):
            h=round(rho*rho*S0)
            center=sqrt(h/S0)
            # Stable finite integral in central fluctuation coordinate.
            low=max(-center*N,-35.)
            high=min((1-center)*N,35.)
            logfac=gammaln(h+1)
            def mass(t):
                th=center+t/N
                v=th*th*S0
                return 0. if v==0 else exp(-v+h*log(v)-logfac)
            w=quad(mass,low,high,epsabs=1e-14,limit=250)[0]/N
            formula=exp(gammaln(h+.5)-gammaln(h+1))*gammainc(h+.5,S0)/(2*sqrt(S0))
            assert abs(w-formula) < 3e-9*formula+1e-16
            for k in (-2,0,1,3):
                val=N*quad(lambda t:mass(t)*cos(pi*k*(center+t/N)),low,high,epsabs=1e-13,limit=250)[0]
                target=cos(pi*rho*k)/rho
                err=abs(val-target)
                if N>=1681:
                    assert err < .001
                rows.append({'N':N,'rho':rho,'h':h,'k':k,'scaled_value':val,'target':target,'error':err})
    # Coefficients of exp(S(e^t-1-t)), as a polynomial in S through t^16.
    # Exact rational coefficient arithmetic; only k<=8 powers can contribute.
    poly={0:Fraction(1)}
    base={t:Fraction(1,factorial(t)) for t in range(2,17)}
    power=poly.copy()
    coefficients={}
    for k in range(1,17):
        out={}
        for i,a in power.items():
            for j,b in base.items():
                if i+j<=16: out[i+j]=out.get(i+j,Fraction())+a*b
        power=out
        c=power.get(16,Fraction())*Fraction(factorial(16),factorial(k))
        if c: coefficients[k]=c
    assert max(coefficients)==8
    assert all(c.denominator==1 and c>0 for c in coefficients.values())
    assert coefficients[1]==1
    assert coefficients[8]==Fraction(factorial(16),2**8*factorial(8))
    # Exact illustrative scale and fixed-channel upper bound.
    r=Fraction(2,3)
    c=Fraction(-1,2)
    L=Fraction(1,4)
    assert c/r==Fraction(-3,4)
    assert ((1-L)*c+L)/r==Fraction(-3,16)
    out={'case_count':len(rows),'max_error_N1681':max(r['error'] for r in rows if r['N']==1681),'moment16_coefficients':{k:int(v) for k,v in coefficients.items()},'scope':'finite gamma and centered-moment controls only','cases':rows}
    print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))


if __name__=='__main__':
    main()
