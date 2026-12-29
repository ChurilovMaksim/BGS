if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact heat coefficient, slope and duration arithmetic; not native orbit simulation."""
from fractions import Fraction
from pathlib import Path
from math import exp,log,ceil,sqrt
import json


def main():
    q=Fraction(11,2)
    assert q**3 > 6**2  # q_*<6^(-1/3)
    slopes=0
    for i in range(101):
        s=-Fraction(i,100)
        t=(-2+3*s)/(3-4*s)
        assert Fraction(-73,100)<t<Fraction(-65,100)
        assert Fraction(299,100)+Fraction(399,100)*Fraction(65,100)>q
        slopes+=1
    heat=0
    for N in (41,1681,68921):
        for k in (0,1,2,4,8):
            x=3.141592653589793*k*k/(2*N)
            assert abs(exp(-x)-(1-x+x*x/2)) <= x**3/6+1e-15
            heat+=1
    lam=3+2*sqrt(2)
    qstar=1/sqrt(5.5)
    gamma=-log(qstar)/log(lam)
    assert gamma>1/3
    rows=[]
    for n in (1,2,3,5,10,20):
        N=41**n
        for times in (1,2,3,4):
            l=ceil(times*log(N)/log(lam))+1
            leading=sqrt(N)*lam**(-(l-1)/2)
            target=N**((1-times)/2)
            assert leading<=target*(1+1e-10)
            rows.append({'N':N,'duration_factor':times,'l':l,'leading_over_target':leading/target,'correction_exponent':gamma*times})
    out={'slope_checks':slopes,'heat_taylor_checks':heat,'duration_fixtures':rows,'qstar_exponent':gamma,'scope':'finite exact slope/heat and logarithmic scale arithmetic only'}
    Path(__file__).with_name('long_chronological_quantum_aperture_nuclear_decay_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='duration_fixtures'},indent=2))


if __name__=='__main__':
    main()
