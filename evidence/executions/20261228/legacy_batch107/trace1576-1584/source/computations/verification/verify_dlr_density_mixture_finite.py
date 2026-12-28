"""Finite exact canonical mixture and circular truncated-kernel checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import sympy as sp

def verify():
    t=sp.symbols('t',real=True)
    lo,mid,hi=sp.Rational(5,4),sp.Rational(3,2),sp.Rational(7,4)
    left=16*(1-4*(mid-t))**2;right=16*(1-4*(t-mid))**2
    total=sp.integrate(left,(t,lo,mid))+sp.integrate(right,(t,mid,hi))
    assert total==sp.Rational(8,3)
    def val(m):
        ans=0
        for w,a,b in ((left,lo,mid),(right,mid,hi)):
            if m<=a:ans+=sp.integrate(w*m,(t,a,b))
            elif m>=b:ans+=sp.integrate(w*t,(t,a,b))
            else:ans+=sp.integrate(w*t,(t,a,m))+sp.integrate(w*m,(t,m,b))
        return sp.simplify(ans)
    for m in (sp.Rational(0),sp.Rational(3,4),sp.Rational(1),lo):
        assert val(m)==m*total
    assert (val(sp.Rational(1,2))+val(sp.Rational(3,2)))/2<total
    assert (val(sp.Rational(3,4))+val(sp.Rational(5,4)))/2==total
    # Finite truncated circular cot vs conjugate Poisson on one period.
    vals=[]
    for n in (41,123,369):
        x=np.linspace(-n/2,n/2,120001);dx=x[1]-x[0]
        for L in (1,3,7):
            if 2*L>=n:continue
            K=np.zeros_like(x);z=abs(x)>L;K[z]=(np.pi/n)/np.tan(np.pi*x[z]/n)
            r=np.exp(-L/n);Q=(np.pi/n)*2*r*np.sin(2*np.pi*x/n)/(1+r*r-2*r*np.cos(2*np.pi*x/n))
            val0=np.sum(abs(K-Q))*dx;vals.append(float(val0));assert val0<20
    return {'squared_tent_integral':str(total),'mixed_density_equal_plateau':'3/4,5/4','mixed_density_strict':'1/2,3/2','truncated_kernel_fixtures':len(vals),'max_kernel_l1':max(vals)}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args();d=verify();print(json.dumps(d,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(d,indent=2)+'\n')
