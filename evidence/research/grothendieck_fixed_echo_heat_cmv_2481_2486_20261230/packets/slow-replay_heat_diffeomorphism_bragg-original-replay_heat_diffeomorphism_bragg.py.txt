#!/usr/bin/env python3
"""Finite high-precision pair dissipativity and clock heat Bragg diagnostic replay.
No native asymptotic inference or simulated many-body dynamics."""
import numpy as np, mpmath as mp, json
rng=np.random.default_rng(20261230);mp.mp.dps=70

def pair_checks():
    ncases=0;worst=mp.mpf('-inf');ratio=mp.mpf('0')
    for N in [11,101,1001]:
        for delta0 in [1e-2,1e-4,1e-7]:
            delta=mp.mpf(str(delta0));freq=7
            def phi(x):return x+delta*N/(2*mp.pi*freq)*mp.sin(2*mp.pi*freq*x/N)
            def dphi(x):return 1+delta*mp.cos(2*mp.pi*freq*x/N)
            def k(r):return mp.pi/N*mp.cot(mp.pi*r/N)
            for i in range(90):
                b=mp.mpf(str(rng.random()))*N
                if i%3==0: r=N*mp.mpf(10)**(-int(rng.integers(1,35)))
                elif i%3==1:r=N-N*mp.mpf(10)**(-int(rng.integers(1,35)))
                else:r=N*mp.mpf(str(rng.uniform(.001,.999)))
                tt=phi(b+r)-phi(b);d=min(tt,N-tt);p=(dphi(b+r)+dphi(b))/2
                # Either near-transformed-gap perturbations or globally different gaps.
                if i%4==0:s=tt+delta*d*mp.mpf(str(rng.uniform(-2,2)))
                elif i%4==1:s=N*mp.mpf(10)**(-int(rng.integers(1,35)))
                elif i%4==2:s=N-N*mp.mpf(10)**(-int(rng.integers(1,35)))
                else:s=N*mp.mpf(str(rng.uniform(.001,.999)))
                a=s-tt
                distortion=abs(k(tt)-p*k(r))*d/delta
                assert distortion<10
                ratio=max(ratio,distortion)
                physical=a*(k(s)-k(tt));pred=-abs(a)**2/(d*(d+abs(a)))
                assert physical-pred <= mp.mpf('1e-22')*max(1,abs(physical))
                combined=a*(k(s)-p*k(r));scaled=combined/delta**2
                assert scaled<50
                worst=max(worst,scaled);ncases+=1
    return {'high_precision_cases':ncases,'max_distortion_scaled':float(ratio),'max_absorbed_pair_upper_scaled':float(worst)}

def coeff(r,s,d):
    # stable closed form exponential integral times radial heat weight
    a=-2*np.pi**2*s*r*r
    den=2j*np.pi*d-4*np.pi**2*s*r
    if abs(den)<1e-15:return 1+0j
    return (np.exp(a+.5*den)-np.exp(a-.5*den))/den

def clock_checks():
    rep=[]
    for s in [.03,.2,1.,5.,20.]:
        R=max(7,int(np.ceil(np.sqrt(65/(2*np.pi**2*s)))+4));rs=np.arange(-R,R+1)
        amp=np.real(np.array([coeff(r,s,0.) for r in rs]));a1=amp[R+1]
        exact=(1-np.exp(-4*np.pi**2*s))/(4*np.pi**2*s)
        assert abs(a1-exact)<1e-12
        # compare finite centered Fourier clock to the limiting coefficients
        errs=[]
        for N in [101,401,1601]:
            L=(N-1)//2;v=np.arange(-L,L+1)/N
            finite=np.mean(np.exp(-2*np.pi**2*s*(rs[:,None]**2+2*rs[:,None]*v[None,:])),axis=1)
            errs.append(float(np.max(abs(finite-amp))))
        assert errs[-1]<errs[0] and errs[-1]<.002
        persistent=float(np.sum(amp**2)-1)
        # Root-averaged exchange term at integer separation n: select r+r'=0.
        for n in [10,100,1000,10000]:
            cross=sum(coeff(r,s,n)*coeff(-r,s,-n) for r in rs)
            root_pair=1+persistent-float(np.real(cross))
            if abs(cross)<.25*persistent:break
        assert root_pair>1+.5*persistent and abs(np.imag(cross))<1e-10
        rep.append({'s':s,'r_cut':R,'first_Bragg':float(a1),'persistent_pair_excess':persistent,'integer_separation':n,'root_pair_intensity':root_pair,'finite_diagonal_max_errors':errs})
    return rep
print(json.dumps({'scope':'finite high-precision cotangent pair bounds and explicit clock limit kernel; not native heated Sine proof','pair':pair_checks(),'clock':clock_checks()},indent=2))
