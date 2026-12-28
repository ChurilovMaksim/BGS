"""Finite QA for radial Bregman, polynomial projection response and Cayley pencil."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,json
from pathlib import Path
import numpy as np

def verify():
    N=5;x=np.array([.17,.23,1.31,2.77,4.81]);a=.37;r=np.exp(-a/N)
    f=lambda t:-np.log(abs(1-r*np.exp(2j*np.pi*t/N)))
    fp=lambda t:-(2*np.pi/N)*r*np.sin(2*np.pi*t/N)/(1+r*r-2*r*np.cos(2*np.pi*t/N))
    u=np.concatenate((x,x+N))
    b=sum(np.sum(f(u[l:l+N]-x)-f(l)-fp(l)*(u[l:l+N]-x-l)) for l in range(1,N))
    m=np.arange(1,15000);q=np.mean(np.exp(2j*np.pi*m[:,None]*x/N),axis=1)
    target=N*(N*np.sum(np.exp(-a*m/N)*abs(q)**2/m)+np.log1p(-np.exp(-a)))
    assert abs(b-target)<1e-10
    min_b=0.
    for n in (2,3,41,127):
        xx=np.linspace(0,n,1001);l=np.arange(1,n);theta=2*np.pi/n
        for aa in (.1,1):
            rr=np.exp(-aa/n)
            ff=lambda t:-.5*np.log(1+rr*rr-2*rr*np.cos(theta*t))
            df=lambda t:-theta*rr*np.sin(theta*t)/(1+rr*rr-2*rr*np.cos(theta*t))
            val=ff(xx[:,None])-ff(l)-df(l)*(xx[:,None]-l);min_b=min(min_b,float(np.min(val)))
            assert np.min(val)>-1e-10
    rng=np.random.default_rng(20261226)
    z=np.exp(2j*np.pi*np.linspace(-.75,.75,160)/41)
    w=rng.uniform(.1,2,len(z));rank_err=0.
    for k in (1,3,5,8):
        A=w[:,None]**.5*((z-z[len(z)//2])[:,None]*41)**np.arange(k)
        Q,_=np.linalg.qr(A);P=Q@Q.conj().T
        for zz in (z,np.conj(z)):
            block=(np.eye(len(z))-P)@(zz[:,None]*Q)
            sv=np.linalg.svd(block,compute_uv=False)
            if len(sv)>1:rank_err=max(rank_err,float(sv[1]));assert sv[1]<1e-10
    pencil_err=0.
    for n in (3,7,13):
        for _ in range(20):
            A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(A+A.conj().T)/2;A/=np.linalg.norm(A,2)
            v=np.diag(rng.normal(size=n));eps=.03;t=.08;I=np.eye(n);H=v+eps*A;B=I+eps**2*A@A
            left=H-t*(I-v@(eps*A));right=(H-t*B@np.linalg.inv(I+t*eps*A))@(I+t*eps*A)
            err=np.linalg.norm(left-right);pencil_err=max(pencil_err,float(err));assert err<1e-11
    return {'radial_bregman_error':float(abs(b-target)),'min_grid_tangent':min_b,'dpp_second_singular_max':rank_err,'cayley_pencil_max_error':pencil_err}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args();d=verify();print(json.dumps(d,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(d,indent=2)+'\n')

