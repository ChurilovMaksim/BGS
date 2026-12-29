"""Finite AW multiplier, exact partition and Gaussian tail controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from cmath import exp as cexp
from math import exp, pi, sqrt
from random import Random
import json
from pathlib import Path
import sys
import numpy as np


def packet(n):
    j=np.arange(n)
    g=sum(np.exp(-pi*(j+l*n)**2/n) for l in range(-4,5))
    return g/np.linalg.norm(g)


def weyl(n,k,v):
    a,b=k;j=np.arange(n)
    return np.exp(1j*pi*a*b/n+2j*pi*b*j/n)*v[(j+a)%n]


def wm(n,k):return np.array([weyl(n,k,np.eye(n,dtype=complex)[:,i]) for i in range(n)]).T


def frame(n):
    g=packet(n)
    return g,np.array([weyl(n,(u,v),g) for u in range(n) for v in range(n)]),np.array([(u,v) for u in range(n) for v in range(n)])


def aw_matrix(n,frames,weights):return (frames.T*weights)@frames.conjugate()/n


def controls(rng):
    checks=0;aliases=0;smoothed=0;partitions=0;tails=0;maxerr=0.
    for n in (3,5,7,9,13,17,25,41):
        g,gs,uv=frame(n)
        assert np.max(np.abs(aw_matrix(n,gs,np.ones(n*n))-np.eye(n)))<2e-12
        for k in [(0,0),(1,0),(0,1),(n,n),(n+1,-n)]+[(rng.randrange(-2*n,2*n),rng.randrange(-2*n,2*n)) for _ in range(32)]:
            a,b=k;character=np.exp(2j*pi*(a*uv[:,1]-b*uv[:,0])/n)
            true=aw_matrix(n,gs,character)
            beta=np.vdot(g,weyl(n,k,g))
            expect=beta.conjugate()*wm(n,k)
            err=np.max(np.abs(true-expect));maxerr=max(maxerr,float(err));assert err<2e-11
            checks+=1;aliases+=max(abs(a),abs(b))>n//4
        # explicit Fourier Gaussian smoothing for several low-box coefficients
        for _ in range(10):
            terms=[(rng.randrange(-(n//4),n//4+1),rng.randrange(-(n//4),n//4+1),rng.uniform(-1,1)+1j*rng.uniform(-1,1)) for _ in range(5)]
            weights=sum(c*np.exp(2j*pi*(a*uv[:,1]-b*uv[:,0])/n) for a,b,c in terms)
            bmat=sum(c*exp(-pi*(a*a+b*b)/(2*n))*wm(n,(a,b)) for a,b,c in terms)
            assert np.max(np.abs(aw_matrix(n,gs,weights)-bmat))<=20*sum(abs(c) for _,_,c in terms)*exp(-pi*n/4)+2e-11
            smoothed+=1
        # dyadic partition (using exact finite POVM centers) gives shellwise
        # Cauchy for arbitrary vector pair, not just coherent output state.
        for _ in range(6):
            y=(rng.randrange(n),rng.randrange(n))
            centered=((uv-np.array(y)+n//2)%n-n//2)/sqrt(n)
            d=np.linalg.norm(centered,axis=1)
            masks=[d<=1];r=1
            while r<sqrt(n):
                masks.append((d>r)&(d<=2*r));r*=2
            mats=[aw_matrix(n,gs,m) for m in masks]
            assert np.max(np.abs(sum(mats)-np.eye(n)))<2e-12
            x=np.array([rng.gauss(0,1)+1j*rng.gauss(0,1) for _ in range(n)]);x/=np.linalg.norm(x)
            z=np.array([rng.gauss(0,1)+1j*rng.gauss(0,1) for _ in range(n)]);z/=np.linalg.norm(z)
            bound=0.
            for mat in mats:
                ax=np.vdot(x,mat@x).real;az=np.vdot(z,mat@z).real
                assert ax>=-1e-12 and az>=-1e-12
                bound+=sqrt(max(0,ax)*max(0,az))
            assert abs(np.vdot(x,z))<=bound+2e-12
            partitions+=1
        # actual Gaussian frame tails; use all grid differences exactly once.
        xx=uv.copy();xx=(xx+n//2)%n-n//2;ds=np.linalg.norm(xx,axis=1)/sqrt(n)
        hs=np.abs(gs.conjugate()@g)**2/n
        assert abs(sum(hs)-1)<2e-12
        for R in np.arange(1,max(1.25,sqrt(n)/2),.25):
            mass=sum(hs[ds>R])
            assert mass<=20*exp(-R*R/2)+2e-13
            tails+=1
    return {'exact_aw_character_multipliers':checks,'aliased_aw_multipliers':aliases,'max_aw_error':maxerr,
            'explicit_smooth_symbol_controls':smoothed,'exact_dyadic_partition_cauchy_controls':partitions,
            'positive_gaussian_frame_tail_controls':tails,'status':'PASS (finite controls only)'}


def main():
    result=controls(Random(20261229));data=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
