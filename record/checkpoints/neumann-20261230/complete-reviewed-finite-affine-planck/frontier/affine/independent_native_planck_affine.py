#!/usr/bin/env python3
"""Independent odd-tower Weyl Parseval/coset/geometric checks; no full native diagonalization."""
from fractions import Fraction as F
import numpy as np
from collections import Counter
import math,json
C=Counter();details={}
def req(v,t):
    if not v:raise ArithmeticError(t)
    C[t]+=1
def exp_up(x,L=24):
    vals=[F(1)]
    for j in range(1,L+1):vals.append(vals[-1]*x/j)
    return sum(vals)+vals[-1]*x/(L+1)/(1-x/(L+2))
h=1-F(5,164)**2/6
for n in range(1,26):
    N=41**n; T=5*N//41
    x=2*F(1151,1000)*N*T/F(10**80)
    if n<=24:
        req(x<F(1,1000),'exact_early_action');D=F(459,50)
    else:
        req(x<F(1224,1000),'exact_last_action');D=F(8901,1000)
    u=(F(41,5)+exp_up(x)*(D-F(41,5)))/h**2
    req(u<(F(92,10) if n<=24 else F(107,10)),'native_final_bounds')
    if n in [24,25]:details[str(n)]={'bare_bound':float(D),'action':float(x),'majorant':float(u)}
for N in (41,41**2):
    ix=np.arange(N);c=(ix+N//2)%N-N//2
    g=sum(np.exp(-math.pi/N*(c+k*N)**2) for k in range(-2,3));g/=np.linalg.norm(g)
    q=np.stack([abs(np.fft.fft(g*np.roll(g,-j)))**2 for j in ix])
    b=np.fft.ifft2(np.fft.fft2(q)**2).real/N
    req(abs(q.sum()-N)<1.e-8 and abs(b.sum()-N)<1.e-8,'physical_seed_normalizations')
    # Symplectic Fourier = sign/transpose of ordinary normalized 2D transform.
    # This radial centered window is symmetric separately under reflections.
    f=np.fft.fft2(b).T/N
    req(np.max(abs(f-q*q))<2.e-12,'two_shore_symplectic_Fourier')
    T=5*N//41
    layer=1+np.zeros((N,N),dtype=np.int16)
    if N>41:layer[::41,::41]=41
    layer[0,0]=0
    d=float(b[0,0]+(b*layer).sum()/T)
    req(0<=d<(9 if N==41 else 9.18),'bare_zero_atom_layer')
    if N==41:
        i,j=np.meshgrid(ix,ix,indexing='ij')
        for s in ix:
            lab=(j-s*i)%N
            sums=np.bincount(lab.ravel(),b.ravel(),minlength=N)
            for x1 in ix:req(sums[x1]<=sums[0]+1.e-12,'affine_coset_real_Weyl')
        tot=0
        S=np.array([[3,4],[2,3]],dtype=int);Sm=np.eye(2,dtype=int)
        for k in range(T):
            mask=((Sm[0,0]-1)*i+Sm[0,1]*j)%N==0;mask&=(Sm[1,0]*i+(Sm[1,1]-1)*j)%N==0
            v=float(b[mask].sum())
            tot+=v*(1 if k==0 else 2*(1-k/T))/T;Sm=Sm@S%N
        req(abs(tot-d)<2.e-12,'true_bare_Fejer_to_orbit_atom')
    details['bare_'+str(N)]=d
print(json.dumps({'scope':'exact final constants plus direct finite two-shore Gaussian FFT, all affine line cosets at 41; not a native tower simulation','total':sum(C.values()),'checks':dict(C),'details':details},sort_keys=True))
