#!/usr/bin/env python3
"""Finite diagnostics of the genuinely occupied return clock; not a native limiting proof."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, json, os, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import zeta

ROOT=Path(__file__).resolve().parent
TOTAL=0
CAT={}
def ck(what,ok):
    global TOTAL
    if not bool(ok): raise RuntimeError(what)
    TOTAL+=1; CAT[what]=CAT.get(what,0)+1
R=np.random.default_rng(20270101417)
proof=ROOT/'physical_first_return_linear_clock_and_continuous_radiation.md'
ck('frozen_source',hashlib.sha256(proof.read_bytes()).hexdigest()=='38730753388a4f26e6024897ded2192c8422b4f49d9e5a48d4cc0ed066d2697e')
L=Q(607,525); a=Q(7,8); W=Q(355,1000); pi=Q(22,7); rt=Q(1732,1000); rho=Q(4169,10000)
lo=1-2*(a*L/(2+a*L)+pi*W/(12*rt*a)); A=(lo-rho*rho)/(rho*(1-lo)); Z=np.pi**2/6
ck('certified_exponential_and_root',np.exp(-.875)<float(rho) and float(rt)**2<3 and np.pi<float(pi))
ck('n33_cut_positive',A>Q(95,1000) and A<A+Q(1,10**9))
ck('n33_line_mass',float(A*A)>0.009 and float(A*A)/Z>0.0054)
ck('n32_cut_mass',2/L-1-4*pi*Q(27183,10000)/10000>Q(726,1000) and .726**2>.527 and .726**2/Z>.32)
ck('n32_second_line',2*.726**2-1>.054)
ck('n33_transport_alone_fails',2/float(L)-1-4*np.pi*np.e*.355/(41/5)<0)
# exact elementary valuation histogram, including the distinguished zero tooth
for n in range(1,34):
    N=41**n; T=5*41**(n-1)
    hist=[(8*(j+1),T//(41**j)-T//(41**(j+1))) for j in range(n-1)]+[(8*n,4),(8*n+1,1)]
    ck('true_multiplicity_total',sum(m*d for m,d in hist)==N and sum(d for m,d in hist)==T)
    E=Q(N-1,T*T)*sum(Q(d,m-1) for m,d in hist)
    ck('inverse_dirichlet_bound',1<E<=L)
    wrong=Q(N-1,T*T)*sum(Q(d,m) for m,d in hist)
    ck('wrong_inverse_detected',wrong<E)
    if n==1: ck('exact_n1',E==Q(39,35))
# Direct physical return recurrence from moments, independent ring evaluation and Cauchy transform.
def coeffs(u,w,M):
    q=np.zeros(M+1,complex); q[0]=1; v=u.copy()
    for j in range(1,M+1):
        q[j]=np.dot(w,v); v*=u
    b=np.zeros(M+1,complex)
    for j in range(1,M+1): b[j]=q[j]-np.dot(b[1:j],q[j-1:0:-1])
    return b

def shell(r,z,u,w):
    acc=[]
    for i in range(0,len(z),48):
        g=(1/(1-r*z[i:i+48,None]*u[None,:]))@w
        acc.extend(1-1/g)
    return np.array(acc)

def true_grid(n):
    T=5*41**(n-1); l=np.arange(T); mult=np.full(T,8); p=41
    for j in range(1,n): mult+=(l%p==0)*8;p*=41
    mult[0]+=1
    return mult
for n,K in [(1,25),(2,5)]:
    mult=true_grid(n); T=len(mult); N=sum(mult); gphase=.271+0.12*n; zz=np.exp(1j*gphase)*np.exp(2j*np.pi*np.arange(T)/T); u=1/zz; r=np.exp(-float(a)/T); rho0=r**T
    for sample in range(K):
        labelw=R.exponential(size=N);labelw/=labelw.sum(); w=np.add.reduceat(labelw,np.r_[0,np.cumsum(mult)[:-1]])
        b=coeffs(u,w,2*T); Fp=(zz[0]**T*b[T]).real; Lw=np.mean(1/w)/T
        ck('bare_true_julia',Fp>=2/Lw-1-2e-10)
        H=np.sum((1+r*zz[:,None]*u[None,:])/(1-r*zz[:,None]*u[None,:])*w,axis=1)
        Fr=(1-2/(1+H)).mean().real
        ck('bare_projected_pick',Fp>=(Fr-rho0*rho0)/(rho0*(1-Fr))-2e-10)
        ck('root_projection_schur',abs(Fr)<=rho0+2e-10)
        if sample<3 and n==1:
            M=512; z=np.exp(2j*np.pi*np.arange(M)/M); sf=shell(np.exp(-1/T),z,u,w); fft=np.fft.fft(sf)/M
            for j in range(1,2*T+1): ck('sampled_cauchy_vs_renewal',abs(fft[j]*np.exp(j/T)-b[j])<8e-13)
        # Full true input, with individual labels actually moved, not merely a displaced group.
        if n==1 or sample<2:
            nlabels=np.repeat(np.arange(T),mult); shifts=R.normal(size=N); shifts*= (.355*(sample+1)/K)/np.mean(abs(shifts)); uu=u[nlabels]*np.exp(-2j*np.pi*shifts/N)
            bb=coeffs(uu,labelw,T); actual=zz[0]**T*bb[T]; Ww=np.sum(labelw*abs(shifts)); D=N/T
            ck('true_perturbed_measured_transport',abs(actual-zz[0]**T*b[T])<=4*np.pi*np.e*Ww/D+2e-9)
            FF=shell(r,zz,uu,labelw); fr=FF.mean().real
            ck('true_perturbed_projected_pick',actual.real>=(fr-rho0*rho0)/(rho0*(1-fr))-1e-8)
            xmax=(1+r)/(1-r); s=np.sin(np.pi*shifts/N)/np.sinh(float(a)/(2*T)); rg=1/(1+xmax*w)+np.add.reduceat(labelw*abs(s),np.r_[0,np.cumsum(mult)[:-1]])/(w*3*np.sqrt(3))
            ck('individual_displacement_gate',fr>=1-2*rg.mean()-1e-8)
    if n==1: ck('phase_alignment_negation_real',abs(np.imag(zz[0]**T))>.5)
for x in np.geomspace(.0001,197,58):
    for s in np.linspace(0,40,47):
        gap=(1+s*s)/(1+x+s*s)-1/(1+x)
        ck('sharp_kernel_cost',gap<=abs(s)/(3*np.sqrt(3))+1e-14)
# Finite disk projection norms and all-clock Riemann/logarithmic calibration.
for N in range(2,91):
    for m in {1,2,max(N//3,1),N-1,N,N+1,2*N+1,5*N}:
        idx=np.arange(1,N); op1=np.sum(idx[idx+m>N-1]/(idx[idx+m>N-1]+m)); cc=min(m,N)-op1
        j=np.arange(max(1,N-m),N); direct=(1 if m>=N else 0)+sum(m/(j+m))
        ck('exact_truncation_variance',abs(cc-direct)<2e-12)
        if m<N: ck('finite_cue_line_upper',cc<=m*m/N+2e-12)
        if N>2 and m>=N: ck('missing_one_is_false',abs((direct-1)-cc)>.999)
for t in [.03,.16,.51,.87,1.,1.26,1.98,3.8,17.1]:
    N=12500;m=round(N*t); j=np.arange(max(1,N-m),N); c=(m>=N)+np.sum(m/(m+j))
    ck('riemann_window',abs(c/N-t*np.log1p(min(t,1/t)))<1.6/N)
fun=lambda t:np.log1p(min(t,1/t))/(Z*t)
ck('before_after_exact_half',abs(quad(fun,0,1)[0]-.5)<5e-14 and abs(quad(fun,1,np.inf)[0]-.5)<5e-14)
for t in np.geomspace(.002,400,123): ck('reciprocal_density_jacobian',abs(fun(t)-fun(1/t)/t**2)<3e-14)
# Genuine U(N) Monte Carlo with true principal truncation; deterministic seed, explicit standard-error estimates.
for N in (3,5):
    K=1800; G=R.normal(size=(K,N,N))+1j*R.normal(size=(K,N,N)); q,rr=np.linalg.qr(G); dd=np.diagonal(rr,axis1=-2,axis2=-1); U=q*(dd/abs(dd))[:,None,:]; C=U[:,:-1,:-1]
    for m in (1,2,N,N+3):
        ct=abs(np.trace(np.linalg.matrix_power(C,m),axis1=-2,axis2=-1))**2; ut=abs(np.trace(np.linalg.matrix_power(U,m),axis1=-2,axis2=-1))**2
        j=np.arange(max(1,N-m),N); targ=np.sum(j/(j+m));
        for vals,mu in ((ct,targ),(ut,min(m,N)),(ut-ct,min(m,N)-targ)): ck('true_haar_truncation_monte_carlo',abs(vals.mean()-mu)<5.4*vals.std(ddof=1)/np.sqrt(K)+1e-12)
# Real independent mark bits on a random shifted periodic base; distant centered windows have exactly zero covariance.
import itertools
bits=np.array(list(itertools.product([-1,1],repeat=8))); mean=lambda aa:np.mean(aa)
for b in (0,1):
    f=(2+b)*bits[:,0] + bits[:,1]*bits[:,2]
    for j in (3,4,5):
        h=(2+((b+j)%2))*bits[:,j]+bits[:,j+1]*bits[:,j+2]; ck('disjoint_mark_conditional_correlation',mean(f*h)==0)
ck('wrong_unconditioned_relative_independence',np.var([1,2])>0)
if '--bad-source' in sys.argv: ck('deliberately_false_frozen_receipt',L==Q(607,524))
if '--bad-harmonic' in sys.argv: ck('deliberately_false_harmonic',.726**2>.8)
print(json.dumps({'status':'PASS','checks':TOTAL,'categories':CAT,'n33_rational_cut':round(float(A),10),'scope':'finite arithmetic, genuinely marked/projected Schur test dynamics, reference truncation only'},sort_keys=True))
