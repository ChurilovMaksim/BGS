"""Finite independent tests of unfolded free-density graph, genuine nonflat saddle and vacuum bin cut."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import pi
import json
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(7465210)

def H(a,z):
    n=len(a);q=np.exp(2j*pi*(z-a)/n)
    return 1j*pi/n*np.sum((1+q)/(1-q))
def Hp(a,z):
    n=len(a);q=np.exp(2j*pi*(z-a)/n)
    return -4*(pi/n)**2*np.sum(q/(1-q)**2)
def height(a,s,u):
    n=len(a);r=np.sin(pi*(u-a)/n)
    if np.min(np.abs(r))>1.e-9 and float(np.sum((pi/n/r)**2))<=1/s:return 0.
    f=lambda b:H(a,u+1j*b).imag/b-1/s
    b0=1.e-8
    if f(b0)<=0:return 0.
    return brentq(f,b0,8*(n+s+1),xtol=5.e-13)
def curve(a,s,u):
    b=height(a,s,u);v=H(a,u+1j*b);return u-s*v.real,b

def saddle():
    graph=jacs=losses=nonflat=0;worst=0.;jacworst=0.
    for n in (11,23,41):
        starts=(np.r_[np.zeros(n//2),np.linspace(.01,.08,n-n//2)],
                np.r_[np.linspace(0,.1,n//3),np.linspace(.45*n,.46*n,n-n//3)],
                np.sort(rng.uniform(0,n,n)))
        for a in starts:
            for s in (.05,.7,2.1,n/3):
                grid=n*(np.arange(60)+.437)/60
                cb=np.array([curve(a,s,u) for u in grid]);nextval=curve(a,s,grid[0]+n)
                assert np.min(np.diff(np.r_[cb[:,0],nextval[0]]))>-1.e-8
                assert abs(nextval[0]-cb[0,0]-n)<1.e-7;graph+=len(grid)
                for u,(x,b) in zip(grid[::2],cb[::2]):
                    if b<.04:continue
                    z=u+1j*b;J=1-s*Hp(a,z);assert J.real>0
                    assert abs(z-s*H(a,z)-x)<1.e-7
                    # Exact normalized derivative formula; no assumption
                    # that sH'_0 is small as in a flat-bulk proof.
                    e=1.e-5
                    numeric=(curve(a,s,u+e)[0]-curve(a,s,u-e)[0])/(2*e)
                    jacerr=abs(numeric-abs(J)**2/J.real)/max(1.,abs(J)**2/J.real)
                    assert jacerr<2.e-5;jacworst=max(jacworst,jacerr);jacs+=1
                    nonflat+=int(abs(s*Hp(a,z))>.1)
                    # Direct finite trigonometric vertical action difference
                    # versus absolutely convergent summed log(1+v)-v lift.
                    lifts=(a[None,:]+n*np.arange(-240,241)[:,None]).ravel()
                    d2=(u-lifts)**2+b*b
                    for y in (.2*b,.85*b,1.08*b,1.9*b):
                        a0=2*np.real(np.cos(2*pi*(u-a)/n))
                        # Stable sine ratio (all y positive).
                        lF=lambda yy:.5*np.sum(np.log(np.sin(pi*(u-a)/n)**2+np.sinh(pi*yy/n)**2))
                        exact=(b*b-y*y)/(2*s)+lF(y)-lF(b)
                        v=(y*y-b*b)/d2
                        stack=.5*np.sum(np.log1p(v)-v)
                        err=abs(exact-stack)
                        assert exact<-1.e-13 and err<2.e-5*(1+abs(exact));worst=max(worst,err);losses+=1
    assert nonflat>0
    return dict(boundary_graph_samples=graph,saddle_jacobians=jacs,non_flat_saddles=nonflat,vertical_exact_log_loss_controls=losses,max_finite_lift_truncation_error=worst,max_sensitivity_jacobian_relative_error=jacworst)

def viscosity():
    caps=freecaps=0;worst=0.;worstfoot=0.
    for n in (3,7,13):
        for a in (np.zeros(n),np.arange(n)*.37,np.arange(n)):
            # Use ordinary complex polynomial from unit roots, then exact
            # heat exponent per degree; no root finder at any heat age.
            c=np.poly(np.exp(2j*pi*a/n));j=np.arange(n,-1,-1)
            def Hm(t,z):
                w=np.exp(2j*pi*z/n);b=c*np.exp(-2*pi*pi*t*j*(n-j)/n**2)
                # F(z)=const exp(-i*pi*z) P(e^(2*pi*i*z/N)).
                return 1j*pi-(2j*pi/n)*w*np.polyval(np.polyder(b),w)/np.polyval(b,w)
            for s in (.13,.7,2.,4.7):
                for x in (.12*n,.37*n,.89*n):
                    y=np.sqrt(9*s+1.);z=x+1j*y
                    sol=solve_ivp(lambda t,w:-np.array([Hm(t,w[0])]),[s,0],np.array([z]),method='DOP853',rtol=3e-11,atol=2e-12)
                    assert sol.success
                    w=sol.y[0,-1];f0=H(a,w);fs=Hm(s,z);z2=w-s*f0
                    err=abs(f0-fs);foot=abs(z2-z)
                    assert err<=1/y+2.e-8 and foot<=s/y+2.e-8
                    caps+=1;worst=max(worst,err*y);worstfoot=max(worstfoot,foot*y/s)
                    # Separately solve the free fixed point by damped
                    # iteration independent of the characteristic endpoint.
                    u=z+1j*pi*s
                    for _ in range(500):
                        nxt=(u+z+s*H(a,u))/2
                        if abs(nxt-u)<1.e-10:break
                        u=nxt
                    assert abs(u-z-s*H(a,u))<1.e-7
                    hf=H(a,u)
                    assert abs(hf-fs)<=1/y+4*s*hf.imag/y**2+1.e-8;freecaps+=1
    return dict(exact_characteristic_sign_controls=caps,free_vs_mean_transform_controls=freecaps,max_1_over_y_normalized_path_variation=worst,max_s_over_y_normalized_foot_drift=worstfoot)

def vacua():
    cases=nontrivial=0;max_ratio=0.
    for n in (33,79,141):
        for a0 in (np.zeros(n),np.r_[np.zeros(n//2),np.full(n-n//2,n*.73)],np.sort(rng.uniform(0,n,n))):
            a=np.asarray(a0);centers=n*(np.arange(16001)+.217)/16001
            d=np.abs(np.remainder(a[None,:]-centers[:,None]+n/2,n)-n/2)
            for eta in (2.,5.,8.):
                density=np.array([H(a,x+1j*eta).imag/pi for x in centers]);assert np.min(density)>=0
                for eps in (.003,.01,.03,.1,.2):
                    for R in (.2,.5,1.):
                        visible=(d.min(axis=1)<=R)
                        joint=float(np.mean((density<=3*eps)&visible))
                        assert joint<=(60*pi*R*eps)+2.e-4
                        if joint>0:nontrivial+=1;max_ratio=max(max_ratio,joint/(R*eps))
                        cases+=1
    return dict(positive_poisson_low_density_vacuum_controls=cases,nonempty_low_density_adverse_cases=nontrivial,max_joint_over_R_epsilon=max_ratio)

if __name__=='__main__':print(json.dumps({'nonflat_saddle':saddle(),'viscosity':viscosity(),'vacuum':vacua()},sort_keys=True,indent=2))
