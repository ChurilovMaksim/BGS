"""Independent finite tests: real-line chirp integral, physical raw bare, UI and phase placement."""
import math, json, os
import numpy as np
from scipy import linalg as la, special
from collections import Counter
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v: raise AssertionError('independent phase-flow check failed')
C=Counter(); a=1/8; lam=3/2; rng=np.random.default_rng(4112719)
def w(t): return 16*np.maximum(0,1-4*np.abs(t-1.5))**2
# Integrate the defining oscillatory *real-line* kernel rather than using quantiles or a Jacobi-Anger summation.
X=8192; y,ww=np.polynomial.legendre.leggauss(12);x=(np.arange(-X,X)[:,None]+(y+1)/2).ravel()
wt=(np.broadcast_to(ww[None,:]/2,(2*X,12))).ravel()
rho=(a/(2*np.pi))*np.sinc(a*x/(2*np.pi))**2
base=wt*rho; offset=2*np.cos(lam*x);tail=4/(np.pi*a*X)
check(abs(sum(base)-1)<tail)
worst=0.
for s in (-2.1,-.38,0.,.21,.93,2.4):
    for t in (1.25,1.35,1.375,1.391,1.447,1.5,1.582,1.625,1.69,1.75):
        v=np.dot(base,np.exp(1j*t*(x+s*offset)))
        exact=1j*special.j1(2*t*s)*max(0.,1-abs(t-lam)/a)
        worst=max(worst,abs(v-exact));check(abs(v-exact)<tail+1e-8)
        C['independent_real_line_chirp_integrals']+=1
# Exact canonical scale relation: direct N-clock weight vs the d clock with modified compact weight.
for N in (41,83,167,313):
    d=N-2*round(math.sqrt(N)/2);j=np.arange(d);ang=np.remainder(rng.normal(size=d),2*np.pi)
    m=np.arange(N,2*N+1);tr=np.exp(1j*m[:,None]*ang).sum(axis=1)
    check(abs(np.dot(w(m/N),abs(tr)**2)/N**2-(d/N)**2*np.dot(w((d/N)*(m/d)),abs(tr)**2)/d**2)<1e-11)
    C['exact_clock_renormalizations']+=1
# Raw BGS metaplectic matrix, constructed in the position basis with modular inverse of 8.
# Select full physical eigenspaces via unitary Schur (no supplied bare multiplicity or spectrum formula).
for N in (41,83):
    ix=np.arange(N); q=(3*ix[:,None]**2-2*ix[:,None]*ix+3*ix**2)%N
    M=np.exp(2j*np.pi*((-pow(8,-1,N)*q)%N)/N)/np.sqrt(N)
    check(la.norm(M.conj().T@M-np.eye(N),2)<1e-11)
    S,Q=la.schur(M,output='complex');j=np.argsort(np.angle(np.diag(S))%(2*np.pi),kind='stable')
    Q=Q[:,j];bare=np.diag(S)[j];bare=bare/abs(bare)
    k=2*round(np.sqrt(N)/2);d=N-k
    Bangle=np.remainder(np.arange(d)*2*np.pi/d+.033,2*np.pi); ga=la.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    b=ga@np.diag(np.exp(1j*Bangle))@ga.conj().T; ex=np.linspace(-15,15,k)
    label=np.argsort(np.r_[Bangle,np.remainder(lam*ex,2*np.pi)],kind='stable')
    pr=np.empty(N,dtype=complex);pr[label]=bare
    Qprov=la.block_diag(ga,np.eye(k));Qembed=Q@Qprov[:,label].conj().T
    exact=Qprov@np.diag(pr)@Qprov.conj().T
    check(la.norm(Qembed@exact@Qembed.conj().T-M,2)<1e-10)
    db=np.remainder(np.cumsum(1+rng.uniform(-.35,.35,d))*2*np.pi/d,2*np.pi);m=np.arange((5*N+3)//4,7*N//4+1);ph=2*np.pi*np.arange(4*N+1)/(4*N+1)
    phase=np.exp(-1j*ph[:,None]*m); grid=np.linspace(-.9,1.1,13);arr=[]
    for s in grid:
        XB=la.expm(1j*s*(exact[:d,:d]+exact[:d,:d].conj().T)/N)@np.diag(np.exp(1j*db))
        angB=np.angle(la.eigvals(XB));angE=(ex+2*s*pr[d:].real)/N
        bt=np.exp(1j*m[:,None]*angB).sum(axis=1);et=np.exp(1j*m[:,None]*angE).sum(axis=1)
        v=w(m/N)*bt*np.conj(et)/N**2;cross=phase@v
        check(abs(np.mean(abs(cross)**2)-np.vdot(v,v))<1e-12)
        upper=(k/N)**2*np.max(w(m/N))*np.dot(w(m/N),abs(bt)**2)/N**2
        check(np.vdot(v,v).real<=upper+1e-12); arr.append(abs(cross)**2)
        C['deterministic_placement_kernel_and_norm']+=len(m)
        for jj in (1,len(ph)//5):
            phi=ph[jj]; Xall=la.block_diag(np.diag(np.exp(1j*db)),np.diag(np.exp(1j*(ex/N+phi))))
            Y=la.expm(1j*s*(M+M.conj().T)/N)@(Qembed@Xall@Qembed.conj().T)
            tr=np.exp(1j*m[:,None]*np.angle(la.eigvals(Y))).sum(axis=1)
            check(max(abs(tr-bt-np.exp(1j*m*phi)*et))<1e-9)
            ene=np.dot(w(m/N),abs(tr)**2)/N**2
            check(abs(ene-(np.dot(w(m/N),abs(bt)**2+abs(et)**2)/N**2+2*cross[jj].real))<1e-9)
            C['direct_raw_bare_cross_and_self_decompositions']+=len(m)
    arr=np.array(arr)
    best=np.argmin(arr.sum(axis=0));check(arr[:,best].max()<=arr.sum(axis=0).mean()+1e-14)
# Covariance/bounded-energy envelope is a Palm/weighted pair estimate, not guaranteed by weak data.
for N in (41,83,167):
    for a0 in (0.,.25,.65,1.):
        theta=2*np.pi*np.arange(N)/N
        n=round(a0*N); theta[:n]=rng.uniform(0,2*np.pi/N,n)
        bins=np.bincount(np.floor((theta%(2*np.pi))*N/(2*np.pi)).astype(int),minlength=N)
        for _ in range(5):
            speed=rng.uniform(-1,1,N);mm=np.arange(N,2*N+1);t=mm/N
            E=np.exp(1j*mm[:,None]*theta);cw=w(t)*t*t
            kernel=(E.T*cw)@E.conj();z=(np.dot(cw,abs(E@speed)**2)/N**2).real
            C['direct_velocity_palm_kernel_cases']+=1
            check(abs(z-((speed@kernel@speed).real/N**2))<5e-10)
            check(z<=np.abs(kernel).sum()/N**2+1e-11);check(np.abs(kernel).sum()/N**2<125*np.dot(bins,bins)/N)
print(json.dumps(dict(**C,real_line_worst_abs_error=round(float(worst),9),real_line_analytic_tail_bound=round(float(tail),9),status='PASS'),sort_keys=True,indent=2))
