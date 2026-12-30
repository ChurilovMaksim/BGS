#!/usr/bin/env python3
"""Finite constituent checks: symmetric phase product, vertical spectral Laplace,
projection cumulants and Sine reference edge coefficient. No native limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations,product
import json,math
import numpy as np
import scipy.integrate as si
import mpmath as mp
rng=np.random.default_rng(411912)

def adj(a):return a.conj().T

def lattice():
    controls=0
    for a in (.4,1.3,3.8):
        b=a/(2*np.pi)
        for h in (.137,.422,.81):
            yy=np.arange(-12000,12001)+h
            for z in (.23,.18+.7j,.4+7j):
                factors=(z+yy-1j*b)/(z+yy+1j*b)
                B=np.exp(np.log(factors).sum());ref=np.sin(np.pi*(z+h-1j*b))/np.sin(np.pi*(z+h+1j*b))
                assert abs(B-ref)<1e-3;controls+=1
            for Y in (30,50):
                ref=np.sin(np.pi*(h+1j*(Y-b)))/np.sin(np.pi*(h+1j*(Y+b)))
                assert abs(ref-np.exp(-a))<1e-13;controls+=1
    return controls

def Bvals(theta,a,N,x,shifts,d,y=0):
    r=np.exp(-a/N);F=np.ones(len(x),complex);u=np.exp(2j*np.pi*theta)
    for s,k in zip(shifts,d):
        z=np.exp(2j*np.pi*(x+s/N)-2*np.pi*y/N)
        F*=np.prod((z[:,None]-r*u[None,:].conj())/(1-r*z[:,None]*u[None,:]),axis=1)**k
    return F

def vertical():
    cases=0;L=8192;x=np.arange(L)/L;k=np.arange(L)
    for N in (3,5,8,11):
        for _ in range(6):
            theta=rng.random(N);a=rng.uniform(.5,2.5);ds=(2,1,3);ss=(-.3,.27,.68)
            F=Bvals(theta,a,N,x,ss,ds);p=abs(np.fft.fft(F)/L)**2
            assert abs(p[0]-np.exp(-2*a*sum(ds)))<1e-13
            for Y in (.02,.23,1.7,30):
                Fv=Bvals(theta,a,N,x,ss,ds,Y);s=np.sum(p*np.exp(-4*np.pi*Y*k/N));v=np.mean(abs(Fv)**2)
                assert abs(s-v)<1e-10 and v>=p[0]-1e-12;cases+=1
    return cases

def comp(n):
    if n==0:
        yield ();return
    for i in range(1,n+1):
        for rest in comp(n-i):yield (i,)+rest

def projection_cumulants():
    cases=0;maxnorm=0.
    for n,r in ((5,2),(7,3),(8,4)):
        for _ in range(36):
            V=np.linalg.qr(rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)))[0];P=V@adj(V)
            f=rng.normal(size=n)*rng.uniform(.02,2)
            vals=[];weights=[]
            for I in combinations(range(n),r):
                weights.append(np.linalg.det(P[np.ix_(I,I)]).real);vals.append(f[list(I)].sum())
            p=np.array(weights);X=np.array(vals);assert abs(p.sum()-1)<1e-10
            EX=p@X;Var=p@(X-EX)**2;fourth=p@(X-EX)**4;vf=0
            comm=P@np.diag(f)-np.diag(f)@P
            assert abs(np.linalg.norm(comm,'fro')**2/2-Var)<1e-10
            cumulants=[]
            for m in (2,3,4):
                kappa=0.;coeffsum=0;full=np.trace(P@np.diag(f**m)@P)
                for ls in comp(m):
                    j=len(ls);coef=math.factorial(m)*(-1)**(j-1)/(j*math.prod(math.factorial(k) for k in ls));coeffsum+=coef
                    Y=P.copy()
                    for l in ls:Y=Y@np.diag(f**l)@P
                    tr=np.trace(Y)
                    assert abs(tr-full)<=40*np.max(abs(f))**(m-2)*np.linalg.norm(comm,'fro')**2+1e-11
                    kappa+=coef*(tr-full).real
                assert abs(coeffsum)<1e-12;cumulants.append(kappa)
            assert abs(cumulants[0]-Var)<1e-10
            assert abs(cumulants[1]-p@(X-EX)**3)<1e-9
            assert abs(cumulants[2]-(fourth-3*Var**2))<1e-8
            if Var>1e-15:
                rat=abs(cumulants[2])/(np.max(abs(f))**2*Var);maxnorm=max(maxnorm,rat);assert rat<40
            cases+=1
    return cases,maxnorm

def sine_kernel_var():
    checks=0;coefs=[]
    for b in (.1,.37,.9):
        for ds,ss in (((1,),(0,)),((2,1),(-.2,.7)),((3,1,2),(.17,.33,-.91))):
            D=sum(ds)
            def fhat(u,Y):
                if abs(u)<1e-15:return 2*np.pi*b
                # Scaled frequency u/Y, stable exponential difference.
                return -Y*np.exp(-2*np.pi*(1-b/Y)*u)*(-np.expm1(-4*np.pi*b*u/Y))/(2*u)
            for Y in (20,100,1000):
                def integr(u):return 2*fhat(u,Y)**2*abs(sum(d*np.exp(2j*np.pi*s*u/Y) for d,s in zip(ds,ss)))**2*min(u,Y)
                v=si.quad(integr,0,np.inf,epsabs=1e-11)[0]
                ref=D*D*b*b/2
                assert abs(v/ref-1)<.02;checks+=1
                if Y==1000:coefs.append(v/ref)
    return checks,max(abs(v-1) for v in coefs)

def laplace_example():
    # Positive scaling model C*x*exp(-x)dx: exact Laplace and quadratic origin.
    checks=0
    for C in (0.3,1.0,6.7):
        for t in (1e-2,1e-3,1e-4):
            integral=si.quad(lambda x:C*x*np.exp(-x),0,t)[0]
            assert abs(integral/t**2-C/2)<C*t
            s=3.;v=C/(1+s/t)**2/t**2
            assert abs(v-C/s**2)<C*t;checks+=1
    return checks

def literal_pin_vertical_coefficients():
    mp.mp.dps=112;tol=mp.mpf('1e-93');cases=0
    for N in (3,5):
        A=mp.matrix(N);M=mp.matrix(N);tau=mp.mpf('1e-80');ii=mp.j;pi=mp.pi
        def f(q):return (1-mp.cos(14*pi*q))*(1+mp.cos(2*pi*q))
        for j in range(N):
            q=mp.mpf(j)/N
            A[j,j]=mp.cos(14*pi*q)+f(q)/10+f(q)*mp.sin(2*pi*q)/100-mp.mpf('.1')
            for ell in (-1,1):A[j,(j+ell)%N]=f(q+mp.mpf(ell)/(2*N)+mp.mpf('.5'))*(-3-4*ii*ell)/1000
            for k in range(N):M[j,k]=mp.exp(2*pi*ii*((-pow(8,-1,N)*(3*j*j-2*j*k+3*k*k))%N)/N)/mp.sqrt(N)
        U=mp.expm(ii*tau*N*A)*M;assert mp.norm(U-M)>tau and mp.norm(U.H*U-mp.eye(N))<tol
        u=mp.eig(U,left=False,right=False);assert max(abs(abs(v)-1) for v in u)<tol
        a=mp.mpf(3);r=mp.exp(-a/N);roots=[v*mp.exp(2*pi*ii*s/N) for s in (mp.mpf('-.21'),mp.mpf('.38'),mp.mpf('.38')) for v in u]
        D=3;L=100;c=[mp.mpc(1)]+[mp.mpc(0)]*L
        for v in roots:
            h=[-r*mp.conj(v)*c[0]]
            for j in range(1,L+1):h.append(r*v*h[-1]+c[j-1]-r*mp.conj(v)*c[j])
            c=h
        assert abs(abs(c[0])**2-mp.exp(-2*a*D))<tol
        for Y in (mp.mpf(2),mp.mpf(4)):
            radius=mp.exp(-2*pi*Y/N);val=mp.fsum(abs(c[j])**2*radius**(2*j) for j in range(L+1));assert radius**(2*(L+1))<tol
            s=mp.mpf(0);Q=128
            for j in range(Q):
                z=radius*mp.exp(2*pi*ii*j/Q)
                B=mp.fprod((z-r*mp.conj(v))/(1-r*v*z) for v in roots)
                s+=abs(B)**2/Q
            assert abs(val-s)<tol and s>=mp.exp(-2*a*D)-tol;cases+=1
    return cases

if __name__=='__main__':
    a=lattice();b=vertical();c,d=projection_cumulants();e,f=sine_kernel_var();g=laplace_example(); h=literal_pin_vertical_coefficients()
    print(json.dumps({'status':'PASS','symmetric_lattice_phase_checks':a,'vertical_periodic_laplace_checks':b,
        'finite_projection_cumulant_checks':c,'max_cumulant_to_var_budget_ratio':d,'scaled_sine_variance_checks':e,
        'max_relative_variance_error_Y1000':f,'positive_laplace_scaling_checks':g,
        'literal_pin_vertical_coefficient_checks':h,'scope':'finite/reference and literal-pin controls; no native limit evaluation'},indent=2,sort_keys=True))
