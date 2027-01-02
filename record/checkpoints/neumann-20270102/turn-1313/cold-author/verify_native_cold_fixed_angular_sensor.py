"""Finite QA for the BGS cold fixed-angular-sensor theorem. Model packets do not simulate asymptotic native echo dimensions."""
import itertools as it
import json
import math
from collections import Counter
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from scipy.linalg import expm

checks=Counter()
def ck(label, b):
    if not b:
        raise ArithmeticError(label)
    checks[label]+=1

# Exact fixed-strength rational guards, including the margin too small for 64-bit floats.
tau=F(1,10**80)
r=1-19*tau
ck('literal-rational-gain', r*(1+38*tau)>1+18*tau)
ck('literal-rational-gain', r>0 and r<1)
ck('literal-rational-gain', (1-r)*r/(8*(1-r))<F(1,8))
ck('negative-float-unresolved', float(r)==1.0 and float(1+38*tau)==1.0)
# Entire echo block lower bound after the even floor. Work in log-log coordinate, not exp(exp).
lam=3+2*math.sqrt(2)
for beta in [.01,.19,.5,.75,.99]:
    for d,M,z in it.product(range(1,12),range(1,60),np.linspace(0,math.log(2),31)):
        ell=math.log(lam)*(d*M+4)/beta-z
        H=2*math.floor(beta*ell/(2*math.log(lam)))
        ck('even-floor-block',H>=d*M)
        ck('uniform-exponent-block',abs((ell-d*M*math.log(lam)/beta)-(4*math.log(lam)/beta-z))<1e-8)
# True finite-unitary CUE covariance by full Weyl discriminant (independent of closed min formula).
def sgn(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
for n in range(1,6):
    perms=list(it.permutations(range(n)))
    coeff=Counter()
    for a,b in it.product(perms,repeat=2):
        coeff[tuple(y-x for x,y in zip(a,b))]+=sgn(a)*sgn(b)
    for m,h in it.product(range(1,9),repeat=2):
        numerator=0
        for i,j in it.product(range(n),repeat=2):
            z=[0]*n
            z[i]+=m
            z[j]-=h
            numerator+=coeff[tuple(z)]
        ck('weyl-haar-two-character',F(numerator,math.factorial(n))==(min(n,m) if m==h else 0))
# Independent Fourier, compression and statistic guards on actual N=3,5,7 cold maps; precision resolves tau.
mp.mp.dps=120
pi=mp.pi
wire=lambda t:mp.exp(2j*pi*t)
omtau=mp.mpf(10)**-80
def native(n):
    def rr(x): return (1-mp.cos(14*pi*x))*(1+mp.cos(2*pi*x))
    a=mp.matrix(n); u0=mp.matrix(n); j8=pow(8,-1,n)
    for j in range(n):
        x=mp.mpf(j)/n
        a[j,j]=mp.cos(14*pi*x)+rr(x)/10+rr(x)*mp.sin(2*pi*x)/100-mp.mpf(1)/10
        a[j,(j+1)%n]+=rr(x+mp.mpf(1)/(2*n)+mp.mpf(1)/2)*mp.mpc(-3,-4)/1000
        a[j,(j-1)%n]+=rr(x-mp.mpf(1)/(2*n)+mp.mpf(1)/2)*mp.mpc(-3,4)/1000
        for k in range(n):
            u0[j,k]=wire(mp.mpf((-j8*(3*j*j-2*j*k+3*k*k))%n)/n)/mp.sqrt(n)
    ck('true-fm001-Hermitian',mp.norm(a-a.H)<mp.mpf('1e-114'))
    u=mp.expm(1j*n*omtau*a)*u0
    ck('true-fm001-unitary',mp.norm(u.H*u-mp.eye(n))<mp.mpf('1e-113'))
    ck('true-fm001-coupling-resolved',mp.norm(u-u0)>mp.mpf('1e-81'))
    return u
def tr(m): return sum(m[i,i] for i in range(m.rows))
def trace_dist(m):
    return sum(mp.svd(m,compute_uv=False))
native_witness=[]
for n in [3,5,7]:
    u=native(n)
    for q in range(1,min(3,n)):
        for mode in [0,1]:
            # Distinct propagator-adaptive and fixed coordinate subspaces, same rank.
            p=mp.eye(n)
            for x in range(q): p[x,x]=0
            if mode: p=u*p*u.H
            t=p*u*p
            z=mp.eig(t,left=False,right=False)
            nuc=trace_dist(t-u)
            ck('true-open-nuclear-rank',nuc<=2*q+mp.mpf('1e-109'))
            wrong=False
            cum=0j
            for m in range(1,8):
                closed=tr(u**m); opened=tr(t**m)
                ck('true-complex-eigenvalue-vs-return',abs(sum(v**m for v in z)-opened)<mp.mpf('1e-54'))
                ck('true-telescope',abs(closed-opened)<=m*nuc+mp.mpf('1e-106'))
                # Wrong replacement: taking arguments of poles discards the radial damping.
                units=sum((v/abs(v))**m for v in z if abs(v)>mp.mpf('1e-47'))
                if abs(units-opened)>mp.mpf('0.01'): wrong=True
                if m<=3: cum+=mp.mpc(m,-1)/(9*m*m)*(closed-opened)
            ck('mutation-angle-only-readout',wrong)
            ck('true-polynomial-aperture-stability',2*abs(cum)<=2*nuc*sum(m*abs(mp.mpc(m,-1)/(9*m*m)) for m in (1,2,3))+mp.mpf('1e-105'))
            native_witness.append([n,q,mode,mp.nstr(nuc,13)])
# Test nonnormal multi-rank contractions and genuinely different phases, singular-value bound.
rng=np.random.default_rng(20270102)
def unit(n):
    y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); k,r=np.linalg.qr(y); return k@np.diag(np.diag(r)/np.abs(np.diag(r)))
