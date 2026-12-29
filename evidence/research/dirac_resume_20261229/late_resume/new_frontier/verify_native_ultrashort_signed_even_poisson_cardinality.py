if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite checks for the exact analytic coefficient/normalization kernel; not native orbit simulation."""
import json
from fractions import Fraction
from math import comb, factorial
import mpmath as mp
from pathlib import Path


def add(poly, key, value):
    poly[key] = poly.get(key, Fraction()) + value


def mul(a,b,degree):
    out={}
    for (r,j),u in a.items():
        for (s,k),v in b.items():
            if r+s <= degree:
                add(out,(r+s,j+k),u*v)
    return {k:v for k,v in out.items() if v}


def main():
    checks=0
    for degree in (0,2,6,12,24):
        for S in (Fraction(1,7),Fraction(3),Fraction(29,13)):
            base={(2,2):S,(2,0):-S}
            exponent={(0,0):Fraction(1)}
            power=exponent.copy()
            for h in range(1,degree//2+1):
                power=mul(power,base,degree)
                for key,val in power.items():
                    add(exponent,key,val/factorial(h))
            for r in range(degree+1):
                total=Fraction()
                for j in range(degree+1):
                    val=exponent.get((r,j),0)*factorial(r)
                    if r%2==0 and j%2==0 and j<=r:
                        k,h=r//2,j//2
                        want=Fraction(factorial(r),factorial(k))*S**k*(-1)**(k-h)*comb(k,h)
                    else:
                        want=0
                    assert val==want
                    total+=val
                    checks+=1
                assert total==(1 if r==0 else 0)
    mp.mp.dps=70
    norm=[]
    constant=mp.log(mp.pi/2)/2+2*mp.log(mp.mpf(3)/2)
    for n in range(1,5):
        N=41**n
        L=mp.exp(-N*N)
        a=L/N
        b=2*mp.pi*L/N
        weights=(4,-4,1)
        vals=[]
        for j in (2,3,4):
            s=j*a/N
            ratio=4*mp.exp(-s)*mp.sin(b/2)**2/mp.expm1(-s)**2
            vals.append(mp.log1p(ratio))
            assert abs(ratio/(2*mp.pi*N/j)**2-1)<mp.mpf('1e-60')
        S=sum(w*v for w,v in zip(weights,vals))/4
        err=abs(S-mp.log(N)/2-constant)
        assert err<1/mp.mpf(N)**2
        norm.append({'N':N,'abs_asymptotic_error':mp.nstr(err,12)})
    out={'exact_coefficient_checks':checks,'stable_extreme_discrete_log_fixtures':norm,'scope':'finite algebra and discrete normalization only'}
    print(json.dumps(out,indent=2))
    Path(__file__).with_name('ultrashort_signed_even_poisson_finite.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
