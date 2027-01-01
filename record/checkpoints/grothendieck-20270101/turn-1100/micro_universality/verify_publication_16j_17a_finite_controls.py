"""Finite publication-import checks: detector matching with real simple arrays,
compressed-clock count ceiling/cost. Not a proof of native universality."""
from pathlib import Path
import json, math
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

def c(v,x): return 2*v/(v*v+4*np.pi**2*x*x)
def per(v,x,period):
    z=np.exp(-v/period)
    return (-np.expm1(-2*v/period)/period)/((-np.expm1(-v/period))**2+4*z*np.sin(np.pi*x/period)**2)
def w(t): return 16*np.maximum(0,1-4*np.abs(t-1.5))**2

a=1.; rlow=.15; rhigh=1.9; pad=.82; v=2*a
A=lambda r:(c(v,0.)+c(v,r))/2
rmid=brentq(lambda r:A(r)-(A(rlow)+A(rhigh))/2,rlow,rhigh)
B=lambda r:quad(lambda t:w(t)*(1+np.cos(2*np.pi*r*t))/2,1.25,1.75,epsabs=1e-12,points=[1.5])[0]
limband=(B(rlow)+B(rhigh))/4-B(rmid)/2
assert abs(limband)>.01, limband
out=[]
for N,M in [(8009,8),(18001,12),(30011,16)]:
    L=3; K=max(4,2*int(np.sqrt(N/(2*L*M))/2)); E=2*L*M*K;n=N-E
    u=.331; centers=[]
    for s in range(M):
        gamma=(s+.5)/(2*L*M)
        centers.append(np.mod(np.array([N*h/L+sgn*(N*gamma+u) for h in range(L) for sgn in [-1,1]]),N))
    centers=np.array(centers)
    jitter=np.tile(np.linspace(-.0001,.0001,K//2),2)
    signs=np.repeat([-1.,1.],K//2)
    def spectra(rad):
        return np.mod(centers[:,:,None]+(np.asarray(rad)[:,None,None]*signs[None,None,:]/2+jitter[None,None,:]),N).reshape(-1)
    minus_types=[pad]*(M//2)+[rmid]*(M//2)
    plus_types=lambda r:[r]*(M//2)+[rlow]*(M//4)+[rhigh]*(M//4)
    zm=spectra(minus_types)
    def det_addition(z):
        # Cross with bulk regular n-grid (dense n-by-E array not needed).
        cross=2*per(v,z,N/n).sum()/N
        own=per(v,z[:,None]-z,N).sum()/N
        return cross+own
    dm=det_addition(zm)
    f=lambda r:det_addition(spectra(plus_types(r)))-dm
    rp=brentq(f,pad*.7,pad*1.3,xtol=1e-11)
    zp=spectra(plus_types(rp))
    err=abs(det_addition(zp)-dm)
    assert err<1e-10
    # Both beam arrays have zero protected complex p_m and common determinant.
    errprefix=max(abs(np.exp(2j*np.pi*m*z/N).sum()) for z in [zp,zm] for m in range(1,L))
    errdet=abs(np.exp(2j*np.pi*zp.sum()/N)-np.exp(2j*np.pi*zm.sum()/N))
    assert errprefix<1e-10 and errdet<1e-10
    bulk=N*np.arange(n)/n
    mingap=min(np.min(np.diff(np.r_[np.sort(np.r_[bulk,z]),N+np.sort(np.r_[bulk,z])[0]])) for z in [zp,zm])
    assert mingap>0
    assert 2*n>1.75*N
    # In this band the common regular bulk traces vanish exactly.
    def band(z):
        total=0.; mm=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
        mm=mm[mm%L==0]
        for chunk in np.array_split(mm,max(1,len(mm)//128)):
            val=np.exp(2j*np.pi*chunk[:,None]*z[None,:]/N).sum(1)
            total+=(w(chunk/N)*abs(val)**2).sum()/N**2
        return total
    delta=band(zp)-band(zm)
    assert delta*limband>0 and abs(delta)>.001
    out.append(dict(N=N,M=M,K=K,padding_delta=rp-pad,finite_detector_error=err,short_trace_error=float(errprefix),determinant_error=float(errdet),min_gap=float(mingap),band_difference=float(delta)))
# 17a ceiling scaling and one-width energy-cost controls on explicit clocks.
ceils=[]
for N in [1001,5001,10001,20001]:
    k=int(np.sqrt(N/np.log(N+2))); a=1.
    old=np.arange(k,dtype=float); new=(k-1)/2+np.linspace(-.1,.1,k)
    M=math.ceil(20*N)
    H=0.
    for chunk in np.array_split(np.arange(1,M+1),max(1,M//512)):
        d=(np.exp(2j*np.pi*chunk[:,None]*new/N)-np.exp(2j*np.pi*chunk[:,None]*old/N)).sum(1)
        H+=(np.exp(-a*chunk/N)*abs(d)**2/chunk).sum()/N
    assert H<10
    max_log=k*k*np.log(2+k)/N; assert max_log<2
    ceils.append(dict(N=N,k=k,max_count_log_normalized=max_log,Abel_difference_truncated=H,scaled_cubic_lower=k**3/N/(np.sqrt(N)/np.log(N+2)**1.5)))
result=dict(status='PASS',scope='finite real arrays, exact-prefix residual and detector numerical equality, not analytic or native results',limiting_cloud_band_difference=limband,detector_cases=out,ceiling_cases=ceils)
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(result)