for n in [4,7,10]:
    for k in range(7):
        u=unit(n)
        for q in range(1,n):
            v=unit(n)
            p=np.eye(n)-v[:,:q]@v[:,:q].conj().T
            t=p@u@p
            z=np.linalg.eigvals(t); p0=np.ones(n,dtype=complex); w=np.eye(n); a=np.eye(n)
            nuc=np.linalg.svd(u-t,compute_uv=False).sum()
            for m in range(1,16):
                p0*=z; w=w@u; a=a@t
                ck('nonnormal-extrema',abs(w.trace()-a.trace())<m*nuc+1e-9 and nuc<2*q+1e-9)
                ck('nonnormal-trace-vs-pole',abs(p0.sum()-a.trace())<1e-9)
# Waveform packet direct baseline: arbitrary complex L, correlated noise and bound.
R=1.19
xs=np.linspace(0,1,397,endpoint=False); phases=[.33,1.2,2.1]; targets=[[.5+0j],[.2+.4j,.5j],[.3-.17j,-.4+.12j,.16-.09j]]
for arg,coef,M in it.product(phases,targets,[5,13,39,71]):
    L=R*np.exp(1j*arg); eta=.06; s=.07; A=math.exp(eta*M)
    y=np.zeros_like(xs); good=y.copy(); wrong=y.copy()
    budget=0.; norm=0.
    for k,g in enumerate(coef,1):
        m=k*M; err=.37*(.54**m)*np.exp(1j*(m+m*m))+.0001*np.exp(1j*(arg+m))
        pm=L**m+err
        basis=np.exp(2j*np.pi*m*xs); c=A*g/L**m
        y+=2*np.real(c*pm*basis)/A; good+=2*np.real(g*basis)
        wrong+=2*np.real(g/R**m*pm*basis)
        budget+=2*abs(g)*R**(-m)*(.37*.54**m+.0001)
        norm+=2*abs(c)*math.exp(s*m)
    ck('waveform-field-bound',np.max(abs(y-good))<=budget+1e-12)
    lm=mp.mpc(L.real,L.imag); sm=mp.mpf(s); em=mp.mpf(eta)
    tcoeff=[mp.mpc(z.real,z.imag) for z in coef]
    mpnorm=2*sum(abs(mp.exp(em*M)*z/lm**(k*M))*mp.exp(sm*k*M) for k,z in enumerate(tcoeff,1))
    bound=2*sum(map(abs,tcoeff))*mp.exp((em+sm-mp.log(abs(lm)))*M)
    ck('analytic-norm-decay',mpnorm<=bound*(1+mp.mpf('1e-111')))
    ck('binary-vs-multiprecision-fidelity',abs(mp.mpf(norm)-mpnorm)<=mp.mpf('1e-12')*mpnorm)
    ck('mutation-omit-complex-compensation',np.max(abs(wrong-good))>.015)
    if len(coef)>1: ck('mutation-single-harmonic',np.max(abs(good-2*np.real(coef[0]*np.exp(2j*np.pi*M*xs))))>.19)
# Genuine finite spectra approximating a finite echo prefix via a positive density quantile;
# only synthetic proof-kernel controls, never assertions about the native asymptotic echo set.
for M in [3,5,8,11]:
    n=8192; L=1.13*np.exp(.37j); deg=2*M; Freq=np.arange(1,deg+1)
    g=lambda t:1+2*np.real(np.sum(np.array([L**k*np.exp(-2j*np.pi*k*t)/n for k in Freq]),axis=0))
    def cdf(t):
        return t+2*np.real(np.sum(np.array([L**k*np.expm1(-2j*np.pi*k*t)/(-2j*np.pi*k*n) for k in Freq]),axis=0))
    ck('synthetic-positive-density',2*sum(1.13**k for k in Freq)<n)
    ts=(np.arange(n)+.5)/n; x=ts.copy()
    for z in range(5): x -= (cdf(x)-ts)/g(x)
    ck('synthetic-true-quantile',np.max(abs(cdf(x)-ts))<2e-15)
    for k in Freq:
        p=np.exp(2j*np.pi*k*x).sum()
        ck('synthetic-positive-spectrum-echo',abs(p-L**k)<7e-10)
    for t in np.linspace(0,1,37,endpoint=False):
        coef=[.35+.14j,-.12+.27j]; A=1.06**M
        meas=2*np.real(sum(np.sum(A*h/L**(k*M)*np.exp(2j*np.pi*k*M*(x+t))) for k,h in enumerate(coef,1)))/A
        chk=2*np.real(sum(h*np.exp(2j*np.pi*k*M*t) for k,h in enumerate(coef,1)))
        ck('synthetic-spectral-direct-profile',abs(meas-chk)<2e-10)
# Finite probability guards for escape and weak law without first-moment convergence.
for n in (71,127,253,641):
    v=np.cos(2*np.pi*np.arange(n)/n)
    for a in np.linspace(0,1,51):
        ck('finite-arcsine-law',abs(np.mean(abs(v)<=a)-2/math.pi*math.asin(a))<2.1/n)
for p in (13,37,97):
    y=[F(1)]*(p-1)+[-F(p-1)]
    ck('weak-law-not-mean',sum(y)==0 and y.count(F(1))==p-1)
print(json.dumps({'status':'PASS','checks':dict(sorted(checks.items())),'total':sum(checks.values()),'native_nuclear_witnesses':native_witness,'scope':'finite kernels and true small cold matrices only; no astronomical native echo computation'},sort_keys=True,indent=2))
