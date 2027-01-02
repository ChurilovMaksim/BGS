"""Finite spectral, noncommuting-P and sign controls; no native limit assumption."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np, json
from itertools import product
rng=np.random.default_rng(744841)
nchecks=badchecks=0;worst=0
for N,a,omega in product([3,5,11],[.15,.42],[.75,2.1]):
    ang=np.sort(rng.uniform(-np.pi,np.pi,N));U=np.exp(1j*ang)
    Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));O=np.linalg.qr(Z)[0];r=(N+1)//2
    P=O[:,:r]@O[:,:r].conj().T; approx=P@P
    angles=2*np.pi*np.arange(1024)/1024
    ds=np.arange(-7,8);qs=np.arange(1,151)
    # A real but non-even profile, emphasize conjugation/signs; finite Fourier polynomial.
    beta=(1j)**ds*np.exp(-abs(ds)*a)/(1+abs(ds));beta[ds==0]=5.
    ps=(U[:,None]**ds[None,:])@np.diag(beta*np.exp(-1j*ds*omega))@np.exp(-1j*ds[:,None]*angles)
    rd=abs(P)**2@ps/(a*a); diag=rd-1
    x=N*(ang[:,None]-angles)/(2*np.pi)
    kot=np.pi/N/np.tan(np.pi*(1j-x)/N)
    f=np.sum(diag*kot,axis=0)
    h=f+1j*np.pi*np.mean(diag,axis=0)
    h_exp=np.zeros(len(angles),complex);coeffs=np.zeros_like(h_exp)
    for q in qs:
        t= -2j*np.pi*np.exp(-2*np.pi*q/N)
        coeffs[q%1024]-=t*np.mean(U**(-q))
        for d,bt in zip(ds,beta):
            A=np.mean((U**(-q))*(abs(P)**2@(U**d)))
            coeffs[(q-d)%1024]+=t*bt*np.exp(-1j*d*omega)*A/a**2
    expl=np.fft.ifft(coeffs)*len(angles)
    e=np.max(abs(expl-h));worst=max(worst,float(e));assert e<5e-11
    bad=coeffs.copy();bad[1:512]=0
    hp=h-np.fft.ifft(bad)*1024
    hilbi=np.fft.ifft(np.fft.fft(np.imag(hp))*(-1j*np.sign(np.fft.fftfreq(1024)))).real
    assert np.max(abs(np.real(hp)+hilbi))<6e-11
    assert abs(coeffs[0])>1e-10
    nchecks+=N*len(angles);badchecks+=len(ds)*len(qs)
print(json.dumps({"direct_cot_entries":nchecks,"spectral_clock_terms":badchecks,"max_direct_error":worst,"cases":12}))
