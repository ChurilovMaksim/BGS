#!/usr/bin/env python3
"""Finite frame, Orlicz, bare and literal-prefix arithmetic checks. No asymptotic
native prefix is inferred from computation; all reported interval endpoints
for the bare constant and literal inequalities use exact rational bounds."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import ceil, floor, log, pi
import numpy as np


def log_reduced(a):
    assert 1<=a<=2
    z=(a-1)/(a+1); z2=z*z; power=z; su=F(0); J=32
    for j in range(J):
        su+=2*power/(2*j+1); power*=z2
    return su,su+2*power/((2*J+1)*(1-z2))

LN2=log_reduced(F(2))
def log_bounds(q):
    assert q>=1
    k=0
    while q>=2: q/=2; k+=1
    a,b=log_reduced(q); return k*LN2[0]+a,k*LN2[1]+b

M=100_000; scale=10**54; C=[0]
for j in range(1,M+1): C.append(C[-1]+scale//j)
def harm(t):
    if t<=M: return F(C[t],scale),F(C[t]+t,scale)
    a,b=log_bounds(F(2*t+1, 2*M+1))
    # Midpoint quadrature excess for f(x)=1/x: <= sum 1/[12(j-1/2)^3]
    # <= 1/[24(M-1/2)^2] by integral monotonicity.
    return F(C[M],scale)+a-F(1,24)/(M-F(1,2))**2, F(C[M]+M,scale)+b
def calc_bounds(n=15):
    lo=F(0);hi=F(0)
    for u in range(n):
        low,high=harm((41**(u+1)-1)//20)
        lo+=low/F(41**u);hi+=high/F(41**u)
    # Omitted H_t<=1.8+4u; sum exact of the affine upper bound.
    hi+=F(1,41**n)*((F(9,5)+4*n)*F(41,40)+4*F(41,1600))
    return F(336,41)*lo,F(336,41)*hi
lo,hi=calc_bounds()
assert F('13.33893059909154')<lo<=hi<F('13.33893059909155')
print('PASS exact-rational enclosure of bare infinite P_N/N constant: (13.33893059909154, 13.33893059909155); bounded midpoint quadrature, atanh-log and geometric tails')
for n in range(1,26):
    N=41**n; delta=F(117*N*N,100*10**80)
    assert F(3506,1000)**2<F(504,41) and F(3742,1000)**2>14 and F(245,100)**2>6
    if n<=24:
        assert delta<F('0.003033') and (F('3.506')-F('2.45')*delta)**2>F('12.2') and (F('3.742')+F('2.45')*delta)**2<F('14.1')
    else:
        assert delta<F('5.098') and (F('3.742')+F('2.45')*delta)**2<264
    assert 1+sum(F(41**(2*s)-41**(2*s-2),5*41**(s-1)) for s in range(1,n+1))==1+F(42,5)*(N-1)
print('PASS 25 complete literal-level rational budgets and exact bare multiplicity identities (not a numerical diagonalization at coupling below machine precision)')
# Direct frequency sum vs the arithmetic harmonic identity (two tractable levels).
for n in (1,2,3):
    N=41**n; limit=(N-1)//4
    direct=sum((1+sum((41**(2*s)-41**(2*s-2)) for s in range(1,n+1) if m%(5*41**(s-1))==0))/m for m in range(1,limit+1))/N
    f=harm(limit); a,b=F(f[0],N),F(f[1],N)
    for u in range(n):
        l,h=harm((41**(u+1)-1)//20); a+=F(336,41**(u+1))*l; b+=F(336,41**(u+1))*h
    assert abs(direct-float(a))<2e-11
print('PASS bare harmonic series vs direct trace powers at 41, 1681, 68921')

# Exact physical sign/alias convention of the positive finite frame, including
# inputs outside centered residues (the damping coefficients can have a sign).
def frame(N):
    res=np.arange(N); ctr=((res+N//2)%N)-N//2; L=int(N**.5)
    v=np.maximum(L-abs(ctr),0).astype(complex); v/=np.linalg.norm(v)
    xs=[(a,b) for a in range(N) for b in range(N)]
    vs=np.array([np.roll(v,a)*np.exp(2j*pi*b*res/N) for a,b in xs])
    Ps=vs[:,:,None]*vs[:,None,:].conj()
    assert np.linalg.norm(Ps.sum(axis=0)/N-np.eye(N))<3e-13
    for k,l in [(1,0),(0,1),(3,-2),(N+1,-2),(N,N+1),(-N,2*N+1)]:
        W=np.exp(1j*pi*k*l/N)*np.diag(np.exp(2j*pi*k*res/N))@np.roll(np.eye(N),-l,axis=0)
        e=np.array([np.exp(2j*pi*(k*a+l*b)/N) for a,b in xs])
        actual=(Ps*e[:,None,None]).sum(axis=0)/N
        c=np.vdot(v,W.conj().T@v)
        assert np.linalg.norm(actual-c*W)<2e-11
    # Positive frame Jensen for complex values, exactly the quantity used.
    rng=np.random.default_rng(N); E=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    h=rng.uniform(-1,1,size=N**2)+1j*rng.uniform(-1,1,size=N**2)
    nu=abs(E.conj().T@vs.T)**2/N
    assert np.max(abs(nu.sum(axis=1)-1))<2e-13 and np.max(abs(nu.mean(axis=0)-N**(-2)))<2e-14
    assert np.exp(.37*abs(nu@h)**2).mean()<=np.exp(.37*abs(h)**2).mean()+1e-13
for N in (5,9,17,41): frame(N)
print('PASS ordinary signed/aliased Weyl frame in 24 checks plus complex Jensen, 4 levels')
rng=np.random.default_rng(20261227)
for N in (41,61,103,159):
    x=rng.random(N); x[:N//3]=x[0]+np.arange(N//3)*N**-4
    a=rng.uniform(-1,1,N)+1j*rng.uniform(-1,1,N)
    dif=(x[:,None]-x[None,:]+.5)%1-.5; L=(1/(1+(2*pi*N*dif)**2)).sum(axis=1)
    j=log(N); b=.35*j*abs(a)**2
    assert np.sum(L*b)<=np.sum(L*np.log(L)-L+np.exp(b))+1e-9
    t=np.arange((5*N+3)//4,7*N//4+1); w=16*np.maximum(0,1-4*abs(t/N-1.5))**2
    p=np.exp(2j*pi*np.outer(t,x))@a; e=np.sum(w*abs(p)**2)/N**2
    assert max(np.sum(w[t%2==r]*abs(p[t%2==r])**2)/N**2 for r in (0,1))<=e+1e-12
print('PASS finite entropy inequality and positive parity restriction on clustered spectra')
