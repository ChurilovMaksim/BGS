#!/usr/bin/env python3
"""Independent finite checks of signed quadratic replacement and Clark boundary.
Small deterministic matrices (not actual native spectrum simulations).
"""
import json
import numpy as np
from itertools import product
import mpmath as mp


def must(ok,label):
    if not ok:
        raise ValueError(label)


def signed_quadratic():
    mp.mp.dps=75
    max_ratio=mp.mpf('0')
    max_positive=mp.mpf('0')
    scales=[mp.mpf(q) for q in ('0','0.00001','0.005','0.1','1','5','31')]
    for a,d,b in product(scales,repeat=3):
        for sign in (-1,1):
            d1=sign*d
            # H=[[a,b],[b,d1]]; Steinhaus expectation exact via Bessel J0.
            stein=mp.exp(1j*(a+d1))*mp.besselj(0,2*b)
            gauss=1/((1-1j*a)*(1-1j*d1)+b*b)
            rhs=a*a+d1*d1+(a*a+b*b)**2+(d1*d1+b*b)**2
            if rhs:
                ratio=abs(stein-gauss)/rhs
                max_ratio=max(max_ratio,ratio)
                must(ratio<10,'signed finite replacement ratio')
            else: must(stein==gauss,'zero signed form')
        if b*b<=a*d:
            stein=mp.exp(-a-d)*mp.besseli(0,2*b)
            gauss=1/((1+a)*(1+d)-b*b)
            rhs=a*a+d*d
            if rhs:
                ratio=abs(stein-gauss)/rhs
                max_positive=max(max_positive,ratio)
                must(ratio<10,'positive finite replacement ratio')
    return [float(max_ratio),float(max_positive)]


def phasefrac(x,angles,w,N):
    z=np.exp(-2j*np.pi*x/N)
    u=np.exp(2j*np.pi*angles/N)
    H=np.sum(w*(1+z*u)/(1-z*u))
    B=(H-1)/(H+1)
    return (-np.angle(B)/(2*np.pi))%1


def count_window(angles,l,r,N):
    dist=(angles-l)%N
    return int(np.count_nonzero((dist>1e-10)&(dist<=r-l)))


def clark_floor():
    n=7
    spectra=[
        (np.array([.21,.72,1.66,2.52,3.8,4.35,6.11]),np.array([1.,2.,3.,1.,2.,3.,5.])),
        (np.array([.2,.2,1.7,2.6,2.6,4.7,5.5]),np.array([0.,6.,0.,2.,1.,4.,0.])),
        (np.array([.1,.9,1.4,2.5,3.8,4.6,6.1]),np.array([0.,0.,1.,0.,0.,0.,0.])),
    ]
    nchecks=0; max_radial=0.; degrees=[]
    for angles,w in spectra:
        w=w/w.sum(); e=np.sqrt(w)
        U=np.diag(np.exp(2j*np.pi*angles/n))
        for s in (.05,.18,.42,.71,.95):
            Us=(np.eye(n)+(np.exp(2j*np.pi*s)-1)*np.outer(e,e))@U
            xa=(np.angle(np.linalg.eigvals(Us))*n/(2*np.pi))%n
            for l,width in product(np.linspace(-1.1,7.3,25),(.11,.44,1.8,4.4,6.3)):
                r=l+width
                # Avoid isolated exact endpoints (generic grid selected anyway).
                if np.min(np.abs(np.sin(np.pi*(angles-l)/n)))<1e-8: continue
                if np.min(np.abs(np.sin(np.pi*(angles-r)/n)))<1e-8: continue
                if np.min(np.abs(np.sin(np.pi*(xa-l)/n)))<1e-8: continue
                if np.min(np.abs(np.sin(np.pi*(xa-r)/n)))<1e-8: continue
                ul,ur=phasefrac(l,angles,w,n),phasefrac(r,angles,w,n)
                predicted=count_window(angles,l,r,n)+int(ul<s)-int(ur<s)
                must(predicted==count_window(xa,l,r,n),'actual rank-one signed floor including spectators')
                nchecks+=1
        grid=(np.arange(65536)+.3987)/65536
        z=np.exp(2j*np.pi*grid)
        lam=np.exp(2j*np.pi*angles/n)
        H=np.sum(w[:,None]*(1+lam[:,None]*z)/(1-lam[:,None]*z),axis=0)
        B=(H-1)/(H+1)
        measured=int(round((np.unwrap(np.angle(B))[-1]-np.unwrap(np.angle(B))[0])/(2*np.pi)))
        degree=len(set(angles[w>0]))
        must(measured==degree,'cyclic Blaschke boundary winding degree')
        degrees.append(degree)
        for a in (.001,.02,.1,.4,1.):
            zr=np.exp(-a/n)*z
            Hr=np.sum(w[:,None]*(1+lam[:,None]*zr)/(1-lam[:,None]*zr),axis=0)
            Br=(Hr-1)/(Hr+1)
            ratio=float(np.mean(abs(B-Br)**2)/a)
            max_radial=max(max_radial,ratio)
            must(ratio<=1.00001,'uniform degree radial bound')
    return nchecks,degrees,max_radial


if __name__=="__main__":
    print(json.dumps({"signed_positive_Lindeberg_finite_ratios":signed_quadratic(),
                      "rank_one_floor_checks_degrees_radial_ratio":clark_floor(),
                      "status":"PASS"},sort_keys=True))

