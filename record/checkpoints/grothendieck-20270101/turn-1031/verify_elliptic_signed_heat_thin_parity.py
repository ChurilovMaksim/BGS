#!/usr/bin/env python3
"""Finite arithmetic and scalar quadrature controls of explicit nonnative model."""
if not __debug__: raise SystemExit('Refuse optimized run')
import json, math
import numpy as np
EPS=.18; GAM=2*np.sqrt(2)

def bp(u): return EPS*(np.cos(2*np.pi*u)+np.cos(4*np.pi*u))
def b(u): return EPS*(np.sin(2*np.pi*u)/(2*np.pi)+np.sin(4*np.pi*u)/(4*np.pi))

orbit_counts=[]
for N in (3,5,7,9):
    seen=set(); fixed=0; total=0
    for w in np.ndindex(N,N,N,N):
        if w in seen: continue
        O={tuple((a+s)%N for a in w) for s in range(N)}
        seen|=O; total+=1
        v=w[2:]+w[:2]
        if v in O:
            fixed+=1;assert w[:2]==w[2:]
    assert total==N**3 and fixed==N
    orbit_counts.append({'N':N,'orbit_count':total,'swap_fixed_orbits':fixed})

u=np.arange(16384)/16384
first=abs(np.mean(np.exp(-2j*np.pi*u+0.5j*bp(u)))); second=abs(np.mean(np.exp(-4j*np.pi*u+1j*bp(u))))
assert first>0.02 and second>0.05
x=np.linspace(-1,1,4097);f=(1-x*x)**2;der=-4*x*(1-x*x)
# closed polynomial quadrature approximation, compact bump with zero endpoint value/derivative
norm=np.trapezoid(f*f,x); kin=np.trapezoid(der*der,x)/norm
checks=[]
for N in (41,101,401,1681):
    max_fourier=0.; zeros=0; max_N_rayleigh=0.; max_d=0
    for d in range(1,N):
        s=d/N
        vals=np.exp(1j*GAM*N*(b(u+s)-b(u))); a=np.max(np.abs(np.fft.fft(vals))/len(vals))
        if a>max_fourier:max_fourier=float(a);max_d=d
        def F(z): return 2*np.pi*(2*s-1)-bp(z+s)+bp(z)
        if F(0)>0 and F(.5)<0:
            lo,hi=0.,.5
            for _ in range(45):
                mid=(lo+hi)/2
                if F(mid)>0:lo=mid
                else:hi=mid
            z0=(lo+hi)/2; assert abs(F(z0))<1e-10
            rayleigh=kin/N+np.trapezoid(f*f*F(z0+x/np.sqrt(N))**2,x)/norm
            max_N_rayleigh=max(max_N_rayleigh,N*rayleigh);zeros+=1
    assert max_fourier<.99999
    assert max_N_rayleigh<50
    checks.append({'N':N,'max_nonzero_d_sampled_overlap':max_fourier,'d_at_max':max_d,'trial_zero_sectors':zeros,'max_N_trial_quotient_quadrature':max_N_rayleigh})
print(json.dumps({'epsilon':EPS,'gamma':GAM,'first_anchor_trace_modulus_Riemann':first,'squared_anchor_trace_modulus_Riemann':second,'orbit_controls':orbit_counts,'thin_angle_and_heat_trial_quadrature':checks,'scope':'Finite scalar sampled quadrature (not certified all Fourier coefficients), exact finite label enumeration; analytic theorem in companion. Nonnative.'},indent=2,sort_keys=True))
