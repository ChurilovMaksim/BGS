#!/usr/bin/env python3
"""Finite controls only. Does not infer asymptotic separation from small samples."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
from scipy.special import i0,roots_laguerre
from scipy.stats import norm
rng=np.random.default_rng(20270101513)
rows=[];capcount=hooks=rotations=gaussj=one=mart=tail=0
for L,n,a,N in [(3,9,1.31,503),(3,9,1.31,1009),(4,12,1.25,1009),(4,12,1.25,3011),(6,15,1.22,3011),(6,15,1.22,6007),(9,18,1.17,6011)]:
    j=np.arange(L,n+1);b=1-1/(1+np.log(n));coeff=(2*b/N)*a**j
    assert sum(coeff)<.5
    u=2*np.pi*(np.arange(N)+.5)/N;th=u.copy()
    for _ in range(12):
        h=th[:,None]*j
        th-=(th+(np.sin(h)*(coeff/j)).sum(1)-u)/(1+(np.cos(h)*coeff).sum(1))
    assert np.min(np.diff(th))>0 and np.max(abs(th+(np.sin(th[:,None]*j)*(coeff/j)).sum(1)-u))<3e-15
    phase=((.317-th.sum()+np.pi)%(2*np.pi)-np.pi)/N
    th+=phase;assert abs(np.exp(1j*th.sum())-np.exp(.317j))<1e-10
    K=math.ceil(math.log(N)/math.log(a));p=np.r_[N,[np.exp(1j*m*th).sum() for m in range(1,K+1)]]
    ind=np.arange(1,K+1);assert np.all(abs(p[1:])<a**ind) and a**(K+1)>N
    capcount+=K
    dep=np.where((ind>=L)&(ind<=n),b*a**ind,0)*np.exp(1j*ind*phase)
    merror=max(abs(p[1:n+1]-dep[:n]));assert merror<8e-10
    # True finite heat: exact Weyl hooks via Newton complete and elementary symmetric functions.
    h=[1+0j];e=[1+0j]
    for k in range(1,n+1):
        h.append(sum(p[i]*h[k-i] for i in range(1,k+1))/k)
        e.append(sum((-1)**(i-1)*p[i]*e[k-i] for i in range(1,k+1))/k)
    errs=[]
    for k in range(L,n+1):
        H=np.array([sum((-1)**v*h[k-l+v]*e[l-v] for v in range(l+1)) for l in range(k)])
        assert abs(sum((-1)**l*H[l] for l in range(k))-p[k])<1e-8
        kmult=np.array([np.exp(-math.log(a)*(k+k*(k-1-2*l)/N)) for l in range(k)])
        true=sum((-1)**l*kmult[l]*H[l] for l in range(k))
        errs.append(abs(true-b*np.exp(1j*k*phase)));hooks+=1
    assert max(errs)<.15
    rows.append(dict(N=N,lower=L,upper=n,a=a,max_traces_to_target=float('%.6g'%merror),
                     max_critical_genuine_heat_mean_to_OU=float('%.6g'%max(errs)),
                     smallest_all_order_cap_slack=float('%.7g'%min(a**ind-abs(p[1:])))))
phi=np.arange(4096)*(2*np.pi/4096)
for L,n in [(1,3),(3,6),(4,11),(8,25),(11,50)]:
    j=np.arange(L,n+1);coeff=1/np.sqrt(j);H=sum(coeff**2);P=np.exp(1j*phi[:,None]*j)
    def logLR(z):
        v=2*(P@(z*coeff)).real-H;m=max(v);return np.log(np.exp(v-m).mean())+m
    for _ in range(19):
        theta,d=rng.uniform(-np.pi,np.pi,2);g=(rng.normal(size=len(j))+1j*rng.normal(size=len(j)))/np.sqrt(2)
        w=g+coeff*np.exp(-1j*j*theta);real=logLR(w)
        d+=np.angle(w[np.argmax(abs(w))]);assert abs(logLR(w*np.exp(1j*j*d))-real)<2e-11
        s=np.sinc((j/n)/np.pi)
        lower=-np.log(np.pi*n)-H+2*np.sum(s*(coeff**2+coeff*(g*np.exp(1j*j*theta)).real))
        assert lower<real+1e-11;gaussj+=1;rotations+=1
    for st in [1,2,3,7,30,200,600,4000]:
        k=np.arange(1,st+1);v=2*((1-np.sinc(k/(st*np.pi)))**2/k).sum()
        assert v<=1/18+1e-11;tail+=1
# One-coordinate Bessel/overlap: exact radial Gaussian law integration independent of phase-grid integration.
r,ww=roots_laguerre(96)
for j in range(1,45):
    M=np.exp(-1/j)*i0(2*np.sqrt(r/j))
    assert abs(M@ww-1)<2e-13 and abs((M*M)@ww-i0(2/j))<2e-12
    a,b=np.exp(1j*.477)*.718,.447-.23j
    direct=np.exp(2*np.real(np.exp(1j*j*phi)*(a+b))/np.sqrt(j)-1/j).mean()
    assert abs(direct-np.exp(-1/j)*i0(2*abs(a+b)/np.sqrt(j)))<1e-14;one+=1
# Conditional Gaussian integral over an unrevealed mode, not any independence of true finite tracemodes.
q,v=np.polynomial.hermite.hermgauss(15);grid=(q[:,None]+1j*q[None,:]).ravel();mass=(v[:,None]*v[None,:]).ravel()/np.pi
ph=np.arange(301)*2*np.pi/301
for n in range(2,10):
    jj=np.arange(1,n);p0=np.exp(1j*ph[:,None]*jj);R=np.exp(1j*n*ph)
    for _ in range(5):
        h=(rng.normal(size=n-1)+1j*rng.normal(size=n-1))*.35
        old=np.exp(2*(p0@(h/np.sqrt(jj))).real-sum(1/jj))
        finer=(old*np.exp(2*(grid[:,None]*R).real/np.sqrt(n)-1/n)).mean(1)
        assert abs(mass@finer-old.mean())<2e-12
        cond=mass*finer/old.mean()
        assert abs(cond.sum()-1)<2e-12 and abs(cond@(1/finer)-1/old.mean())<2e-12;mart+=1
print(json.dumps(dict(stage_arrays=rows,all_order_cap_direct_until_dimension_takes_over=capcount,true_hook_means=hooks,
single_band_critical_LR_Jensen=gaussj,adaptive_rotation_invariances=rotations,sinc_residual_variances=tail,
Bessel_exact_one_mode_request=one,forward_and_reciprocal_martingale_quadratures=mart,
scope="Finite controls only; no claim finite-dimension TV is nearly one"),sort_keys=True,indent=2))
