#!/usr/bin/env python3
"""Finite constituent checks: nonprojection symbol cubic Ward, quantile
monotonicity, transport stability and optimal gap exponent."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json
import numpy as np
import scipy.integrate as si
from fractions import Fraction as Q
rng=np.random.default_rng(413348)

def g(a,h,d):return np.exp(-2*a*d)*(1+1/a+d-2*h)
def gp(a,h,d):return -np.exp(-2*a*d)*(1+2*a*(1+d-2*h))

def exact_small_transport():
    controls=0
    for _ in range(1200):
        n=int(rng.integers(2,12));raw=[int(x) for x in rng.integers(1,10,size=n)];w=[Q(x,sum(raw)) for x in raw]
        gaps=sorted([Q(int(x),7) for x in rng.integers(-20,21,size=n)])
        J=sum(w[i]*w[j]*min(gaps[j]-gaps[i],Q(1)) for i in range(n) for j in range(i+1,n))
        S=Q(0);median=0
        for i in range(n):
            S+=w[i]
            if S>=Q(1,2):median=i;break
        D=sum(w[i]*min(abs(gaps[i]-gaps[median]),Q(1)) for i in range(n))
        assert D<=4*J;controls+=1
    return controls

def quadrature_symbol():
    # Piecewise-linear quantiles with arbitrary nonprojection slopes and gaps.
    # Independent ordered-integral quadrature, and direct triple sum over
    # frequency integration points, which converges as grid increases.
    cases=direct=mono=0;worst=0.
    for _ in range(22):
        n=int(rng.integers(1,6));w=rng.random(n);w/=sum(w);slopes=1+rng.random(n)*2;gaps=rng.random(n-1)*.5
        starts=np.concatenate(([0],np.cumsum(w*slopes)[:-1]+np.cumsum(gaps)))
        us=np.concatenate(([0],np.cumsum(w)))
        a=rng.uniform(.25,3)
        qx,qw=np.polynomial.legendre.leggauss(40)
        U=np.concatenate([us[j]+w[j]*(qx+1)/2 for j in range(n)])
        X=np.concatenate([starts[j]+slopes[j]*w[j]*(qx+1)/2 for j in range(n)])
        W=np.concatenate([w[j]*qw/2 for j in range(n)])
        dx=np.abs(X[:,None]-X[None,:]);dh=np.abs(U[:,None]-U[None,:]);mask=np.triu(np.ones_like(dx,dtype=bool),k=1)
        assert np.all(dx>=dh-1e-14)
        # All pairwise quantile gaps respect the pointwise monotone integrand.
        assert np.all(g(a,dh,dh)>=g(a,dh,dx)-1e-13);mono+=np.count_nonzero(mask)
        T2=np.sum(W[:,None]*W[None,:]*np.exp(-2*a*dx))
        T21=np.sum(W[:,None]*W[None,:]*np.exp(-2*a*dx)*(dx+1/a))
        # Discrete weighted triple sum over ordered extremes INCLUDING ties.
        T3=float(np.sum(W**3));cum=np.cumsum(W)
        for i in range(len(X)):
            j=np.arange(i+1,len(X));q=np.exp(-2*a*(X[j]-X[i]));middle=cum[j]-W[j]-cum[i]
            T3+=np.sum(q*W[i]*W[j]*(3*(W[i]+W[j])+6*middle))
        moment=1+3/a+3/(2*a*a)-3*T2-3*T21+2*T3
        shift=np.sum(W[:,None]*W[None,:]*np.where(mask,g(a,dh,dh)-g(a,dh,dx),0))*6
        ref=1+3/(2*a*a);err=abs(moment-ref-shift)
        # Check coarse direct quadrature as well as a segment-split accurate
        # independent physical-coordinate integration of T2,T21,T3.
        assert err<.007*max(1,ref) and shift>=-1e-11
        totals=np.zeros(3);goodshift=0.
        for ii in range(n):
            for jj in range(ii,n):
                lo=starts[ii];hi=lo+w[ii]*slopes[ii];z0=starts[jj];z1=z0+w[jj]*slopes[jj]
                def physical_at(x):
                    def integr(z):
                        dist=z-x;mass=us[jj]+(z-z0)/slopes[jj]-us[ii]-(x-lo)/slopes[ii]
                        q=np.exp(-2*a*dist)/(slopes[ii]*slopes[jj]);return q*np.array([2,2*(dist+1/a),6*mass])
                    return si.quad_vec(integr,x if ii==jj else z0,z1,epsabs=1e-11)[0]
                totals+=si.quad_vec(physical_at,lo,hi,epsabs=1e-11)[0]
                def qu(v,u):
                    dist=z0+slopes[jj]*(v-us[jj])-lo-slopes[ii]*(u-us[ii]);h=v-u
                    return g(a,h,h)-g(a,h,dist)
                goodshift+=6*si.dblquad(qu,us[ii],us[ii+1],lambda u: u if ii==jj else us[jj],lambda u:us[jj+1],epsabs=1e-11)[0]
        exactmoment=1+3/a+3/(2*a*a)-3*totals[0]-3*totals[1]+2*totals[2]
        err=abs(exactmoment-ref-goodshift);worst=max(worst,err)
        assert err<1e-10 and goodshift>=-1e-10;direct+=1
        # Midpoint displacement and transport control as an exact discrete sum.
        A=X-U;A0=np.interp(.5,U,A);J=np.sum(W[:,None]*W[None,:]*np.minimum(np.maximum(A[None,:]-A[:,None],0),1))
        c=3*np.exp(-2*a)*(-np.expm1(-2*a))/a
        assert shift>=c*J-1e-12;cases+=1
    return cases,direct,mono,worst

def intervals_and_sharpness():
    vals=0;sharp=0
    for a in (.12,.4,1,2.7,7):
        h=si.quad(lambda u:(1-u)*g(a,u,u),0,1,epsabs=1e-12)[0]
        assert abs(h-1/(2*a))<1e-12;vals+=1
        # Exact two-component symbol gap cost from one rectangular quantile pair region.
        f=[]
        for e in (.02,.01,.004,.0015,.0006):
            D=6*si.dblquad(lambda v,u:g(a,v-u,v-u)-g(a,v-u,v-u+e),0,1-e,lambda u:1-e,lambda u:1,epsabs=1e-12)[0]
            assert D>0;f.append(D/(e*e));sharp+=1
        assert max(f)/min(f)<3
    return vals,sharp

def periodic_nonprojection():
    cases=grouped=0
    for a in (.5,1.3,3):
        for rho in (1.,.5,.25):
            # phi=rho on [0,1/rho] has unit total frequency density.
            ref=1+6*si.quad(lambda h:(1-h)*(g(a,h,h)-g(a,h,h/rho)),0,1)[0]+3/(2*a*a)
            if rho==1:assert abs(ref-(1+3/(2*a*a)))<1e-10
            else:assert ref>1+3/(2*a*a)
            for T in (10,30,100):
                n=int(T/rho);phi=np.full(n,rho);assert abs(sum(phi)/T-1)<1e-12
                j=np.arange(n);D=abs(j[:,None]-j[None,:])/T;q=np.exp(-2*a*D)
                T2=np.sum(q*phi[:,None]*phi[None,:])/T**2
                coeff=1/T+2/(T*np.expm1(2*a/T))
                T21=np.sum(q*(D+coeff)*phi[:,None]*phi[None,:])/T**2
                T3=sum(phi**3);cum=np.cumsum(phi)
                for i in range(n):
                    v=np.arange(i+1,n);p=np.exp(-2*a*(v-i)/T);middle=cum[v]-phi[v]-cum[i]
                    T3+=np.sum(p*phi[i]*phi[v]*(3*(phi[i]+phi[v])+6*middle))
                T3/=T**3
                if n<=40:
                    rr=np.maximum(np.maximum(j[:,None,None],j[None,:,None]),j[None,None,:])-np.minimum(np.minimum(j[:,None,None],j[None,:,None]),j[None,None,:])
                    tri=np.sum(np.exp(-2*a*rr/T)*phi[:,None,None]*phi[None,:,None]*phi[None,None,:])/T**3
                    assert abs(tri-T3)<1e-12;grouped+=1
                r=np.exp(-a/T);int2=(1+2*r*r/(1-r*r))/T;int3=(1+6*r*r/(1-r*r)**2)/T**2
                result=1+3*int2+int3-3*T2-3*T21+2*T3
                assert abs(result-ref)<.03*max(1,ref);cases+=1
    return cases,grouped

if __name__=='__main__':
    a=exact_small_transport();b,c,d,e=quadrature_symbol();f,sharp=intervals_and_sharpness();h,i=periodic_nonprojection()
    print(json.dumps({'status':'PASS','exact_rational_median_transport_checks':a,'random_nonprojection_symbols':b,
        'direct_three_loop_quadratures':c,'pairwise_monotone_quantile_checks':int(d),'max_integral_quadrature_error':e,
        'interval_exact_integral_checks':f,'quadratic_stability_sharpness_checks':sharp,'periodic_nonprojection_cubic_checks':h,
        'direct_discrete_triple_tie_checks':i,'scope':'finite/reference algebra; no physical native limit assumed'},indent=2,sort_keys=True))
