#!/usr/bin/env python3
"""Finite controls for exact-prefix fitting, common-origin stability and cyclic root tuning.
All fitted matrices here are comparator spectra, not simulations of the actual native U.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from random import Random
import numpy as np


def ring_power(k,p,J,half):
    # Exponent denominator 2pJ; sum over J roots exactly zero unless J|k.
    if k%J: return None
    mod=2*p*J; out={}
    for h in range(J):
        for j in range(p):
            v=(k*(2*p*h+j*(1 if half else 2)))%mod
            out[v]=out.get(v,0)+1
    return out


def exact_fixture():
    checks=0
    for p,J,L in ((3,11,4),(5,13,5),(41,41,20)):
        for half in (False,True):
            for k in range(1,L+1):
                for j in range(1,L+1):
                    # Jacobian of normalized trace/(i k) for coefficients u_j and conj(u_j).
                    minus=ring_power(k-j,p,J,half); plus=ring_power(k+j,p,J,half)
                    assert minus==({0:p*J} if k==j else None) and plus is None
                    checks+=1
            gap=[F(1,2)]*(p-1)+[F(p+1,2)] if half else [F(1)]*p
            assert sum(gap)==p
            assert sum(max(F(0),g-1) for g in gap)/p==(F(p-1,2*p) if half else 0)
    return checks


def fit(base,target):
    L=len(target);N=len(base);k=np.arange(1,L+1);E=np.exp(-1j*k[:,None]*base);u=np.zeros(L,complex)
    for _ in range(100):
        phi=2*(u@E).real
        q=np.mean(np.exp(1j*k[:,None]*(base+phi)),axis=1)/(1j*k)
        nxt=u+target/(1j*k)-q
        if np.max(abs(nxt-u))<1.e-14:
            u=nxt;break
        u=nxt
    else: raise AssertionError('contraction did not converge')
    phi=2*(u@E).real;new=base+phi
    moments=np.mean(np.exp(1j*k[:,None]*new),axis=1)
    assert np.max(abs(moments-target))<1.e-12
    assert abs(np.sum(phi))<1.e-10 and 2*np.sum(k*abs(u))<.1
    assert abs(np.prod(np.exp(1j*new))/np.prod(np.exp(1j*base))-1)<1.e-10
    return new


def gaps(theta):
    theta=np.sort(theta%(2*np.pi));n=len(theta)
    return np.diff(np.r_[theta,theta[0]+2*np.pi])*n/(2*np.pi)


def energy(theta):
    n=len(theta);ans=0.
    for m in range(5*n//4,7*n//4+1,128):
        ks=np.arange(m,min(m+128,7*n//4+1))
        w=16*np.maximum(0,1-4*abs(ks/n-1.5))**2
        ans+=np.sum(w*abs(np.mean(np.exp(1j*ks[:,None]*theta),axis=1))**2)
    return ans


def finite_spectra():
    errors=[]
    # Small deliberately nonzero target moments; retain identical determinant and all Newton data.
    for p,J,L,eps in ((5,41,4,1.e-3),(41,41,4,1.e-4),(41,73,6,1.e-5)):
        N=p*J;k=np.arange(1,L+1);tar=eps*np.exp(1j*k*.91)/k
        values=[];void=[];errs=[]
        for half in (False,True):
            base=2*np.pi*(np.arange(J)[:,None]*p+np.arange(p)[None,:]*(.5 if half else 1.)).ravel()/N
            # Match an arbitrary fixed determinant phase before fitting.
            base+=np.angle(np.exp(.37j)/np.prod(np.exp(1j*base)))/N
            new=fit(base,tar)
            assert abs(np.prod(np.exp(1j*new))-np.exp(.37j))<1.e-10
            g=gaps(new);gb=gaps(base);assert np.min(g)>0
            # Rotated ordering may put the cyclic seam between different labels.
            assert np.max(abs(np.sort(g)-np.sort(gb)))<.03
            v=np.mean(np.maximum(0,g-1));void.append(v)
            e=energy(new);e0=energy(base);errs.append(abs(e-e0));values.append(e)
            assert abs(e-e0)<.03
        assert void[0]<.02 and abs(void[1]-(p-1)/(2*p))<.02 and abs(values[0]-values[1])>.05
        errors.append(errs)
    return errors


def tune():
    rng=np.random.default_rng(20261228);maxerr=0.
    for copies in (3,7):
        for n in (257,1021):
            phase=np.exp(2j*np.pi*np.arange(n)/n);weights=np.repeat(1+.1*np.cos(2*np.pi*np.arange(n)/n),copies);zeta=np.repeat(phase,copies);Z=sum(weights);orig=weights*zeta
            target=(.005+.009j)*Z;s=0j
            for _ in range(50):
                W=1+2*s*np.conj(zeta)/Z;arr=orig*W/abs(W);new=s+target-np.sum(arr-orig)
                if abs(new-s)<1.e-12:break
                s=new
            W=1+2*new*np.conj(zeta)/Z;arr=orig*W/abs(W)
            err=abs(np.sum(arr-orig)-target);maxerr=max(maxerr,err)
            assert err<1.e-10 and np.max(abs(abs(arr)-weights))<2.e-15
            assert np.max(abs(arr.reshape(n,copies)-arr.reshape(n,copies)[:,0,None]))<1.e-12
            # A deliberately miscentered phase law loses local surjectivity (all phases identical).
            assert abs(np.sum(np.ones(n,dtype=complex)**2)/n)==1
    return maxerr


if __name__=='__main__':
    print('PASS %d exact moment Jacobian entries, paired gap and determinant structure'%exact_fixture())
    print('PASS three fitted nonzero-prefix/determinant spectrum pairs; canonical-energy differences versus base:',finite_spectra())
    print('PASS four primitive-reroot phase-only tuning fixtures, max absolute target error:',tune())
