#!/usr/bin/env python3
"""Actual-tiny-kick readers, independent Ky Fan/stop-loss, frame and moderate-speed controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit("refusing disabled assertions")
from fractions import Fraction as F
import math,itertools, json
from collections import Counter
import numpy as np
from scipy import linalg as la
import mpmath as mp
C=Counter();rng=np.random.default_rng(433162)
def stop():
    for n in (2,3,4):
        rows=list(itertools.combinations_with_replacement(range(-2,3),n))
        for x in rows:
            for y in rows:
                a=x[::-1];b=y[::-1]
                if not all(sum(a[:k])<=sum(b[:k]) for k in range(1,n+1)):continue
                for it in range(-5,6):
                    t=F(it,2)
                    assert sum(max(F(0),j-t) for j in a)<=sum(max(F(0),j-t) for j in b)
                    C['rational_all_flag_stop_loss']+=1
                for s in (2.,.25):
                    assert sum(math.exp(s*j) for j in a)<=sum(math.exp(s*j) for j in b)+1e-12
                    C['convex_exponentials']+=1
        # The mean (one flag) cannot be used instead of the partial sums.
        assert math.exp(1)+math.exp(-1)>2
def eigq(n):
    v=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];roots=np.exp(2j*np.pi*(np.arange(n)+.0321)/n)
    return (v*roots)@v.conj().T
def mqcase():
    hints=[]
    for n in (11,23,37,53):
        Q=eigq(n);b=rng.uniform(-1,1,n);b-=np.mean(b);norm=max(abs(b))
        B=np.diag(b);T=4;L=4
        At=np.zeros_like(Q);V=np.eye(n)
        for t in range(T):At+=V.conj().T@B@V/T;V=V@Q
        bb=np.sort(la.eigvalsh(At))[::-1]
        for m0 in (n+2,2*n):
            dates=range(m0-1,m0+3)
            for s,xi in ((.04,.13),(.23,-.52),(.75,1.04)):
                dat=[];frozen=[];rad_bounds=[];gram_bound=[];mass0=[]
                for eps in (-1,1):
                    h=eps*b;bs=bb if eps==1 else -bb[::-1];z=s+1j*xi*eps
                    W=np.exp(z*h/m0)[:,None]*Q
                    eig=la.eigvals(W);v=eig/abs(eig);x=np.sort((m0/s)*np.log(abs(eig)))[::-1]
                    er=la.norm(W-Q,2)
                    # Dimension-free log(I+K)<=K, Taylor and exact flag transport.
                    delta=s/m0*norm**2*math.exp(2*s*norm/m0)+2*(T+1)*norm*er
                    assert np.max((np.cumsum(x)-np.cumsum(bs))/np.arange(1,n+1))<=delta+2e-10
                    C['ordered_schur_all_rank_comparisons']+=n
                    mass=np.mean(abs(eig)**(2*m0));bound=math.exp(2*s*delta)*np.mean(np.exp(2*s*bs))
                    assert mass<=bound+2e-12;rad_bounds.append(bound);mass0.append(mass)
                    row=np.array([v**m for m in dates])/math.sqrt(n);G=row@row.conj().T
                    gb=la.norm(G,2);rs=max(np.sum(np.abs(G),axis=1));assert gb<=rs+3e-13
                    short=max(abs(np.mean(v**h)) for h in range(1,L))
                    assert abs(gb-1)<= (L-1)*short+1e-12
                    assert short<=L*norm*(2*s+abs(xi))*math.exp(2*L*s*norm/m0)/m0+1e-12
                    amp=np.array([np.mean(abs(eig)**m0*v**m) for m in dates])
                    assert sum(abs(amp)**2)<=gb*mass+3e-12
                    gram_bound.append(gb);frozen.append(amp);values=[]
                    for m,bbv in zip(dates,amp):
                        D=np.exp(z*h/m)[:,None]*Q
                        exact=np.trace(np.linalg.matrix_power(D,m))/n
                        fr=np.trace(np.linalg.matrix_power(W,m))/n
                        c0=math.exp(abs(s)*norm*max(m,m0)/min(m,m0))
                        assert abs(exact-fr)<=abs(z)*norm*abs(m-m0)/m0*c0+2e-12
                        assert abs(fr-bbv)<=s*norm*abs(m-m0)/m0*c0+2e-12
                        values.append(exact);C['moving_denom_and_radial_freezing']+=2
                    dat.append(np.array(values))
                exact=sum(abs(dat[0]*dat[1]));fr=sum(abs(frozen[0]*frozen[1]))
                upper=math.sqrt(np.prod(gram_bound)*np.prod(mass0))
                assert fr<=upper+3e-12
                # True signed integrand here factors, Cauchy bound is BEFORE clockwise absolutes.
                assert exact<=upper+sum(abs(dat[0]-frozen[0])*abs(dat[1])+abs(frozen[0])*abs(dat[1]-frozen[1]))+3e-12
                C['absolute_weighted_two_shore_frames']+=1
                if n==53 and m0==n+2:hints.append([s,round(exact,7),round(fr,7),round(upper,7)])
    return hints
def coherent():
    for n in (5,9,15,23):
        j=np.arange(n);d=(j+n//2)%n-n//2;psi=np.exp(-np.pi*d*d/n);psi/=la.norm(psi)
        ri=np.exp(2j*np.pi*j/n);vs=[];vv=[]; zz=[]
        for x,y in itertools.product(range(n),repeat=2):
            vs.append(np.roll(psi,x)*ri**y);vv.append(np.cos(2*np.pi*(x+2*y)/n)+.4*np.sin(2*np.pi*(3*x-y)/n));zz.append((x,y))
        vs=np.array(vs);vv=np.array(vv)
        assert la.norm(vs.T@vs.conj()/n-np.eye(n),2)<5e-14
        A=(vs.T*vv)@vs.conj()/n
        for s in (-1.9,-.6,.01,.4,1.7):
            assert np.mean(np.exp(s*la.eigvalsh(A)))<=np.mean(np.exp(s*vv))+1e-13
            C['tight_frame_scalar_berezin_upper']+=1
        for a,b in itertools.product(range(-3,4),repeat=2):
            aw=(vs.T*np.array([np.exp(2j*np.pi*(a*x+b*y)/n) for x,y in zz]))@vs.conj()/n
            w=np.diag(ri**a)@np.roll(np.eye(n),-b,axis=0)*np.exp(1j*np.pi*a*b/n)
            c=np.trace(w.conj().T@aw)/n
            assert la.norm(aw-c*w,2)<1e-13
            assert abs(1-c)<=4*(abs(a)+abs(b)+1)**2/np.sqrt(n)
            C['grid_ordinary_weyl_multiplier']+=1
def bell():
    # Finite Perron product upper envelope at scales t=1/sqrt T and moderate t ->0.
    P=np.array([[.73,.27],[.18,.82]]);pi=np.array([.4,.6]);g=np.array([-.9,.6])
    sigma=np.sum(pi*g*g)*(1+.55)/(1-.55)
    for T in (32,128,512,2048):
        for t in (1/np.sqrt(T),-1/np.sqrt(T),np.log(T)**.4/np.sqrt(T)):
            vals=[]
            for sg in (-1,1):
                M=np.exp(sg*t*g)[:,None]*P
                rho=max(la.eigvals(M).real);piM=pi@(np.linalg.matrix_power(M/rho,T))@np.ones(2)
                vals.append(T*np.log(rho)+np.log(piM))
                assert abs(np.log(piM))<=2*abs(t)+3e-13;C['analytic_endpoint_projection']+=1
            if T>=128:assert abs(sum(vals)/(T*t*t)-sigma)<.11
            C['paired_centered_mgf_variance']+=1
def physical():
    mp.mp.dps=112;rec=[]
    for n in (3,5):
        e=[mp.exp(2j*mp.pi*k/n) for k in range(n)];tau=mp.mpf('1e-80');A=mp.matrix(n);M=mp.matrix(n)
        def env(j):return (1-e[7*j%n].real)*(1+e[j%n].real)
        for i in range(n):
            A[i,i]=e[7*i%n].real+env(i)*(mp.mpf('.1')+e[i].imag/100)-mp.mpf('.1')
            j=(i+1)%n;A[i,j]=mp.mpc(-3,-4)/1000*env(i+pow(2,-1,n));A[j,i]=mp.conj(A[i,j])
            for j in range(n):M[i,j]=e[-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n)
        U=mp.expm(1j*n*tau*A)*M;E,S=mp.eighe(A);B=S.H*U*S
        for m in (2,3):
            words=list(itertools.product(range(n),repeat=m))
            amps=[mp.fprod(B[w[i],w[i-1]] for i in range(m)) for w in words]
            marks=[sum(E[u] for u in w)/m for w in words]
            t=mp.mpf('.192')
            def tr(Z):return sum(Z[j,j] for j in range(n))
            for z in (1j*t,.31+1j*t):
                pos=sum(a*mp.exp(z*q) for a,q in zip(amps,marks))
                neg=sum(a*mp.exp(-mp.conj(z)*q) for a,q in zip(amps,marks))
                direct=pos*mp.conj(neg)
                first=tr((mp.expm(z/m*A)*U)**m);second=tr((mp.expm(-mp.conj(z)/m*A)*U)**m)
                assert abs(direct-first*mp.conj(second))<mp.mpf('1e-105')
                C['literal_nonnormal_two_shore_readers']+=1
            native=abs(tr((mp.expm(1j*(n*tau+t/m)*A)*M)**m))**2
            naive=abs(tr((mp.expm(1j*t/m*A)*M)**m))**2
            assert abs(native-abs(tr((mp.expm(1j*t/m*A)*U)**m))**2)<mp.mpf('1e-105')
            rec.append([n,m,mp.nstr(native-naive,13)])
    return rec
stop();frames=mqcase();coherent();bell();nr=physical()
print(json.dumps(dict(counts=C,frame_examples=frames,literal_imaginary_reader_minus_bare=nr,scope="Finite controls, not evidence of a true Heisenberg limiting law."),sort_keys=True,indent=2))
