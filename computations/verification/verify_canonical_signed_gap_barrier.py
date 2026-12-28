#!/usr/bin/env python3
"""Full gap kernel, signed masses, sharpness and Lipschitz covers. A finite test, not the physical limit."""
import sys
if not __debug__ or sys.flags.optimize:raise RuntimeError('Unoptimized Python is required.')
from collections import Counter,defaultdict
from pathlib import Path
import math,cmath,hashlib,itertools,json,random
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
C=Counter();rg=random.Random(222631);HSH='fc02557f7b4cf49afd5ed78175214daa73f12c45c83aaa564f16726fd76f4d56'
def ck(x,s):
    if not x:raise ArithmeticError(s)
    C[s]+=1
name='native_canonical_signed_gap_mass_and_short_clock_majorant_barrier.md';d=Path(__file__).resolve().parent
for f in (d/name,d.parent.parent/'mathematics'/'fixed-map'/name):
    if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()!=HSH:raise ValueError('Frozen theorem source mismatch')
def v(t):return 16*np.maximum(0,1-4*np.abs(t))**2
def H(t):return v(t)/2+(v(t-3)+v(t+3))/4
def phi(x):
    y=np.asarray(x,float)*np.pi/2;z=np.where(abs(y)>.002,y,1);out=16*(z-np.sin(z))/z**3
    return np.where(abs(y)>.002,out,16*(1/6-y*y/120+y**4/5040))
