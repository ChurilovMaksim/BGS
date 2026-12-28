"""Finite exact algebra and numerical sanity checks for TRACE-1584--1590."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,json
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad

def verify():
    # Green kernel Poisson-log identity, independently integrated in angle.
    greens=[]
    for a in (.2,1.3,4):
        for z in (.3+.4j,.8+0j,2.7-1.1j):
            f=lambda t:np.log(abs(1j*a*np.tan(t)-z))/np.pi
            val,e=quad(f,-np.pi/2,np.pi/2,epsabs=1e-10)
            target=np.log(abs(a+z));assert abs(val-target)<2e-8
            greens.append(float(abs(val-target)))
    # Exact finite weighted comparisons and a forbidden atom above density 1:
    for m in (F(1,3),F(2,3),F(1),F(3,2),F(9)):
        assert (m-1)**2/m==m+1/m-2
    for m in (0.5,2.,4.):
        # Large Green peak at its own source, while at 1 it stays bounded.
        z=m+1e-12j;assert np.log(abs((z+m)/(z-m)))>np.log(abs((z+1)/(z-1)))+20
    # True once-counted dense assignment vs two one-charge products.
    rng=np.random.default_rng(20261227)
    errors=[]
    for n in (3,5,7):
        a=.03*(rng.standard_normal(n)+1j*rng.standard_normal(n))
        H=np.prod(1+a);allp=np.prod(1+2*a.real);total=0j
        for xs in product((0,1,-1),repeat=n):
            if 1 in xs and -1 in xs:continue
            val=1+0j
            for i,x in enumerate(xs):val*=a[i] if x==1 else a[i].conjugate() if x==-1 else 1
            total+=val
        assert abs(total-(H+H.conjugate()-1))<2e-13
        dia=np.prod(1+abs(a)**2/(1+2*a.real))
        rel=dia*(1-abs(1-1/H)**2);assert abs(total/allp-rel)<2e-13
        errors.append(float(abs(total/allp-rel)))
    # Exact Cauchy transform for a finite nonnative equal-tooth atom measure:
    x=np.arange(1024)/1024
    for d in (1,7,23):
        r=.8;h=np.mean([(1+r*np.exp(2j*np.pi*x-2j*np.pi*j/d))/(1-r*np.exp(2j*np.pi*x-2j*np.pi*j/d)) for j in range(d)],axis=0)
        ref=(1+(r*np.exp(2j*np.pi*x))**d)/(1-(r*np.exp(2j*np.pi*x))**d)
        assert np.max(abs(h-ref))<1e-12
    # Two independent thermal scaling integrals (n=1,2), not native evidence.
    a=.2;cc=[]
    for S in (1e3,1e5):
        val=quad(lambda y:np.exp(-S*(y*y+y**4)),-a,a,epsabs=1e-12)[0]
        assert abs(val*np.sqrt(S)/np.sqrt(np.pi)-1)<.01
        cc.append(float(val*np.sqrt(S)))
    return dict(poisson_log_cases=len(greens),max_poisson_log_error=max(greens),finite_reciprocal_cases=5,forbidden_atom_fixtures=3,once_counted_dense_configurations=3**3+3**5+3**7,max_dense_algebra_error=max(errors),tooth_fixtures=3,thermal_scaled_integrals=cc)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--output");a=p.parse_args()
    d=verify();print(json.dumps(d,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(d,indent=2)+"\n")

