#!/usr/bin/env python3
"""Independent finite guards for the secular/marked comparison. No native-limit inference."""
import json, math
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad

def ensure(name, actual, expect, tol, out):
    e=abs(actual-expect)
    if e>tol: raise AssertionError((name,actual,expect,e,tol))
    out[name]=float(e)

def finite_cue(N,d,s):
    q=np.exp(-d/N); z=np.exp(-s/N)
    return q**N+(1-q)**2*z*sum(q**(N-1-j)*z**j for j in range(N))/(1-q*z)

def toeplitz(N,d,s):
    A=abs(s-d)/(2*N); B=(s+d)/(2*N); p=np.exp(-B)
    y=(2*np.sinh((B+A)/2)*np.sinh((B-A)/2))/np.sinh(B)
    ids=np.arange(N)
    return np.linalg.det(np.eye(N)-y*p**abs(ids[:,None]-ids[None,:]))

def Fredholm_closed(rho,d,s):
    if s==d:return np.exp(-d*rho)*(1+d*rho/2)
    return (s*s*np.exp(-d*rho)-d*d*np.exp(-s*rho))/(s*s-d*d)

def cycle_ode(Psegments,c=.75,gamma=2.):
    """Exact finite ODE reduction; each segment is (length, PSD Fourier symbol)."""
    r=Psegments[0][1].shape[0]; I=np.eye(r); phi=np.eye(2*r)
    L=0
    for length,P in Psegments:
        M=np.block([[-gamma*I+c*P,c*P],[-c*P,gamma*I-c*P]])
        phi=expm(length*M)@phi;L+=length
    return np.linalg.det(phi[r:,r:])*np.exp(-gamma*L*r)

def main():
    out={}; rng=np.random.default_rng(20261227)
    # Check finite-CUE Green coefficients against Fourier-symbol Toeplitz determinants.
    for N in [1,2,7,31]:
        for d in [.4,1.,2.8]:
            q=np.exp(-d/N)
            k=np.arange(1,math.ceil(60*N/d)+1)
            pm=(1-q)/(1+q)*(q**abs(N-k)-q**(N+k))
            ensure("green_mass_%s_%s"%(N,d),q**N+pm.sum(),1,1e-12,out)
            ensure("green_mean_%s_%s"%(N,d),pm@(k/N),1,1e-12,out)
            for s in [.25,.4,1.,3.,5.6]:
                f=finite_cue(N,d,s)
                ensure("green_toeplitz_%s_%s_%s"%(N,d,s),toeplitz(N,d,s),f,1e-12,out)
                ensure("green_pg_%s_%s_%s"%(N,d,s),q**N+pm@np.exp(-s*k/N),f,1e-12,out)
    # Sine formulas through independent exponential kernel and density integration.
    for rho in [0,.1,.7,1.,3.]:
        O=cycle_ode([(rho,np.eye(1))]);ensure("sine_ode_%s"%rho,O,Fredholm_closed(rho,1,3),1e-13,out)
        for d,s in [(1.,3.),(2.,.7),(1.,1.)]:
            density=lambda t: d/2*(np.exp(-d*abs(t-rho))-np.exp(-d*(t+rho)))
            val=np.exp(-d*rho)+sum(quad(lambda t:np.exp(-s*t)*density(t),a,b)[0] for a,b in [(0,rho),(rho,np.inf)])
            ensure("sine_density_%s_%s_%s"%(rho,d,s),val,Fredholm_closed(rho,d,s),1e-11,out)
    # Non-uniform deterministic input, repeated phase; check both sides of s=d.
    N=7; M=32768
    angles=2*np.pi*np.array([0,0,.24,.31,.52,.71,.89]); lams=np.exp(1j*angles)
    theta=2*np.pi*np.arange(M)/M; circle=np.exp(1j*theta)
    for d in [.7,1.3]:
        def B(w):
            return np.exp(-d/2)*np.prod((1-np.exp(d/(2*N))*w[:,None]*lams)/(1-np.exp(-d/(2*N))*w[:,None]*lams),axis=1)
        coeff=np.fft.fft(B(circle))/M; pm=np.abs(coeff)**2
        ensure("deterministic_mass_%s"%d,pm.sum(),1,1e-12,out)
        ensure("deterministic_mean_%s"%d,pm@(np.arange(M)/N),1,1e-10,out)
        for s in [.35,d,2.4]:
            a=abs(s-d)/(4*np.pi);b=(s+d)/(4*np.pi)
            sin2=np.sin((theta[:,None]+angles[None,:])/2)**2
            F=np.prod((sin2+np.sinh(np.pi*a/N)**2)/(sin2+np.sinh(np.pi*b/N)**2),axis=1)
            ensure("deterministic_lens_%s_%s"%(d,s),np.mean(F),pm@np.exp(-s*np.arange(M)/N),1e-12,out)
    # Nonnormal perturbation with clustered spectrum: compare against explicit derived finite constant.
    U=np.diag(lams); T=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); T/=np.linalg.norm(T,2)
    a=1/(2*np.pi);b=1/np.pi; ra,rb=np.exp(-2*np.pi*np.array([a,b])/N)
    delta=1e-3/N; C=((2*(ra-rb)*np.sinh(np.pi*b/N))/
       (np.sqrt(ra*rb)*np.sinh(np.pi*a/N)*(np.sinh(np.pi*b/N)**2-np.sinh(np.pi*a/N)**2)))
    def hour(A,phase):
        return 2*np.pi*(b-a)-2*(np.linalg.slogdet(np.eye(N)-ra*phase*A)[1]-np.linalg.slogdet(np.eye(N)-rb*phase*A)[1])
    worst=max(abs(hour(U+delta*T,z)-hour(U,z))/(delta*C*hour(U,z)) for z in circle[::200])
    assert 0<worst<1
    # Finite rank and varying-mark categorical adversaries; compare direct transfer determinants.
    pi0=np.diag([1.,0.]); pi1=np.diag([0.,1.]); zero=np.zeros((2,2))
    F=Fredholm_closed(1,1,3)
    split=cycle_ode([(.5,pi0),(.5,pi1)])
    frac=cycle_ode([(2.,.5*pi0)])
    rot=lambda t:np.outer([np.cos(t),np.sin(t)],[np.cos(t),np.sin(t)])
    varying=cycle_ode([(.3,rot(0)),(.4,rot(.7)),(.3,rot(1.3))])
    assert min(split,frac,varying)>F
    eta=[.08,.04,.02,.01]
    gaps=[np.log(cycle_ode([(1-e,pi0),(e,zero),(e,pi0)])/F) for e in eta]
    assert all(0<a<b for a,b in zip(gaps[::-1],gaps[::-1][1:]))
    sharp_ratio=[v/e**2 for e,v in zip(eta,gaps)]
    assert max(sharp_ratio)<1.5*min(sharp_ratio)
    # Stationary comparison counterexamples, no sign claim at the pin.
    clock=finite_cue(1,1,3);poisson=np.exp(-.75)
    assert clock<F<poisson
    print(json.dumps({"max_formula_error": max(out.values()),"guards":len(out),"worst_nonnormal_relative_to_proved_finite_bound":worst,"D_clock":clock,"D_sine":F,"D_poisson":poisson,"D_split_marks":split,"D_fractional":frac,"D_rotating_marks":varying,"sharp_gap_div_eta2":sharp_ratio},indent=2))
if __name__=="__main__":main()

