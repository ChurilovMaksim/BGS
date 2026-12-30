#!/usr/bin/env python3
"""Independent root check of 7b527793: all-atom Herglotz source, radial roots & inverse-series energy.
Uses numerical orbit-free positive kernel; not an asymptotic proof or full heated law replay.
"""
import numpy as np, json, math
rng=np.random.default_rng(20261230)
max_root=max_convex=max_mass=max_mean=max_laplace=0.0
point_count=laplace_count=0

def root(N,phase,weight,radial,b,k,angle):
    # Full positive Herglotz source; radial shift (possibly zero), using stable cosh-cos formula.
    cc=2*np.sin((angle[:,None]-phase[None,:])/2)**2
    lo=np.full(angle.size,b)
    hi=np.full(angle.size,b+k/np.tanh(b/(2*N)))
    for _ in range(60):
        x=(lo+hi)/2
        y=(x[:,None]+radial[None,:])/N
        P=np.sinh(y)/(2*np.sinh(y/2)**2+cc)
        f=x-b-k*(P@weight)
        lo=np.where(f<0,x,lo); hi=np.where(f>=0,x,hi)
    return (lo+hi)/2

def coefficients(N,phase,weight,radial,k,P):
    # Direct circular Cauchy quadrature for each diagonal c_p, independently of Lagrange inversion.
    K=8192; angle=np.arange(K)*2*np.pi/K
    r=np.exp(-1/(4*P)); z=r*np.exp(1j*angle)
    lam=np.exp(-radial/N-1j*phase)
    C=((1+z[:,None]*lam)/(1-z[:,None]*lam))@weight
    out=[]
    for p in range(1,P+1):
        c=np.mean(np.exp(-(k*p/N)*C-1j*p*angle))*r**(-p)
        out.append(c)
    return np.asarray(out)

for i in range(48):
    N=[3,5,7,11,41,97][i%6]; q=[1,2,4,8][i%4]
    phase=rng.uniform(-np.pi,np.pi,q)
    if i%5==0: phase=0.0001*np.arange(q)
    weight=rng.dirichlet(np.ones(q)); radial=rng.uniform(0.02,2,q)
    b=10**rng.uniform(-1,1); k=10**rng.uniform(-1,0.5); h=k*10**rng.uniform(-5,0)
    angle=np.r_[rng.uniform(-np.pi,np.pi,128),phase,np.zeros(1)]
    x0=root(N,phase,weight,radial,b,k,angle)
    x1=root(N,phase,weight,radial,b,k+h,angle)
    x2=root(N,phase,weight,radial,2*b,2*k,angle)
    xr=root(N,phase,weight,radial,b*(1+h/k),k+h,angle)
    scale=np.sqrt(h/k)*x2
    max_root=max(max_root,float(np.max((x1-x0)/scale)))
    max_convex=max(max_convex,float(np.max((xr*xr-x0*x0)/((h/k)*(x2*x2-x0*x0)))))
    assert np.all(x1>=x0-1e-10) and np.all(x1-x0<=scale+2e-10)
    assert np.all(xr*xr-x0*x0<=(h/k)*(x2*x2-x0*x0)+1e-8)
    point_count+=angle.size*4
    # independent angular quadrature root mass (smooth positive b)
    ang=np.arange(4096)*2*np.pi/4096
    ax=root(N,phase,weight,radial,b,k,ang).mean()
    ay=root(N,phase,weight,radial,b,k+h,ang).mean()
    iz=2*(b+k-ax); iy=2*(b+k+h-ay)
    assert iz>=-1e-8 and iz<=2*k+1e-8 and ax<=b+k+1e-8
    max_mass=max(max_mass,iz/(2*k))
    bound=2*h+4*(b+k)*math.sqrt(h/k)
    assert abs(iy-iz)<=bound+1e-8
    max_mean=max(max_mean,abs(iy-iz)/bound)
    # direct series coefficient verification on smaller N stable contours & exponential tail bound
    if i<12:
        N=[3,5,7][i%3]; b=1.5+0.5*(i%2); k=0.5+0.1*(i%3); radial=np.maximum(radial,0.4)
        P=120; cs=coefficients(N,phase,weight,radial,k,P)
        n=np.arange(1,P+1); trial=float(np.sum(N/n*np.abs(cs)**2*np.exp(-2*b*n/N)))
        ref=2*(b+k-root(N,phase,weight,radial,b,k,ang).mean())
        # omitted positive weighted mass ≤2k gives exponential tail at cutoff.
        tail=2*k*math.exp(-2*b*(P+1)/N)
        residual=abs(ref-trial)
        assert residual<=tail+3e-9,(i,ref,trial,residual,tail)
        max_laplace=max(max_laplace,residual);laplace_count+=1
print(json.dumps(dict(source='7b52779341081ed1b7d6d7e387919aeab8e76f2d203182e8d921e7de01a7d927',pointwise_root_checks=point_count,angle_mean_cases=48,direct_cauchy_coefficient_identity_cases=laplace_count,max_root_ratio=max_root,max_convex_chord_ratio=max_convex,max_I_mass_ratio=max_mass,max_Laplace_modulus_ratio=max_mean,max_direct_identity_abs_error=max_laplace,result='PASS'),indent=2))
