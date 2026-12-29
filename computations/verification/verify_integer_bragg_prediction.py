"""Finite Jackson convolution/actual-point quadrature and critical alias controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json
from fractions import Fraction as F
from math import pi
import numpy as np


def audit(xs,q,k):
    n=len(xs);x=np.asarray(xs)/n;y=np.r_[x[1:],x[0]+1];S=np.exp(2j*pi*q*n*x);H=np.maximum(1-(y-x)*n,0).sum()/n
    K=2*k-2;freq=np.arange(-K,K+1);f=[F(k-abs(j),k) for j in range(-k+1,k)]
    coeff=[sum((f[a]*f[i-a] for a in range(len(f)) if 0<=i-a<len(f)),F(0)) for i in range(2*len(f)-1)]
    assert coeff[K]==F(2*k*k+1,3*k);jf=np.array([float(c/coeff[K]) for c in coeff]);scoef=np.zeros(len(freq),complex)
    for ix,j in enumerate(freq):
        if j==0:scoef[ix]=np.sum(S*(y-x));continue
        scoef[ix]=np.sum(S*(np.exp(-2j*pi*j*x)-np.exp(-2j*pi*j*y))/(2j*pi*j))
    bh=jf*scoef;ex=np.exp(2j*pi*freq[:,None]*x);B=bh@ex;D=H*(2+4*pi*abs(q)+3*pi*abs(q)*n/k)
    assert np.max(abs(B))<1+2e-10 and np.mean(abs(B-S)**2)<=2*D+2e-10
    C=np.mean(ex.conj()*S,axis=1);assert abs(np.vdot(bh,C)-np.mean(np.conj(B)*S))<2e-10
    assert np.linalg.norm(C)>=max(1-D,0)-2e-10 and np.vdot(bh,bh).real<=1+3e-10
    return D<.99


def main():
    tests=productive=0;critical=[];negative=0
    for n in (9,17,31,41,97):
        t=np.arange(n)/n
        for eps in (0.,.002,.02,.2):
            a=eps*np.sin(2*pi*t)+eps/5*np.sin(6*pi*t);x=np.arange(n)+a
            for q in (-2,-1,1,3):
                for k in (2,4,8):productive+=int(audit(x,q,k));tests+=1
        # A coincident point costs a missing cell, and can never be mistaken for a void-free exact clock.
        x=np.arange(n,dtype=float);x[1]=0;assert np.sum(np.diff(np.r_[x,n])==0)==1
        audit(x,1,3);tests+=1
        for q in (1,2):
            a=.21*np.sin(2*pi*t);J=np.arange(-3,4);exact=np.mean(np.exp(2j*pi*(q*n+J[:,None])*(np.arange(n)+a)/n),axis=1)
            pred=np.mean(np.exp(2j*pi*(q*a+J[:,None]*t)),axis=1)
            err=float(np.max(abs(pred-exact)));assert err<=2*pi*3*.21/n+1e-11
            wrong=np.mean(np.exp(2j*pi*J[:,None]*t),axis=1);negative+=int(max(abs(wrong-exact))>.1)
            critical.append([n,q,round(err,6)])
    assert productive>100 and negative==10
    print(json.dumps(dict(Jackson_cases=tests,strict_positive_lower_cases=productive,wrong_clock_controls=negative,fixed_offset_errors=critical,scope='finite only; no physical subunit Bragg bound')))


if __name__=='__main__':main()
