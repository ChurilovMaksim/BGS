#!/usr/bin/env python3
"""Finite signed-box/phase/delay controls, incl. literal tau=10^-80 physical Weyl column at N=41.
Running optimized is deliberately refused. No conditional large-N estimate is a numerical certification.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError('optimized Python unsupported')
import math, json, itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
import mpmath as mp
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(202701014); nchecks=Counter(); samples={}
def ck(k,y):
    if not y: raise ArithmeticError(k)
    nchecks[k]+=1
# Exact both-boundary rectangular Abel, repeated signed counts and unit/zero radius lattice cells.
for _ in range(500):
    n,m=rng.integers(1,10,2); a=rng.integers(-19,20,(n,m)); f=rng.integers(-33,34,(n+1,m+1)); f[n,:]=0
    B=np.cumsum(np.cumsum(a,0),1); dif=f[:-1,:-1]-f[1:,:-1]-f[:-1,1:]+f[1:,1:]
    ck('exact_signed_box_abel',(a*f[:-1,:-1]).sum()==(B*dif).sum()+np.dot(B[:,-1],f[:-1,-1]-f[1:,-1]))
# Actual kink cannot be smoothed without lower moment pedestal.
for q in range(1,161):
    N=8*q+1; wt=lambda h:16*max(0,N-abs(8*h-6*N))**2
    alt=sum((-1)**h*wt(h) for h in range(N)); ck('actual_tent_corner_alternating',alt==-64*(N-(-1)**q))
# Convolved plateau polynomial transform; exact rational powers test signs, derivatives incl. near Nyquist.
for k in (3,7,9):
    for L in (2,4,8):
        base=np.arange(1,29,dtype=float); base=np.cos(base/17)**2
        for _ in range(k): base=np.convolve(base,np.ones(L)/L)
        for rad in (.985,1):
            for th in (0,.021,.63,2.1,math.pi):
                z=rad*np.exp(1j*th); bare=np.cos(np.arange(1,29)/17)**2
                a=np.dot(base,z**np.arange(len(base))); b=np.dot(bare,z**np.arange(len(bare)))*(sum(z**j for j in range(L))/L)**k
                ck('convolved_transform',abs(a-b)<2e-12)
# Actual nonnormal unitary compressions (random V) where neither spectra nor row squared weights suffice alone.
for dim in range(4,16):
    for _ in range(3):
        G=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)); V=np.linalg.qr(G)[0]; n=int(rng.integers(2,dim)); K=V[:n,:n]; loss=V[n:,:n]; eig=np.linalg.eigvals(K); I=np.eye(n)
        for r in (.19,.83,.98,1.):
            for th in (0.,.21,2.4,-3.):
                z=r*np.exp(-1j*th); R=np.linalg.inv(I-z*K); cay=(I+z*K)@R; flux=(1-r*r)*np.linalg.norm(R,'fro')**2+r*r*np.linalg.norm(loss@R,'fro')**2
                res=abs(cay.trace().real-flux); ck('actual_compression_escape_plus_delay',res<1e-9)
                poiss=sum((1-r*r*abs(x)**2)/abs(1-z*x)**2 for x in eig); ck('triangular_eigenvalue_poisson',abs(poiss-flux)<1e-8)
                if r==1.:
                    h=1e-6; lift=lambda t:np.sum(np.angle(1-eig*np.exp(-1j*t)))
                    slope=n+(lift(th+h)-lift(th-h))/h; ck('blaschke_true_phase_slope',abs(slope-flux)<1e-6)
# Signed angular phase arcs / folded B-spline Fourier kernel, including atom at zero, opposing atoms, unit at pi.
q0,w0=leggauss(30)
for N in (13,27,41):
    plus=[0.,.78+.22j,.39-.45j,.85,1.,np.exp(1j*.54/N),-1.]
    minus=[0.,.71,.42+.4j,np.exp(-1j*.91/N)]
    vals=np.array(plus+minus,complex); sgn=np.r_[np.ones(len(plus)),-np.ones(len(minus))]; dS=sgn.sum()
    unit=abs(abs(vals)-1)<1e-13; h=np.arange(1,16001); ts=(np.array([v**h for v in vals]).T@sgn).real
    for p,eps in ((6,.17),(7,.22)):
        B=BSpline.basis_element(np.arange(2*p+1),extrapolate=False); R=2*p*eps
        piv=sorted(set([0.,R]+[2*i*eps for i in range(1,p)]+[v for v in N*abs(np.angle(vals[unit])) if 0<v<R])); x=np.concatenate([a+(b-a)*(q0+1)/2 for a,b in zip(piv,piv[1:])]); wq=np.concatenate([(b-a)*w0/2 for a,b in zip(piv,piv[1:])]); ang=x/N
        comp=[]
        for u,v in zip(unit,vals):
            if u: comp.append((abs(np.angle(v))<=ang).astype(float))
            else: comp.append((ang+np.angle(1-v*np.exp(-1j*ang))-np.angle(1-v*np.exp(1j*ang)))/math.pi)
        arc=sgn@np.array(comp)/N; baseline=dS*x/(N*N*math.pi)
        for k in (0,1,2):
            def ghat_der(y,j): return ((-1)**k*2*math.pi/(2*eps)**(1+2*k+j))*np.nan_to_num(B.derivative(2*k+j)(y/(2*eps)+p))
            t=h/N; g=t**(2*k)*np.sinc(eps*t/math.pi)**(2*p); tw=2*np.dot(g,ts)/N**2; slope=-ghat_der(x,1); phi=np.dot(wq,slope*(arc-baseline))
            ck('signed_time_equals_centered_phase_arc',abs(tw-phi)<4e-7*max(1.,abs(tw)))
            if k==0: ck('positive_arc_kernel_unimodal',np.min(slope)>-2e-9)
            for j in range(k): ck('odd_jet_exact_annihilation',abs(np.dot(wq,slope*x**(2*j+1)))<1e-7)
# Exact physical offdiagonal perturbation and leak: use literal odd Weyl and S conjugation, then nested commutators.
mp.mp.dps=213; N=41; u=mp.mpc(0,1); zeta=mp.exp(2*mp.pi*u/N); zn=[zeta**i for i in range(N)]; eta=N*mp.mpf('1e-80'); half=(N+1)//2
rfun=lambda x:(1-mp.cos(14*mp.pi*x))*(1+mp.cos(2*mp.pi*x)); A={}
for x in range(N):
    q=mp.mpf(x)/N; A[x,x]=mp.cos(14*mp.pi*q)+rfun(q)/10+rfun(q)*mp.sin(2*mp.pi*q)/100-mp.mpf(1)/10
    y=(x+1)%N; A[x,y]=rfun(mp.mpf((x+half)%N)/N)*(-3-4*u)/1000; A[y,x]=mp.conj(A[x,y])
def prod(M,T):
    ts={}; out={}
    for (i,j),v in T.items(): ts.setdefault(i,[]).append((j,v))
    for (i,k),v in M.items():
        for j,y in ts.get(k,[]): out[i,j]=out.get((i,j),0)+v*y
    return out
def ad(M):
    L=prod(A,M); R=prod(M,A); return {e:L.get(e,0)-R.get(e,0) for e in set(L)|set(R)}
for base1,base2 in ((1,0),(0,1),(3,2),(4,7)):
    a=(3*base1+4*base2)%N; b=(2*base1+3*base2)%N
    # d=e^{i eta A}W_{S nu}e^{-i eta A}; ad-series tail bounded by exp(4eta)*(4eta)^3/6 since ||A||<2.
    D={(x,(x+a)%N):zn[b*(x+half*a)%N] for x in range(N)}; L=ad(D); T=ad(L); C={e:D.get(e,0)+u*eta*L.get(e,0)-(eta**2/2)*T.get(e,0) for e in set(D)|set(L)|set(T)}
    assert max(sum(abs(A.get((i,j),0)) for j in range(N)) for i in range(N))<2
    coeff={}; shifts=sorted(set((j-i)%N for i,j in C))
    for d in shifts:
        row=[(x,C[x,(x+d)%N]) for x in range(N) if (x,(x+d)%N) in C]
        for f in range(N): coeff[d,f]=sum(mp.conj(zn[f*(x+half*d)%N])*v for x,v in row)/N
    mass=[abs(v)**2 for v in coeff.values()]; p2=sum(mass); p4=sum(m*m for m in mass); outside=sum(abs(v)**2 for key,v in coeff.items() if key!=(a,b))
    ck('literal_U41_unitary_Weyl_column',abs(p2-1)<mp.mpf('1e-202'))
    leak=1-p4; ck('literal_U41_two_tape_aperture_escape',abs(leak/(2*outside)-1)<mp.mpf('1e-42') and leak>mp.mpf('1e-161'))
    samples[f'41:{base1},{base2}']=mp.nstr(leak,19)
print(json.dumps({'status':'PASS','checks':dict(nchecks),'literal_41_leak_samples':samples},indent=2,sort_keys=True))
