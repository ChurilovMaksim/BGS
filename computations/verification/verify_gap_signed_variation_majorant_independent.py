#!/usr/bin/env python3
"""Independent raw-sum, odd-alias, sharp two-crystal and distinct-gap majorant stress fixtures."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
import math
import numpy as np
from scipy.integrate import quad
def ck(t,m):
    if not t:raise ArithmeticError(m)
def v(t):return 16*np.maximum(0,1-4*np.abs(t))**2
def phi(u):
    z=np.pi*np.asarray(u,dtype=float)/2; out=np.zeros_like(z)
    small=np.abs(z)<.015;out[small]=16*(1/6-z[small]**2/120+z[small]**4/5040-z[small]**6/362880)
    out[~small]=16*(z[~small]-np.sin(z[~small]))/(z[~small]**3)
    return out
def kernel(n,u):
    m=np.arange(n,2*n+1)
    return np.cos(2*np.pi*np.asarray(u)[...,None]*m/n)@v(m/n-1.5)/n
def pair(n,x):
    gaps=((x[:,None]-x[None,:]+n/2)%n)-n/2
    G=kernel(n,gaps);k=np.arange(-4*n,4*n+1);p=np.exp(2j*np.pi*k[:,None]*x/n).sum(axis=1)
    H=v(k/n)/2+(v(k/n-3)+v(k/n+3))/4
    T=np.dot(H,np.abs(p)**2)/n**2;W=kernel(n,np.array(0.));V=np.sum(G)/n
    pos=np.maximum(G,0).sum()/n-W;neg=np.maximum(-G,0).sum()/n
    ck(T>=8-1e-10,'nonnegative three harmonic raw energy')
    ck(abs(pos-neg-(V-W))<1e-11,'ordered carrier and exactly n diagonal labels')
    ck(np.abs(G).sum()/n>=T-150/n,'finite dense alias error, no absolute signed net inference')
    return T,V,W,gaps,G
def run():
    rng=np.random.default_rng(411548);ct=0
    for u in (-7.15,-3.1,-.002,0,.002,2.1,13.2):
        integral=quad(lambda t: float(v(t))*math.cos(2*math.pi*t*u),-.25,.25,points=[0])[0]
        ck(abs(integral-float(phi(u)))<4e-12,'independent smooth one-body quadrature');ct+=1
    for n in (17,30,31,42,41):
        u=np.linspace(-n/2,n/2,317);k=np.arange(-300,301);s=np.where((3*n*k)%2==0,1.,-1.)
        ap=phi(u[:,None]+n*k[None,:])@s
        err=np.max(abs(np.cos(3*np.pi*u)*ap-kernel(n,u)))
        ck(err<.05/n**2,'true odd/even half-offset alias series')
        if n%2==1:
            wrong=phi(u[:,None]+n*k[None,:]).sum(axis=1)
            ck(np.max(np.abs(np.cos(3*np.pi*u)*wrong-kernel(n,u)))>1/n**2,'unsigned odd alias fails');ct+=1
        for mode in range(6):
            if mode==0:x=np.zeros(n)
            elif mode==1:x=np.arange(n)
            elif mode==2:x=np.sort(rng.uniform(0,n,n))
            elif mode==3:x=np.arange(n)*.006
            elif mode==4:x=np.sort((np.arange(n)+rng.normal(size=n)*.16)%n)
            else:x=np.sort(np.repeat(np.arange((n+2)//3)*3,3)[:n]%n)
            T,V,W,d,G=pair(n,x)
            # Direct minimal Lipschitz majorant on ONLY genuine off-label points; diagonal deliberately unconstrained.
            mask=~np.eye(n,dtype=bool);dg=d[mask];vv=G[mask]
            for L in (0.,.2,1.3,4.,20.,n/3):
                # McShane envelope max_i (g_i-L dist(theta,theta_i)) on full circle.
                order=np.argsort(dg);d0=dg[order];v0=vv[order];D=np.r_[d0-n,d0,d0+n];VV=np.tile(v0,3)
                f=np.maximum.accumulate(VV+(L/n)*D)-(L/n)*D
                b=np.maximum.accumulate((VV-(L/n)*D)[::-1])[::-1]+(L/n)*D
                ans=np.maximum(f,b)[len(d0):2*len(d0)];vals=np.empty_like(ans);vals[order]=ans
                vals=np.array(vals);ck(np.min(vals-vv)>-1e-10,'actual distinct-gap-only majorant')
                ck(vals.sum()/n>=V-W-1e-10,'sum majorant retains actual signed lower bound')
                if L==0:ck(np.max(vals)-np.min(vals)<1e-10 and vals.sum()/n>=0,'constant majorant must retain positive matched bin')
                ct+=1
        if n%2==0:
            x=np.ravel(np.column_stack([np.arange(n//2)*2,np.arange(n//2)*2+7/6]))
            T,V,W,d,G=pair(n,x);ck(abs(T-8)<2e-10 and abs(abs(G).sum()/n-8)<160/n,'sharp full signed absolute constant eight even fixture');ct+=1
    print('PASS:',ct,'analytic quadrature, exact raw spectrum gap sums, distinct-gap-only Lipschitz envelopes and odd-alias/negative control fixtures')
if __name__=='__main__':run()
