#!/usr/bin/env python3
"""Independent Bessel-difference kernel, prefix construction, slab and reciprocal scale controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit("refusing disabled assertions")
from collections import Counter
import itertools, json, math
import numpy as np
from scipy.special import jv
from scipy.integrate import quad
C=Counter();rng=np.random.default_rng(41357011); s=.1
def w(t):return 16*max(0,1-4*abs(t-1.5))**2
def bessel():
    for n in (5,9,15,23,41,71):
        k=(3*n-1)//2
        for seq in range(3):
            th=[rng.uniform(-np.pi,np.pi,n),2*np.pi*np.arange(n)/n,np.zeros(n)][seq]
            D=th[:,None]-th[None,:]
            for m in range(math.ceil(1.25*n),math.floor(1.75*n)+1):
                u=2*s*m/n
                # Integrate the phase exactly pairwise before summing the particles.
                pair=np.sum(np.exp(1j*m*D)*jv(0,2*u*np.sin(k*D/2))).real/n**2
                side=sum(jv(j,u)**2*abs(np.mean(np.exp(1j*(m+j*k)*th)))**2 for j in range(-14,15))
                assert abs(pair-side)<1e-12
                C['finite_Bessel_pairwise_difference_kernel_vs_sidebands']+=1
                A=2*np.pi*np.arange(41)/41
                direct=np.mean(abs(np.mean(np.exp(1j*m*th+1j*u*np.cos(k*th[None,:]+A[:,None])),axis=1))**2)
                assert abs(pair-direct)<3e-13;C['single_phase_full_modulus_power']+=1
    baseline=16*jv(1,.3)**2+quad(lambda t:w(t)*sum(jv(j,2*s*t)**2*min(1,abs(t+1.5*j)) for j in range(-24,25)),1.25,1.75,points=[1.5],epsabs=1e-14)[0]
    assert abs(baseline-2.96351944758757)<1e-13
    for x in np.linspace(-4.5,4.5,5001):
        win=sum(w(x-1.5*j)*jv(j,.2*(x-1.5*j))**2 for j in range(-5,6))
        assert win>=.9*w(x)+max(0,8*(1-8*abs(x)))**2/1024-1e-13
        C['pointwise_detector_dominance_with_constants']+=1
    return baseline
def slabs():
    rec=[]
    for P in (127,521,2129,8191,32771):
        L=int(P**(1/3));m=round(np.sqrt(P*L));h=np.arange(-2*P,2*P+1);x=h/P
        # normalized finite packet via sinc ratio, no Markov/independence used.
        a=(m/P)*np.sinc(L*x)/np.sinc(L*x/m);wt=a*a
        W1=np.maximum(0,1-abs(x));W2=np.maximum(0,1-abs(x))*(1-np.exp(-2*x*x))
        rec.append([P,L,float(wt@W1),float(wt@W2)])
        assert wt[h==0][0]==(m/P)**2
        for delta in (.25,.5,1.):
            hi=sum(wt[(abs(x)>=delta)&(abs(x)<2)])
            assert hi<2/(L*delta)
            C['nearzero_slab_alias_exterior']+=1
        for J in (3,7):
            jj=np.arange(-7*J,7*J+1);one=rng.uniform(0,P,3);repeat=np.array([p+t*P for p in one for t in range(J)])
            rep=np.exp(2j*np.pi*jj[:,None]*repeat/(J*P)).sum(axis=1)
            base=np.exp(2j*np.pi*(jj/J)[:,None]*one/P).sum(axis=1)
            assert max(abs(rep-np.where(jj%J==0,J*base,0)))<2e-12
            C['whole_cell_replication_scale']+=len(jj)
    assert rec[-1][3]<rec[0][3]/3
    return rec
def prefix():
    ct=0
    for H in (3,5,8,13,16):
        for trial in range(6):
            target=np.exp(2j*np.pi*np.outer(np.arange(H+1),rng.random(17))).sum(axis=1)
            poles=[];cnt=[]
            for h in range(1,H+1):
                old=sum(u**h for u in poles);R=target[h]-old
                q=math.floor(abs(R)/(2*h))+3
                rad=.43*min(2-abs(R)/(h*q),.43);ang=rng.uniform(0,2*np.pi)
                centers=R/(h*q)+rad*np.exp(1j*(ang+2*np.pi*np.arange(q)/q))
                vertices=[]
                for c in centers:
                    for side in (-1,1):
                        angle=np.angle(c)+side*np.arccos(abs(c)/2)
                        vertices.extend(np.exp(1j*(angle+2*np.pi*np.arange(h))/h))
                poles.extend(vertices);cnt.append(len(vertices))
                err=max(abs(target[j]-sum(u**j for u in poles)) for j in range(1,h+1))
                assert err<4e-11
                assert len(vertices)<=24*(np.max(abs(target))+H+1)*h*h
                C['triangular_nongeneric_complex_prefixes']+=h
            det=np.exp(1j*rng.uniform(0,2*np.pi));a,b=H+1,H+3
            # product of dth roots of z is (-1)^(d+1)z.
            qa=np.exp(1j*rng.uniform(0,2*np.pi));qb=det/(np.prod(poles)*qa*(-1)**(a+b+2))
            for d,z in ((a,qa),(b,qb)):poles.extend(np.exp(1j*(np.angle(z)+2*np.pi*np.arange(d))/d))
            assert abs(np.prod(poles)-det)<1e-12
            assert np.min(np.diff(np.sort(np.angle(poles))))>1e-10
            assert max(abs(target[j]-sum(u**j for u in poles)) for j in range(1,H+1))<5e-11
            C['exact_size_and_simple_determinant_fillers']+=1
bl=bessel();sl=slabs();prefix()
print(json.dumps(dict(counts=C,baseline=bl,slab_zero_and_punctured=sl,scope='Finite identities; no native Sine convergence inferred.'),sort_keys=True,indent=2))
