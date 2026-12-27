#!/usr/bin/env python3
"""Exact finite RMS-gauge integer budgets and selected finite operator identities.
Amplified coupling finite checks do not replace the proven literal τ bounds."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import isqrt, pi
import numpy as np


def sqrt_bounds(x):
    b=10**100; f=isqrt(x.numerator*b*b//x.denominator)
    return F(f,b),F(f+1,b)

def atan_inv_bounds(q,k=32):
    v=sum((F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(k)),F(0))
    nxt=F((-1)**k,(2*k+1)*q**(2*k+1));return min(v,v+nxt),max(v,v+nxt)
al,ah=atan_inv_bounds(5); bl,bh=atan_inv_bounds(239)
pil,pih=16*al-4*bh,16*ah-4*bl # Machin's identity
brackets={25:('13.3389305','13.3389307','0.00000000826'),26:('13.33890','13.33896','0.00000288'),27:('13.324','13.354','0.001945'),28:('5.45','24.69','1.316')}
for n,(lower,upper,hmax) in brackets.items():
    N=41**n; T=5*N//41; a=F(117,100); eps=F(N,10**80)
    w=F(N,4)*(a*eps/sqrt_bounds(F(T))[0]+2*a*a*eps*eps*sqrt_bounds(F(T,12))[1])
    h=pih*sqrt_bounds((8*n+1)*(w+w*w/F(41,5)))[1]
    assert h<F(hmax)
    # The preceding finite replay rigorously enclosed the infinite series;
    # sandwich its tail using H_x<=1.8+4u, and its finite extra H/N similarly.
    tail=F(336,41*N)*((F(9,5)+4*n)*F(41,40)+4*F(41,1600))
    assert tail<F(1,10**15) and F(1+4*n,N)<F(1,10**15)
    lo=sqrt_bounds(F('13.33893059909153'))[0]-h; hi=sqrt_bounds(F('13.33893059909156'))[1]+h
    assert lo>0 and F(lower)<lo*lo<hi*hi<F(upper)
    print(f'PASS rational RMS-gauge bounds level {n}: {lower} < P_N/N < {upper}; sqrt-prefix error < {hmax}')

# Symmetric finite window with exact, explicitly rounded length. Includes the
# qualitatively weaker one-sided bound at level 30.
for n,(lower,upper) in {25:('13.3389305','13.3389307'),26:('13.338924','13.338937'),27:('13.338297','13.339564'),28:('13.272','13.406'),29:('7.212','21.334'),30:('0','16884')}.items():
    N=41**n; T=5*N//41; a=F(117,100); eps=F(N,10**80)
    J=min(T,2*(F(3,4)/eps//1)+1); assert 1<=J<=T and J%2==1
    w=F(N,4)*(a*eps/sqrt_bounds(F(J))[0]+2*a*a*eps*eps*sqrt_bounds(F(J,12))[1])
    h=pih*sqrt_bounds((8*n+1)*(w+w*w/F(41,5)))[1]
    lo=sqrt_bounds(F('13.33893059909153'))[0]-h; hi=sqrt_bounds(F('13.33893059909156'))[1]+h
    assert (lower=='0' or lo>0 and F(lower)<lo*lo) and hi*hi<F(upper)
    print(f'PASS rational symmetric-cutoff level {n}: '+(f'{lower} < P_N/N < {upper}' if lower!='0' else f'P_N/N < {upper}'))
for K in (0,1,2,16,50):
    J=2*K+1
    c=lambda t:F(-t-K-1,J) if -K<=t<0 else F(K-t,J) if 0<=t<=K else F(0)
    assert sum(c(t)**2 for t in range(-K,K+1))==F(J*J-1,12*J)
    for t in range(-K-2,K+3):
        assert c(t)-c(t-1)==int(t==0)-F(int(-K<=t<=K),J)
print('PASS symmetric cohomological coefficients and centered quadratic norm identity')

# At diagnostic, amplified ε analytically compare exactly the same 41x41
# trigonometric score and bare metaplectic covariance; literal ε is too small
# for a standard floating-point matrix difference to be a useful experiment.
N=41; T=5; w=np.exp(2j*pi/N); half=pow(2,-1,N)
def D(a,b):
    return w**((a*b*half)%N)*np.diag(w**((a*np.arange(N))%N))@np.roll(np.eye(N),-b,axis=0)
Z=D(3,4); S=D(2,3); ev,V=np.linalg.eig(Z); vec=V[:,abs(ev-1).argmin()]
vec=vec/np.linalg.norm(vec); cols=[]
for _ in range(N):
    cols.append(vec);vec=S.conj().T@vec
M=np.array(cols).T
assert np.linalg.norm(M.conj().T@M-np.eye(N))<1e-10
for a,b in [(1,0),(0,1),(9,0),(1,-1)]:
    assert np.linalg.norm(M@D(a,b)@M.conj().T-D(3*a+2*b,4*a+3*b))<2e-10
r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25}; ph=(-3+4j)/5
A=np.zeros((N,N),complex); co={}
for a in range(-9,10):
    for b in (-1,0,1):
        g=(.5*(abs(a)==7)+.1*r.get(a,0)-.1*(a==0)+(r.get(a-1,0)-r.get(a+1,0))/(200j) if b==0 else r.get(a,0)*ph**(-b)/200)
        if g: co[a,b]=g; A+=g*D(a,b)
assert len(co)==32 and np.linalg.norm(A-A.conj().T)<1e-12
hs=lambda X:np.linalg.norm(X,'fro')/N**.5
H=[]; Aj=A.copy()
for i in range(T): H.append(Aj.copy()); Aj=M@Aj@M.conj().T
A0=sum(H)/T; G=sum(H[j]*(T-1-2*j)/(2*T) for j in range(T)); a=1.17
assert hs((G-M@G@M.conj().T)-(A-A0))<1e-11
assert hs(A0)<=a/T**.5 and hs(G)<=a*(T/12)**.5
def ex(H,t):
    v,W=np.linalg.eigh(H);return (W*np.exp(1j*t*v))@W.conj().T
for eps in [.011,.07,.29]:
    u=ex(A,eps)@M; v=ex(G,eps); M1=v@M@v.conj().T
    assert hs(u-M1)<=a*eps/T**.5+2*a*a*eps**2*(T/12)**.5+1e-11
print('PASS exact ordinary/raw 41x41 cat covariance and full 32-term native-shaped generator at 3 explicitly amplified diagnostic strengths, cyclic gauge and HS Lie-product bound')

# Exact modular support separation and centered-coefficient squared sum.
for n in (2,3,4,5):
    N=41**n; assert {(a,b) for a,b in co if (2*a*a-b*b-162)%N==0}=={(9,0),(-9,0)}
for T in (5,205,8405):
    assert sum(F((T-1-2*j)**2,(2*T)**2) for j in range(T))==F(T*T-1,12*T)
print('PASS exact isolated (±9,0) shells and cyclic Hilbert norm budgets')
# Direct crossing integral including center wrap and both arc orientations.
rng=np.random.default_rng(20261227)
for T in (7,11,17,29):
    N=5*T; D0=N/T
    for _ in range(13):
        mult=rng.integers(1,9,size=T); x=np.repeat(D0*np.arange(T),mult)
        P=len(x); s=(rng.random(P)-.5)*N; y=(x+s)%N
        bs=np.unique(np.r_[0,N,x,y]); v=0.
        for lo,hi in zip(bs[:-1],bs[1:]):
            probe=(lo+hi)/2
            Fv=int(np.count_nonzero((s>=0)&((probe-x)%N<s)))-int(np.count_nonzero((s<0)&((x-probe)%N< -s)))
            v+=(hi-lo)/N*Fv**2
        B=mult.max();rhs=2*B*P/N*(np.mean(abs(s))+np.mean(s*s)/D0)
        assert v<=rhs+1e-10
        m=np.arange(1,(N+3)//4); p=np.exp(2j*pi*np.outer(m,y)/N).sum(axis=1)-np.exp(2j*pi*np.outer(m,x)/N).sum(axis=1)
        assert np.sum(abs(p)**2/m)/N<=pi**2/2*v+1e-10
print('PASS 52 finite signed-crossing / normalized Parseval prefix transports with interleaved orientations and wrap-around')
