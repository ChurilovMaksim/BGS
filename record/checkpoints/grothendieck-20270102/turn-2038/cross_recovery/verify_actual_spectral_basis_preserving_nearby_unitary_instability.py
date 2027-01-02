import json
import math
import numpy as np


def need(x, why):
    if not x:
        raise RuntimeError(why)


def discrepancy(x):
    y=np.sort(np.mod(x,2*np.pi))/(2*np.pi)
    n=len(y)
    d=np.r_[0,np.arange(n)/n-y,np.arange(1,n+1)/n-y]
    return float(d.max()-d.min())


def one(N,L,D=None):
    rng=np.random.default_rng(411+N+(D or 0))
    x=2*np.pi*(np.arange(N)+.5)/N
    theta0=x+0.07/np.log(N)*np.sin(x)+0.03/np.log(N)*np.cos(2*x)
    theta=np.sort(theta0)
    bN=math.ceil(N**.25)
    mask=np.zeros(N,dtype=bool);mask[::bN]=True
    res=theta[mask];core=theta[~mask]
    M=len(res);C=len(core)
    R=round(1.5*N) if D is None else round(N/D)
    modes=np.r_[np.arange(-L,0),np.arange(1,L+1)]
    E=np.exp(1j*modes[:,None]*res)
    V=np.conj(E).T
    G=E@V/M
    need(np.linalg.norm(G-np.eye(2*L),2)<.25,'reservoir Gram')
    best=None
    orig=np.exp(1j*modes[:,None]*core).sum(axis=1)
    z=core*R/(2*np.pi)
    lower=np.floor(z)
    p=z-lower
    for _ in range(20):
        grid=(lower+(rng.random(C)<p)).astype(int)
        rounded=grid*2*np.pi/R
        # Deterministic noncoincident splitting within 1/N^2, avoiding binary64 collisions.
        order=np.argsort(grid,kind='stable')
        _,starts,counts=np.unique(grid[order],return_index=True,return_counts=True)
        offsets=(np.arange(C)-np.repeat(starts,counts)+1)/(np.repeat(counts,counts)+1)
        rounded[order]+=offsets*N**-2
        defect=(orig-np.exp(1j*modes[:,None]*rounded).sum(axis=1))/(1j*modes)
        norm=np.linalg.norm(defect)
        if best is None or norm<best[0]:
            best=(norm,rounded,defect)
    norm,rounded,r=best
    need(norm<10*math.sqrt(L/N)*(D or 1.0),'small rounded short defect')
    c=np.zeros(2*L,dtype=complex)
    for _ in range(12):
        shift=(V@c).real/M
        phase=np.exp(1j*modes[:,None]*shift)
        f=np.sum(E*np.expm1(1j*modes[:,None]*shift),axis=1)/(1j*modes)
        Jacob=(E*phase)@V/M
        err=f-r
        step=np.linalg.solve(Jacob,-err)
        step=(step+np.conj(step[::-1]))/2
        c+=step
        if np.max(np.abs(err))<1e-12:break
    shift=(V@c).real/M
    newres=res+shift
    theta1=np.r_[newres,rounded]
    low0=np.exp(1j*modes[:,None]*theta).sum(axis=1)
    low1=np.exp(1j*modes[:,None]*theta1).sum(axis=1)
    err=np.max(np.abs(low0-low1))
    need(err<1e-8,'exact low moment numerical restoration')
    need(np.max(np.abs(shift))<=math.sqrt(2*L)*np.linalg.norm(c)/M+1e-14,'reservoir Cauchy correction scale')
    need(np.linalg.norm(c)<3*norm+1e-12,'reservoir inverse Gram correction')
    if N>=68921:
        need(np.max(np.abs(shift))<1/N*(D or 1.),'asymptotic reservoir smaller than grid scale')
    need(np.max(np.abs(rounded-core))<=2*np.pi/R+N**-2,'core displacement')
    need(np.min(np.diff(np.sort(np.mod(theta1,2*np.pi))))>0,'simple numerical phases')
    clocks=[m for m in range(math.ceil(1.25*N),math.floor(1.75*N)+1) if m%R==0]
    lowerV=0.
    traceV=0.
    for m in clocks:
        pc=np.exp(1j*m*rounded).sum()
        pr=np.exp(1j*m*newres).sum()
        need(abs(pc-C)<C*m*N**-2+1e-8,'coherent core')
        w=16*max(0,1-4*abs(m/N-1.5))**2
        lowerV+=w*(max(0,C-M-C*m*N**-2)/N)**2
        traceV+=w*abs(pc+pr)**2/N**2
    need(lowerV<=traceV+1e-8,'canonical spike lower bound')
    return dict(N=N,L=L,R=R,D=D,M=M,defect=float(norm),low_error=float(err),
                gram_error=float(np.linalg.norm(G-np.eye(2*L),2)),
                max_res_shift=float(np.max(np.abs(shift))),max_core_shift=float(np.max(np.abs(rounded-core))),
                old_discrepancy=discrepancy(theta),new_discrepancy=discrepancy(theta1),
                coherent_clock_count=len(clocks),lowerV=float(lowerV),partialV=float(traceV))


out=[one(N,L,D) for N,L in [(401,1),(1681,2),(4001,3),(68921,3)] for D in [None,5,20]]
print(json.dumps(dict(cases=out,scope='toy empirical inputs, deterministic seeded rounding existence witness, numerical exact low trace correction; no native actual spectrum computed'),indent=2))
