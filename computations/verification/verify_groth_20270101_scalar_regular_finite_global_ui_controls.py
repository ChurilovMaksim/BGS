#!/usr/bin/env python3
"""Finite controls for scalar-only regular realization.
No formal proof of weak process convergence or uniform integrability."""
import json, math
import numpy as np
from scipy.integrate import quad


def require(pred, context):
    if not pred: raise RuntimeError(f"control failed: {context}")


def kernel(r,x): return x/(r*r+x*x)

def cot_real(n,r,x):
    u=2*math.pi*x/n; v=2*math.pi*r/n
    return (math.pi/n)*math.sin(u)/(math.cosh(v)-math.cos(u))

def cot_derivative(n,r,x):
    u=2*math.pi*x/n; v=2*math.pi*r/n
    return (2*math.pi**2/n**2)*(math.cosh(v)*math.cos(u)-1)/(math.cosh(v)-math.cos(u))**2

def envelope(s,l,d): return s/(s+d) if d<=l else s*(s+l)/(s+d)**2

def smoothed_interval(s,l,x):
    return (math.atan((l-x)/s)+math.atan(x/s))/math.pi


def main():
    rng=np.random.default_rng(20270101); out={}
    # Hard vs smoothed PV difference for finite points, and limiting odd profile
    count=0; err=0.; odd=0.
    for r in [.17,1.,3.,7.]:
        for t in [r,2*r,10*r,100*r]:
            x=rng.uniform(-3*t,3*t,500); x=np.concatenate([x,[-t,t]])
            raw=(np.abs(x)<=t)*kernel(r,x)-(kernel(r,x)-kernel(t,x))
            expected=np.where(np.abs(x)<=t,kernel(t,x),-kernel(r,x)*(t*t-r*r)/(x*x+t*t))
            d=float(np.max(np.abs(raw-expected))); err=max(err,d)
            require(d<3e-13,(r,t,d))
            count+=len(x)
            def profile(u):
                return u/(1+u*u) if abs(u)<=1 else -u*(1-r*r/t**2)/((u*u+r*r/t**2)*(1+u*u))
            val=quad(profile,-np.inf,-1,epsabs=1e-11)[0]+quad(profile,-1,1,epsabs=1e-11)[0]+quad(profile,1,np.inf,epsabs=1e-11)[0]
            odd=max(odd,abs(val));require(abs(val)<1e-12,(r,t,val))
    out['smooth_hard_pv']={'point_cases':count,'max_identity_error':err,'max_odd_integral_error':odd}
    # Soft-to-hard characteristic interval pointwise and exact envelope integral
    count=0; ratio=0.; int_err=0.; bins_ratio=0.
    for l in np.geomspace(1,1e5,53):
        s=math.sqrt(l)
        candidates=np.concatenate([np.linspace(-2*l,3*l,351),[-1e-4,0.,1e-4,l-1e-4,l,l+1e-4],rng.uniform(-5*l,6*l,100)])
        for x in candidates:
            e=abs(float(0<=x<l)-smoothed_interval(s,l,x))
            g=envelope(s,l,abs(x))+envelope(s,l,abs(x-l))
            require(e<=2*g+2e-14,(l,s,x,e,g))
            ratio=max(ratio,e/g); count+=1
        v=quad(lambda d: envelope(s,l,d),0,l,epsabs=1e-8)[0]+quad(lambda u: s*(s+l)/(s+l+u)**2,0,np.inf,epsabs=1e-8)[0]
        exact=s*math.log1p(l/s)+s; int_err=max(int_err,abs(v-exact)/(1+exact))
        require(abs(v-exact)/(1+exact)<5e-8,(l,v,exact))
        # Endpoint distances from bins; estimate finite subset of bins by integral.
        for a in [-.8,.0,.37]:
            center=math.floor(a)
            ss=sum(envelope(s,l,max(0.,j-a,a-j-1)) for j in range(center-300,center+301))
            cap=3+2*exact; bins_ratio=max(bins_ratio,ss/cap)
            require(ss<=cap+1e-10,(l,a,ss,cap))
    out['soft_hard_interval']={'point_cases':count,'max_pointwise_ratio':ratio,'max_envelope_integral_relative_error':int_err,'max_partial_bin_sum_fraction':bins_ratio}
    # Exact floor deletion counts and cyclic wrap. Addition spacing checks.
    count=0; maxerr=0.
    for n in range(2,61):
        for N in range(1,n):
            retain=np.diff(np.floor(np.arange(n+1)*N/n+1e-13).astype(int))
            require(int(retain.sum())==N,(n,N))
            double=np.tile(retain,2)
            for i in [0,n//2,n-1]:
                for length in [0,1,n//3,n-1,n]:
                    e=abs(float(double[i:i+length].sum())-N*length/n)
                    maxerr=max(maxerr,e);require(e<=2+1e-12,(n,N,i,length,e));count+=1
    out['cyclic_exact_count']={'cases':count,'max_floor_error':maxerr}
    # Periodic cot derivative and fixed-to-broad difference. Scaled derivative
    # cap is independent n/r including near antipode, near zero.
    count=0; maxscale=0.; dd=0.; difference=0.
    for n in [5,17,49,121,509,2003]:
        for r in [.3,1.,min(3.,n/2),n/2]:
            if n<2*r: continue
            for u in np.linspace(-.5,.5,301):
                x=n*u
                v=abs(cot_derivative(n,r,x))*(r*r+x*x)
                maxscale=max(maxscale,v); require(v<=10.,(n,r,x,v));count+=1
            for x in [-.4*n,-.03*n,.12*n,.45*n]:
                eps=1e-5*min(r,1.)
                numeric=(cot_real(n,r,x+eps)-cot_real(n,r,x-eps))/(2*eps)
                exact=cot_derivative(n,r,x)
                dd=max(dd,abs(numeric-exact)*(r*r+x*x))
                require(abs(numeric-exact)*(r*r+x*x)<2e-5,(n,r,x,numeric,exact))
            b=.23
            for x in np.linspace(-.5*n,.5*n,123):
                actual=abs(cot_real(n,b,x)-cot_real(n,r,x))
                # Quadratic denominator estimate with absolute universal cap.
                cap=1000*abs(r*r-b*b)*abs(x)/((b*b+x*x)*(r*r+x*x))
                if cap: difference=max(difference,actual/cap)
                require(actual<=cap+1e-12,(n,r,x,actual,cap))
    out['periodic_cot']={'derivative_cases':count,'max_scaled_derivative':maxscale,'max_scaled_fd_error':dd,'max_difference_cap_fraction':difference}
    # Uniform broad coefficient integral after scaling. Compare actual numeric
    # integral on the full half-line with the asserted powers/caps.
    max_a=0.; max_b=0.
    for r in [1.,2.,5.,20.,100.,500.]:
        a=quad(lambda u: (1+r*u)**.75/(r*(1+u*u)),0,np.inf,epsabs=1e-9,limit=250)[0]
        b=quad(lambda u: math.sqrt(1+r*u)*math.log(2+r*u)/(r*(1+u*u)),0,np.inf,epsabs=1e-8,limit=250)[0]
        aa=a*r**.25;bb=b*r**.5/math.log(2+r)
        max_a=max(max_a,aa);max_b=max(max_b,bb);require(aa<20 and bb<20,(r,aa,bb))
    out['broad_height_integral']={'cases':6,'max_sqrt_q_coefficient':max_a,'max_q_coefficient':max_b}
    out['scope']='finite algebra, quadrature, and kernel controls only';out['status']='PASS'
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__': main()
