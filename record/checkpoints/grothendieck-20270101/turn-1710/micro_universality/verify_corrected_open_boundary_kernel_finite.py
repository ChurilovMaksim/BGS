#!/usr/bin/env python3
"""Finite analytic-kernel controls only; no physical Anosov/packet norm or completion proof."""
import json, math
import numpy as np
from random import Random
from fractions import Fraction as F

rng=Random(1701)
def require(cond,ctx):
    if not cond: raise ArithmeticError(ctx)

def raw_zak(N,a,b,sigma,vartheta,x,y):
    # Direct guiding-basis Zak double sum on sufficiently wide integer masks.
    q,p=x; qp,pp=y; pref=(2*a*N)**.25
    def phi(s):
        return pref*np.exp(-np.pi*N*(a+1j*b)*(s-sigma)**2+1j*N*vartheta*(s-sigma/2))
    ans=0j
    for r in range(N):
        n=np.arange(-30*N+r,31*N+r,N)
        f=np.sum(phi(p-n/N)*np.exp(2j*np.pi*n*q))
        g=np.sum(phi(pp-n/N)*np.exp(2j*np.pi*n*qp))
        ans+=f*np.conj(g)
    return ans*np.exp(-1j*np.pi*N*q*p+1j*np.pi*N*qp*pp)

def folded(N,a,b,sigma,vartheta,x,y):
    q,p=x; qp,pp=y
    k,l=np.mgrid[-18:19,-18:19]
    dp=p-pp+k; dq=q-qp-l
    G=a*dp**2+(dq+b*dp)**2/a
    chord=np.exp(1j*np.pi*N*((pp-k)*q-(qp+l)*p))
    deck=np.exp(1j*np.pi*N*(-l*pp-k*qp+k*l))
    modulation=np.exp(1j*N*(vartheta*dp-2*np.pi*sigma*dq))
    return np.sum(N*np.exp(-np.pi*N/2*G)*chord*deck*modulation)

zak_cases=0; max_zak=0.
for N in (3,5,7,9,13,17):
    for _ in range(25):
        a,b=rng.uniform(.35,2.4),rng.uniform(-1.5,1.5)
        sigma,vartheta=rng.uniform(-2.2,2.2),rng.uniform(-3.2,3.2)
        x=(rng.uniform(-1.5,1.5),rng.uniform(-1.5,1.5))
        y=(rng.uniform(-1.5,1.5),rng.uniform(-1.5,1.5))
        z,r=raw_zak(N,a,b,sigma,vartheta,x,y),folded(N,a,b,sigma,vartheta,x,y)
        e=abs(z-r)/N
        require(e<3e-11,("Zak",N,a,b,sigma,vartheta,x,y,e))
        max_zak=max(max_zak,e);zak_cases+=1

# Exact magnetic chord derivative cancellation on a polynomial curved unstable graph.
def point(t,a,b,c):return (t,a+b*t+c*t*t)
def deriv(t,b,c):return (F(1),b+2*c*t)
def wedge(x,y):return x[0]*y[1]-x[1]*y[0]
phase_cases=0
for _ in range(800):
    t,s=F(rng.randrange(-20,21),13),F(rng.randrange(-20,21),17)
    a,b,c=(F(rng.randrange(-20,21),23) for j in range(3))
    n=(F(rng.randrange(-5,6)),F(rng.randrange(-5,6)))
    x,y=point(t,a,b,c),point(s,a,b,c)
    dy=deriv(t,b,c)
    deck_y=(y[0]+n[0],y[1]+n[1])
    lhs=wedge(x,dy)-wedge(deck_y,dy)
    delta=(x[0]-deck_y[0],x[1]-deck_y[1])
    require(lhs==wedge(delta,dy),("parallel phase",t,s,n))
    phase_cases+=1

# Curved leaf contour check with exact ordinary parallel phase and Gaussian taper.
def curved_pair_integral(N,delta,b,p,q,shift):
    # All arguments on lifted plane; exact analytic leaf Γ(t)=(t,b sin t).
    R=8*delta
    grid=np.linspace(-R,R,801)
    dt=grid[1]-grid[0]
    t=grid[:,None]+1j*shift/math.sqrt(N); s=grid[None,:]
    u=t-s; v=b*(np.sin(t)-np.sin(s))
    A=lambda z:b*(z*np.sin(z)+2*np.cos(z)-2)
    chord=s*b*np.sin(t)-t*b*np.sin(s)
    phase=np.exp(1j*np.pi*N*(A(t)-A(s)-chord))
    gauss=np.exp(-np.pi*N/2*(u*u+v*v))
    mod=np.exp(1j*math.sqrt(2*np.pi*N)*(p*u+q*v))
    taper=np.exp(-(t*t+s*s)/(2*delta*delta))
    return N*np.sum(phase*gauss*mod*taper)*dt*dt

contour_cases=0; max_contour=0.
for N in (64,256,1024,4096):
    for b in (-.001,.001,.006):
        delta=N**(-1/8)/4
        for p,q in ((2.,1.),(-2.,-1.),(3.,4.)):
            u=curved_pair_integral(N,delta,b,p,q,0.)
            v=curved_pair_integral(N,delta,b,p,q,1.5 if p>0 else -1.5)
            # Finite quadrature and finite 8δ endpoints; contour comparison
            # tests numerical gauge cancellation, not rigorous infinite integration.
            err=abs(u-v)/(math.sqrt(N)*delta)
            require(err<5e-7,("contour",N,b,p,q,err))
            max_contour=max(max_contour,err);contour_cases+=1
# Exact stable-dual vertical Jacobian cancellation for arbitrary rational slopes.
jac_cases=0
for _ in range(800):
    su=F(rng.randrange(-9,10),100);ss=F(rng.randrange(-9,10),100)
    L=F(rng.randrange(5,200)); scalar=F(rng.randrange(1,100),rng.randrange(1,100))
    J=1-su*ss
    jac=L*J
    require(scalar*J/jac==scalar/L,("vertical Jacobian",su,ss,L))
    jac_cases+=1

# Exact finite exponent choices for lag and analytic cutoff scales.
expo_cases=0
for K in range(2,31):
    eps=F(1,100*K);a=F(3,4);zeta=F(1,100)
    H=a+2*eps*K+zeta
    require(H<1-2*eps,("Gaussian leakage dominates missing length",K))
    require(2*a-1-2*eps>0,("extra true arc capacity",K))
    expo_cases+=2

print(json.dumps({
 "status":"PASS","folded_Zak_kernel_cases":zak_cases,"max_Zak_error_over_N":round(max_zak,15),
 "parallel_phase_exact_rational_checks":phase_cases,"curved_leaf_contour_finite_quadrature_cases":contour_cases,
 "max_contour_error_over_sqrtN_delta":round(max_contour,12),
 "vertical_intersection_exact_rational_checks":jac_cases,"lag_exponent_rational_checks":expo_cases,
 "scope":"Exact numerical/finite algebra controls for Zak kernel, local magnetic chord gauge, bent analytic leaf contour and vertical determinant; not proof of actual nonlinear global packet norm, conditional branch selection, energy or BGS."
},sort_keys=True,indent=2))
