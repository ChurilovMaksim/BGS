"""Independent finite tests for exact circular contour, complex signed recovery, and a confluent cluster obstruction."""
import math, json, cmath
from collections import Counter
import numpy as np
from scipy.integrate import quad
C=Counter();E={};ng=0
def ck(k,v):
    if not v:raise ArithmeticError(k)
    C[k]+=1
def err(k,x,t):
    e=float(abs(x));E[k]=max(e,E.get(k,0));ck(k,e<t)
pi=math.pi;rng=np.random.default_rng(34951)
# Compute the RECTANGLE integral itself rather than sampling author's saddles.
# RHS includes every heat winding (via Fourier evaluation on both contour lines).
for nodes in [np.array([.17,2.1,4.4]),np.array([.1,.22,1.31,3.8,5.22]),np.array([.18,1.3,1.34,2.31,3.68,4.71,5.94])]:
    N=len(nodes);L=(N-1)//2;ell=np.arange(-L,L+1);V=np.exp(1j*ell[:,None]*nodes[None,:]);cut=145;mm=np.arange(-cut,cut+1)
    for t,b in [(.65,.39),(.96,.54)]:
        base=2*pi*np.arange(2048)/2048+.087
        def Q(z,phi):
            z=np.asarray(z)
            return (np.exp(1j*(z[...,None]-phi)*mm)*np.exp(-t*mm*mm/(2*N))).sum(axis=-1)
        for phi in [.031,2.42]:
            qw=Q(nodes,phi)
            # Directly check heat normalization with periodized Gaussian at nodes.
            qa=np.sqrt(2*pi*N/t)*np.exp(-N*(phi-nodes[:,None]+2*pi*np.arange(-5,6))**2/(2*t)).sum(axis=1)
            err('heat_Poisson_actual_nodes',np.max(abs(qa-qw)),1e-12)
            for x in [.081,1.63]:
                for y in [0,.37*b,-.51*b,b+.27,-b-.24]:
                    u=x+1j*y
                    Vlag=np.linalg.solve(V,np.exp(1j*ell*u)); lhs=Vlag@qw
                    Pu=np.prod(2*np.sin((u-nodes)/2));terms=[]
                    for h in [-b,b]:
                        z=base+1j*h;Pz=np.prod(2*np.sin((z[:,None]-nodes[None,:])/2),axis=1)
                        integrand=Q(z,phi)*Pu/(2*np.sin((u-z)/2)*Pz)
                        terms.append(np.mean(integrand)/1j)
                    dint=terms[0]-terms[1]
                    extra=Q(u,phi) if abs(y)<b else 0
                    err('exact_two_complex_contours_plus_crossing_residue',(dint+extra-lhs)/max(1,abs(lhs)),1.0e-8)
                    if abs(y)<b and abs(extra)>.001:
                        ck('omitting_pole_is_false',abs(dint-lhs)>.0009)
                        ck('reversing_crossing_sign_is_false',abs(dint-extra-lhs)>.0019)
                    # Numeric backwards heat against the actual finite Fourier basis; displaced real contour.
                    c=x+.14; yy,weights=np.polynomial.hermite.hermgauss(46)
                    vv=c+1j*np.sqrt(2*t/N)*yy
                    wave=np.exp(1j*vv[:,None]*ell[None,:])
                    integral=(weights*np.exp(N*(c-x)**2/(2*t)+1j*np.sqrt(2*N/t)*(c-x)*yy))@wave/np.sqrt(pi)
                    err('backwards_heat_displaced_real_line',np.max(abs(integral-np.exp(t*ell**2/(2*N)+1j*x*ell))),3e-13)
# Test (1) with independently computed positive/negative harmonic transforms. Complex asymmetry necessary.
M=8192;grid=2*pi*np.arange(M)/M
for N in [11,25,53]:
    a=rng.uniform(-pi,pi,N);a[:3]=1.7
    g=.14;w=np.exp(-g+1j*(grid[:,None]-a[None,:]))
    h=np.real((1+w)/(1-w)).mean(axis=1)-1
    for s in [.031,.16,.53]:
        for x in [-2.4,-.23,.56,1.71,4.76]:
            u=np.exp(-s+1j*(x-grid));ker=(1+u)/(1-u)
            pa=np.mean(ker*np.maximum(h,0));mi=np.mean(ker*np.maximum(-h,0))
            v=np.exp(-(s+g)+1j*(x-a));F=np.mean((1+v)/(1-v))-1
            err('signed_half_fields_recover_complex_not_real',pa-mi-F,3e-14)
            if abs(F.imag)>.07:ck('discarding_imaginary_part_fails',abs(pa.real-mi.real-F)>.069)
# Repeated equally spaced clusters on true circle incl coincident eigenangles, explicit common-origin Poisson law.
# Read out mass discrepancy by integrated L1, not second counts or saddle assumptions.
for k,l in [(3,125),(5,47),(13,19),(37,5)]:
    N=k*l
    nodes=2*pi*np.arange(k)/k
    for y in [.012,.071,.34,1.17,3.6,8.0]:
        g=y/k;level=np.arccos(np.exp(-y))
        ref=(2/pi)*(2*np.arctan(np.tanh(y/2)**-1*np.tan(level/2))-level)
        def density(a):return float((np.sinh(g)/(np.cosh(g)-np.cos(a-nodes))).mean())
        for a in [.004,.065,.37,1.1,2.4]:
            err('confluent_comb_true_unfolded_Poisson',density(a)-np.sinh(y)/(np.cosh(y)-np.cos(k*a)),1.5e-7)
        val=(k/pi)*quad(lambda x:abs(density(x)-1),0,pi/k,points=[level/k],epsabs=4e-10)[0]
        err('rare_clusters_one_scale_absolute_error',val-ref,2.0e-8)
        if y<.1:ck('divergent_age_alone_not_uniform_density',ref>1.50)
        if y>7: ck('after_wide_smoothing_recovers_density',ref<.002)
print(json.dumps({'controls':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(sorted(E.items())),'scope':'finite actual alternating residue signs, full Herglotz comparison and quantifiable clustered arrays; no finite test proves local universality'},indent=2,sort_keys=True))
