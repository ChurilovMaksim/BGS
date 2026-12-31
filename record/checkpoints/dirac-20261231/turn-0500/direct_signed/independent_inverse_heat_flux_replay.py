#!/usr/bin/env python3
"""Independent finite inverse-heat root-flux and normalization checks, no unheated limit assertion."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import pi
import json
import mpmath as mp
import numpy as np


def run():
    errs=0.; cases=flux=regular=0;worst=1e20;neg=0
    for n in range(2,10):
        data=[np.array([.037*j*j+.111*(j%3) for j in range(n)]),np.array([.16*j+(-1)**j*.11 for j in range(n)]),np.array([.42*j+.07*np.sin(2.117*j) for j in range(n)])]
        for ang in data:
            # monic characteristic rather than the authors' direct elementary-symmetric calculation
            z=np.exp(1j*ang);a=np.poly(z).astype(complex);a/=a[-1]
            j=np.arange(n,-1,-1); c=2*pi*pi*j*(n-j)/(n*n);mold=0; Lold=0.;sold=0.
            for s in [.017,.043,.115,.237,.443,.733,1.103]:
                b=a*np.exp(c*s); w=np.roots(b);rad=np.abs(w);m=int(sum(rad<1-2e-6));outer=w[rad>1+2e-6]
                assert len(outer)==m;L=float(sum(np.log(abs(x)) for x in outer))
                assert m>=mold and L>=Lold-2e-6; assert L*L-Lold*Lold+3e-5>=4*pi*pi*(s-sold)*(mold/n)**2
                cases+=1;mold,Lold,sold=m,L,s
                if m==0:continue
                if min((abs(x-y) for i,x in enumerate(w) for y in w[:i]),default=1.)<2e-3:continue
                dl=float(sum(np.real(-np.polyval(c*b,x)/(np.polyval(np.polyder(b),x)*x)) for x in outer))
                rhs=4*pi*pi*(m/n)**2;val=2*L*dl-rhs;assert val>=-2e-4;worst=min(worst,val);regular+=1
                if dl>1e-5:neg+=1
                # independently compare derivative via conjugate imaginary heights and cotangent pair forces
                upper=sorted([x for x in w if abs(x)<1-2e-6],key=lambda x: (x.real,x.imag)); T=sum(-n*np.log(abs(x))/(2*pi) for x in upper)
                dl2=0.
                for x in upper:
                    for y in w:
                        if abs(y)<1-2e-6:continue
                        # cot(pi(zx-zy)/n)=i*(x/y+1)/(x/y-1) exactly
                        dl2+=(-pi/n*1j*(x/y+1)/(x/y-1)).imag
                errs=max(errs,abs(2*pi/n*dl2-dl),abs(2*pi/n*T-L));flux+=1
                assert abs(2*pi/n*dl2-dl)<3e-4
    assert neg and worst>=-2e-4
    mp.mp.dps=80
    sharp=[]
    for t in (8,16,24,32):
        s=mp.mpf(10)**(-t);val=mp.acosh(mp.exp(mp.pi**2*s/2))**2/(mp.pi**2*s)
        assert 1<val<1+2*mp.pi**2*s;sharp.append(float(val-1))
    return dict(degree_2_to_9_cumulative_flux_and_monotonicity=cases,regular_time_differential_flux=regular,independent_cot_derivative_matches=flux,max_derivative_and_jensen_consistency_error=errs,wrong_sign_derivative_would_fail=neg,sharp_N2_ratio_excesses=sharp)


if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