def gn(x,n):
    x=np.asarray(x);a=np.arange(5*n//4-2,7*n//4+3);coef=v(a/n-1.5)
    return sum(c*np.cos(2*np.pi*k*x/n) for k,c in zip(a,coef) if c)/n
for t in np.linspace(-29,29,53):
    g=quad(lambda u:float(v(u))*math.cos(2*math.pi*t*u),-.25,.25,points=[0],epsabs=1e-13)[0]
    ck(abs(g-float(phi(t)))<1e-12 and phi(t)>0,'actual_quadratic_window_Fourier_transform_and_positivity')
for n in (7,8,15,16,41,82,91):
    kk=np.arange(-1200,1201);s=(-1.)**((3*n*kk)%2)
    for t in (0.,.21,-.37,.77,2.4,-3.15,.499*n):
        dx=gn(t,n);fold=np.sum(s*phi(t+kk*n))*math.cos(3*np.pi*t)
        ck(abs(dx-fold)<.02/n**2,'true_shifted_poisson_on_odd_and_even_carriers')
        Hper=np.sum(phi(t+kk*n)*np.cos(3*np.pi*(t+kk*n))**2);j=np.arange(-4*n,4*n+1)
        hphase=np.sum(H(j/n)*np.cos(2*np.pi*j*t/n))/n
        ck(abs(Hper-hphase)<.02/n**2,'square_carrier_alias_H_coefficients')
    if n%2:
        t=.19*n;wrong=np.sum(phi(t+kk*n))*math.cos(3*np.pi*t)
        ck(abs(gn(t,n)-wrong)>1e-4/n**2,'negative_omitting_odd_half_lattice_alias')
R={0:1,7:-.5,-7:-.5};P=defaultdict(float)
for k,x in R.items():
    for j,w in ((-1,.5),(1,.5),(0,1)):P[k+j]+=w*x
A=defaultdict(complex);A[0,0]=-.1;A[7,0]=A[-7,0]=.5
for k,t in P.items():
    A[k,0]+=t/10;A[k+1,0]+=t/(200j);A[k-1,0]-=t/(200j)
    A[k,1]+=t*(-3-4j)/1000;A[k,-1]+=t*(-3+4j)/1000
def actual(n,t):
    v0=np.arange(n);z=np.exp(2j*np.pi*v0/n);M=z[(-pow(8,-1,n)*(3*v0[:,None]**2-2*v0[:,None]*v0+3*v0**2))%n]/math.sqrt(n);K=np.zeros((n,n),complex)
    for (a,b),c in A.items():K[v0,(v0+b)%n]+=c*z[(a*(v0+pow(2,-1,n)*b))%n]
    U=expm(1j*n*t*K)@M;ev=np.linalg.eigvals(U)
    ck(max(abs(abs(ev)-1))<2e-14,'literal_or_stress_actual_spectrum_is_unitary')
    return np.angle(ev)*n/(2*np.pi)%n,U
def data(x,n):
    G=((x[:,None]-x+n/2)%n)-n/2;K=gn(G,n);mask=~np.eye(n,dtype=bool);W=float(gn(0,n))
    P=np.maximum(K[mask],0).sum()/n;M=np.maximum(-K[mask],0).sum()/n
    ms=np.arange(-4*n,4*n+1);p=np.exp(2j*np.pi*ms[:,None]*x/n).sum(axis=1)
    VV=np.sum(v(ms/n-1.5)*abs(p)**2)/n**2;TT=np.sum(H(ms/n)*abs(p)**2)/n**2
    ck(abs(W+P-M-VV)<4e-10,'complete_signed_gap_mass_vs_true_clock_form_factor')
    ck(TT>=8-1e-12,'actual_nonnegative_third_and_short_clock_DC_floor')
    ck(P+5/n>=(TT+VV)/2-W and M+5/n>=(TT-VV)/2,'positive_and_negative_charges_separate_with_alias_margin')
    return VV,TT,W+P+M
details={}
for n,t in ((9,.011),(15,.003),(41,1e-80)):
    x,U=actual(n,t);VV,TT,AA=data(x,n);A0=np.eye(n,dtype=complex);test=0.
    for j in range(1,2*n):
        A0=U@A0;test+=v(j/n-1.5)*abs(np.trace(A0))**2/n**2
    ck(abs(test-VV)<3e-10,'direct_native_unitary_powers_vs_offlabel_gap_sum')
    details[n]={'tested_tau':t,'finite_form_factor':float(VV),'full_variation':float(AA)}
for n in (12,24,64,200):
    x=np.array([2*j+v for j in range(n//2) for v in (0,7/6)])
    VV,TT,AA=data(x,n)
    ck(abs(TT-8)<2e-11 and abs(AA-8)<1e-8,'even_two_rail_sharpness_all_harmonic_cancellations')
    x2=x.copy();x2[1::2]+=1/20
    ck(data(x2,n)[1]>8+1e-3,'negative_wrong_cross_rail_displacement_increases_certificate')
# True circle pointwise minimal Lipschitz majorant: two envelope scans on three lifted copies.
for n in (120,193,241):
    for kind in (0,1,2):
        x=np.sort(np.array([(j+.31*math.sin(11*j))%n for j in range(n)]) if kind==0 else np.array([rg.randrange(16)*n/16+rg.random()*.1 for _ in range(n)]) if kind==1 else np.array([rg.random()*n for _ in range(n)]))
        G=(x[:,None]-x+n/2)%n-n/2;mask=~np.eye(n,dtype=bool);bin1=(x*math.ceil(n/24)/n).astype(int);bin2=np.floor(6*((1.5*x)%1)).astype(int)
        both=(bin1[:,None]==bin1)&(bin2[:,None]==bin2)&mask
        ck(both.sum()>=2*n and np.max(abs(G[both]))<=24.0000001 and np.min(np.cos(3*np.pi*G[both]))>=.5-2e-11,'distinct_physical_labels_in_simultaneous_spatial_and_carrier_bins')
        g=gn(G[mask],n);u=(G[mask]/n)%1;O=np.argsort(u);u=u[O];g=g[O];K=len(g);uu=np.r_[u-1,u,u+1];gg=np.tile(g,3)
        for L in (0.,.05,1.,9.,.1*n):
            f=np.maximum.accumulate(gg+L*uu)-L*uu;b=np.maximum.accumulate((gg-L*uu)[::-1])[::-1]+L*uu
            fp=np.maximum(f,b)[K:2*K];p0=np.max(g-L*np.minimum(u,1-u))
            ck(np.min(fp-g)>-1e-13 and np.max(abs(np.diff(fp))-L*np.diff(u))<3e-13,'minimal_offlabel_Lipschitz_majorant_every_observed_gap')
            ck(p0>=min(gn(G[both],n).flat)-24*L/n-1e-10,'origin_lower_value_inferred_from_actual_distinct_pairs')
            ck(sum(fp)/n>=(2e-4*n/(1+L)-3),'static_one_sided_majorant_cost_with_absolute_finite_margin')
print(json.dumps({'source_sha256':HSH,'checks':dict(sorted(C.items())),'actual_finite_return':details,'scope':'Signed carrier, alias, true native small finite data, even nonnative sharpness; no asymptotic plateau, no estimate of true remaining signed interference.'},sort_keys=True))
