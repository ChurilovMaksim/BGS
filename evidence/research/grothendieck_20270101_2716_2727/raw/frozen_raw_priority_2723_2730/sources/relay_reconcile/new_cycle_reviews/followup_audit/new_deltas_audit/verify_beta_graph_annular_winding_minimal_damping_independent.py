#!/usr/bin/env python3
"""Independent finite graph-core controls: strict annulus winding, one old
positive damping factor, and outer-root contour. No analytic theorem proof."""
import json, math
import numpy as np


def require(pred, context):
    if not pred: raise RuntimeError(f"control failed: {context}")


def winding(z):
    angles=np.angle(np.roll(z,-1)/z)
    return float(np.sum(angles)/(2*np.pi)),float(np.max(np.abs(angles)))


def main():
    rng=np.random.default_rng(7012027); e0=1.e-5
    annuli=0; base_cases=0; outer_cases=0; max_base=0.; min_real=1.; max_wind=0.; max_numerator_winding_error=0.; max_outer_M=0.; max_step=0.; counts=[]
    for N in [17,41,81,161]:
        for r in [1,2,3,4]:
            for T in [0.,.5,2.0]:
                k=(r+1)//2; b=rng.uniform(.9,2.0,r); a=b*rng.uniform(.4,.8,r)
                center=rng.uniform(-1.5,1.5,r); theta=rng.uniform(-np.pi,np.pi)
                zs=np.exp(-b/N+1j*(theta+center/N));us=np.exp(-a/N+1j*(theta+center/N))
                S=T/N; l=2*S*rng.dirichlet(np.ones(r)); eta=e0*(S+1/N)/r*np.exp(1j*rng.uniform(-np.pi,np.pi,r));
                weight=(1-l[:k].sum())**((N-1)/2)*(1-l[k:].sum())**((N-1)/2)
                def qds(points):
                    p=points[None,:];zz=zs[:,None];uu=us[:,None]
                    q=zz*p/(1-zz*p);d=uu*p/(1-uu*p)-q
                    if k<r:
                        q[k:]=np.conjugate(zs[k:,None])/(p-np.conjugate(zs[k:,None]))
                        d[k:]=np.conjugate(us[k:,None])/(p-np.conjugate(us[k:,None]))-q[k:]
                    return q,d
                def D(points):
                    q,d=qds(points);return 1+l@q+eta@d
                def denominator(points):
                    p=points[None,:]
                    # exact clearing includes every original numerator and denominator
                    upper=np.prod((1-zs[:k,None]*p)*(1-us[:k,None]*p),axis=0)
                    lower=np.prod((p-np.conjugate(zs[k:,None]))*(p-np.conjugate(us[k:,None])),axis=0)
                    return upper*lower
                # Use JUST ONE positive aligned old factor, not full product or duplicate.
                for mode in range(5):
                    if mode==0: old=np.exp(2j*np.pi*np.arange(N)/N)
                    elif mode==1: old=np.repeat(np.exp(-1j*theta),N)
                    elif mode==2: old=np.exp(-1j*theta+1j*rng.uniform(-.7,.7,N)/N)
                    elif mode==3: old=np.exp(1j*rng.uniform(-np.pi,np.pi,N))
                    else: old=np.exp(1j*rng.uniform(-np.pi,np.pi,N));old[:N//3]=np.exp(-1j*(theta+center[-1]/N))
                    Q0=math.exp(-(b[0]-a[0]))*np.prod(np.abs((1-us[0]*old)/(1-zs[0]*old))**2)
                    q=Q0*weight/np.prod(D(old));max_base=max(max_base,float(abs(q)));require(abs(q)<=2+1e-11,(N,r,T,mode,q));base_cases+=1
                for Y in [-min(a)/2,0.,min(a)/2]:
                    points=np.exp(Y/N+1j*np.linspace(0,2*np.pi,8192,endpoint=False)); val=D(points)
                    mr=float(np.min(val.real));min_real=min(min_real,mr);require(mr>0.,(N,r,T,Y,mr))
                    d=denominator(points);num=val*d
                    wd,sd=winding(d);wn,sn=winding(num);wval,sv=winding(val)
                    expected=2*(r-k)
                    require(abs(wd-expected)<1e-9 and abs(wn-expected)<1e-9 and abs(wval)<1e-9,(N,r,T,Y,wd,wn,wval,expected))
                    max_step=max(max_step,sd,sn,sv); max_wind=max(max_wind,abs(wval));max_numerator_winding_error=max(max_numerator_winding_error,abs(wn-expected));annuli+=1
                # Entire outer small circle includes all cleared poles; Rouché
                # via D close to 1 is the actual algebraic count criterion.
                p0=np.exp(-1j*theta); p=p0+(50*(T+1)/N)*np.exp(1j*np.linspace(0,2*np.pi,4096,endpoint=False)); vals=D(p)
                outer_M=float(np.max(np.abs(vals-1)));max_outer_M=max(max_outer_M,outer_M);require(outer_M<.5,(N,r,T,outer_M))
                wd,sd=winding(denominator(p));wn,sn=winding(vals*denominator(p));require(abs(wd-2*r)<1e-8 and abs(wn-2*r)<1e-8,(N,r,T,wd,wn))
                outer_cases+=1; max_step=max(max_step,sd,sn)
    # Winding controls sample enough that every successive relative angle remains <π/2.
    require(max_step<np.pi/2,max_step)
    out={'status':'PASS','scope':'finite actual rational D(p) / one positive prefactor / contour argument controls only','annulus_contours':annuli,'annulus_points':annuli*8192,'minimum_annulus_real_part':min_real,'max_D_winding_error':max_wind,'max_numerator_winding_error':max_numerator_winding_error,'minimal_damping_cases':base_cases,'max_weighted_base_modulus':max_base,'outer_contours':outer_cases,'outer_pole_and_numerator_degree_verified':True,'max_outer_D_minus_one':max_outer_M,'max_contour_arg_step':max_step}
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__': main()
