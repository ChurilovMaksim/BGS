#!/usr/bin/env python3
"""Independent end-to-end fixed-stage pullback for tagged point/field realization, including vanishing width."""
import math, os, numpy as np, json
from collections import Counter
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('joint field control failed')
C=Counter();rng=np.random.default_rng(4137771); errs={}
# A smooth *physical* density and a shape depending on the macro variable reconstruct the actual finite Cauchy field.
# Base spectrum switches between simple period-one and twofold period-two lattice at a common integer boundary.
for n in (1024,4096,8192):
 for c in (.24,.56):
    j=np.arange(n);b=j.astype(float)/n; left=j<n//2
    b[~left]=2*(j[~left]//2)/n + ((j[~left]%2)*2-1)/(n**2)
    a=b.copy()
    for _ in range(12):a-=(a+c*np.sin(2*np.pi*a)/(2*np.pi)-b)/(1+c*np.cos(2*np.pi*a))
    check(max(abs(a+c*np.sin(2*np.pi*a)/(2*np.pi)-b))<2e-15 and len(set(a))==n)
    zeta=np.exp(2j*np.pi*a);largest=0
    for A in np.linspace(.035,.965,42):
        B=A+c*np.sin(2*np.pi*A)/(2*np.pi)
        if min(abs(B-.5),B,1-B)<.025:continue
        d=-np.pi*c*np.sin(2*np.pi*A);g=1+c*np.cos(2*np.pi*A)
        per=1 if B<.5 else 2
        for w in (-.43+.4j,.37+.7j,.13+1.4j):
            z=np.exp(2j*np.pi*(A+w/n));actual=1j*np.pi*np.mean((zeta+z)/(zeta-z))
            predicted=d+g*np.pi/np.tan(np.pi*(-n*B-g*w)/per)
            largest=max(largest,abs(actual-predicted));check(abs(actual-predicted)<35/n)
            C['direct_entire_finite_herglotz_field_at_joint_tag_and_shape']+=1
        # Six nearest unfolded roots vs local dilation and common phase: same tag and same spectrum as field.
        neighbor=np.sort(n*((a-A+.5)%1-.5));k=np.searchsorted(neighbor,0);got=neighbor[k-3:k+3]
        grid=n*B;delta=(np.arange(math.floor(grid)-12,math.ceil(grid)+12)-grid) if per==1 else np.repeat(2*np.arange(math.floor(grid/2)-8,math.ceil(grid/2)+8)-grid,2)
        kk=np.searchsorted(delta,0);expected=delta[kk-3:kk+3]/g
        # A near-zero split can swap its own grid neighbor at finite N; do not silently infer continuity at a pole.
        if np.min(abs(delta))>.005:
            check(max(abs(got-expected)) < (np.pi*c*(max(abs(delta[kk-3:kk+3]))+1)**2/(1-c)**3+2/(1-c))/n)
            C['simultaneous_native_curve_zero_configurations']+=1
    errs[f'{n}:{c}']=round(float(largest),8)
# Limit at zero intensity under a true pole gap, and explicit adverse singular pole at zero if no gap.
for r in (1e-2,1e-3,1e-4):
 for phase in (.18,.44,.69):
  for w in (.1+.3j,-.4+.8j,.5+1.2j):
   v=r*np.pi/np.tan(np.pi*(phase-r*w));check(abs(v)<8*r)
   bad=r*np.pi/np.tan(np.pi*r*(.31-w));check(abs(bad-1/(.31-w))<.001)
   C['zero_width_gap_and_moving_pole_negative_control']+=1
# Exact integral carrier support of nonconstant positive base densities and nonlinear normalized discs.
Q=2048;t=2*np.pi*np.arange(Q)/Q
for K in (31,59,103):
 f=1+.2*np.cos(3*t)+.07*np.cos(5*t);H=1j*np.pi*(1+.2*np.exp(3j*t)+.07*np.exp(5j*t))
 beta=(1+np.cos(8*t))/2;D=.2*np.exp(1j*K*t)-.1j*np.exp(2j*K*t)
 Z=H+f*(beta*D+(1-beta)*(-.13j*np.exp(3j*K*t)))
 zh=np.fft.fft(Z)/Q;gh=np.fft.fft(np.imag(Z)/np.pi)/Q
 check(np.min(np.imag(Z))>0 and max(abs(zh[Q//2+1:]))<1e-11)
 for m in range(1,13):
    check(abs(gh[m]-np.fft.fft(f)[m]/Q)<1e-12)
    C['positive_analytic_density_low_modes']+=1
 check(max(abs(zh[1:Q//2]-2j*np.pi*gh[1:Q//2]))<1e-12)
print(json.dumps(dict(**C,maximum_joint_field_errors=errs,status='PASS'),sort_keys=True,indent=2))
