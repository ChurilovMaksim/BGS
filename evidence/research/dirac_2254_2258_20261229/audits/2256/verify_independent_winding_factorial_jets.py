"""Finite ordinary Weyl phases, formal parity and sharp-radius coefficient controls.
Gaussian profile used in the numerical factorial control is Schwartz; the
analytic admissible compact-Fourier-profile argument is separately audited.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as F
from math import factorial, pi
from random import Random
import json
from pathlib import Path
import sys
import numpy as np


def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b):return (a[0]+b[0],a[1]+b[1])
zero=(F(0),F(0));one=(F(1),F(0));ipow=[one,(F(0),F(1)),(-F(1),F(0)),(F(0),-F(1))]
def sigma(k,u):return u[0]*k[1]-k[0]*u[1]


def ordinary_weyl_controls(rng):
    controls=0;aliases=0;covar=0;maxerr=0.
    for n in (3,5,7,9,13,21,35,41):
        j=np.arange(n);inv8=pow(8,-1,n)
        M=np.exp(-2j*pi*(inv8*(3*j[:,None]**2-2*j[:,None]*j[None,:]+3*j[None,:]**2)%n)/n)/sqrt(n)
        def W(k):
            a,b=k;out=np.zeros((n,n),complex);out[j,(j+b)%n]=np.exp(2j*pi*a*(j+b/2)/n);return out
        for k in [(0,1),(1,0),(1,1)]+[(rng.randrange(-2*n,2*n),rng.randrange(-2*n,2*n)) for _ in range(25)]:
            v=(3*k[0]+2*k[1],4*k[0]+3*k[1]);ell=(k[0]-v[0],k[1]-v[1]);nu=k[1]**2-2*k[0]**2
            err=np.max(np.abs(W(ell)@W(v)-np.exp(2j*pi*nu/n)*W(k)))
            assert err<2e-10 and sigma(k,v)==2*nu and all(x%2==0 for x in ell)
            if k!=(0,0):assert nu!=0
            maxerr=max(maxerr,float(err));controls+=1;aliases+=max(map(abs,k+v+ell))>n
            err2=np.max(np.abs(M@W(k)@M.conj().T-W(v)))
            assert err2<2e-10,(n,k,err2)
            covar+=1
    return {'ordinary_weyl_winding_phase_controls':controls,'alias_winding_controls':aliases,'ordinary_metaplectic_forward_covariance_controls':covar,'max_winding_phase_error':maxerr}


def star(a,b,K):
    out=defaultdict(lambda:zero)
    for (p,k),ak in a.items():
        for (q,l),bl in b.items():
            if p+q>K:continue
            v=(k[0]+l[0],k[1]+l[1]);s=sigma(k,l);c=mul(ak,bl)
            for z in range(K-p-q+1):
                f=F(s**z,factorial(z));zz=(p+q+z,v)
                out[zz]=add(out[zz],mul(c,(ipow[z%4][0]*f,ipow[z%4][1]*f)))
    return {i:c for i,c in out.items() if c!=zero}


def formal_parity():
    H={(0,(0,0)):(F(1,7),F(0)),(0,(1,0)):(F(2,7),F(1,5)),(0,(-1,0)):(F(2,7),-F(1,5)),(0,(0,1)):(F(1,3),-F(1,4)),(0,(0,-1)):(F(1,3),F(1,4)),(2,(1,1)):(F(1,2),F(1,9)),(2,(-1,-1)):(F(1,2),-F(1,9))}
    p={(0,(0,0)):one};checks=0
    for _ in range(5):
        p=star(p,H,6)
        assert all(deg%2==0 for deg,k in p)
        # Formal involution: repeated star product of real H is real.
        assert all(p.get((deg,(-k[0],-k[1])),zero)==(c[0],-c[1]) for (deg,k),c in p.items())
        checks+=len(p)
    return {'formal_even_real_star_power_coefficients':checks}


def canonical_sharp_controls():
    def deriv(h,d):
        a=h//2;b=h-a
        t=np.arange(1,2*h)/h;w=16*np.maximum(1-4*np.abs(t-1.5),0)**2
        return np.sum(-2*a*b/h**2*2*pi*t*w*np.sin(2*pi*t*d))
    d=.2
    tlarge=np.linspace(1.25,1.75,100001);w=16*np.maximum(1-4*np.abs(tlarge-1.5),0)**2
    want=np.trapezoid(-pi*tlarge*w*np.sin(2*pi*tlarge*d),tlarge)
    assert abs(want)>1
    count=0;errs=[]
    for h in (31,101,301,1001,3001,10001):
        got=deriv(h,d)/h;err=abs(got-want);errs.append(float(err))
        assert err<10/h
        # Phase shift t/H (t=0.25), integrate derivative along the interval.
        u=np.linspace(d,d+.25/h,17);difference=np.trapezoid(np.array([deriv(h,x) for x in u]),u)
        assert abs(difference-.25*want)<20/h
        count+=1
    return {'canonical_cluster_derivative_and_shift_controls':count,'limiting_derivative':float(want),'max_error':max(errs)}


def factorial_sharp_controls():
    # On a single large macrocell, use b(y)=.1 exp(-y²) to check analytic
    # ordered distinct-label derivative via exact finite multiplicity combinatorics.
    y=np.linspace(-15,15,10001);d=.8
    u=.1*np.exp(-y*y);v=.1*np.exp(-(y-d)**2);vp=2*(y-d)*v
    count=0
    for r in (2,3,4,5):
        want=np.trapezoid(r*((u+v)/2)**(r-1)*vp/2,y)
        assert abs(want)>1e-8
        for h in (31,101,301,1001,3001):
            a=h//2;b=h-a
            total=np.zeros_like(y)
            # falling factorial ordered choices from the two groups.
            for q in range(r+1):
                if q==0:continue
                coeff=factorial(r)//(factorial(q)*factorial(r-q))*prod(range(a-(r-q)+1,a+1))*prod(range(b-q+1,b+1))
                total+=coeff*u**(r-q)*q*v**(q-1)*vp/h**r
            got=np.trapezoid(total,y)
            assert abs(got-want)<(12*r*r/h)*abs(want)
            count+=1
    return {'distinct_label_factorial_derivative_controls':count}


def sqrt(x):return x**.5
def prod(x):
    d=1
    for v in x:d*=v
    return d

def main():
    result={'winding':ordinary_weyl_controls(Random(20261229)),'parity':formal_parity(),'canonical':canonical_sharp_controls(),'factorial':factorial_sharp_controls(),'status':'PASS (finite controls only)'}
    data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
