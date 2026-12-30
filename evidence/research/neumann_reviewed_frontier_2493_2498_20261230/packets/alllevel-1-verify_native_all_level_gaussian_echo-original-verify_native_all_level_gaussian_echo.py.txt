#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import math, json, os, sys
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigvalsh
from pathlib import Path
PI=np.pi
def need(test, tag):
    if not test: raise RuntimeError(tag)
def cutoff(g): return max(3,math.ceil(math.sqrt(43/g))+2)
def hermites(x,J):
    h0=(2**.25)*np.exp(-PI*x*x)
    yield h0
    prev=np.zeros_like(x)
    for j in range(J):
        nxt=np.sqrt(4*PI/(j+1))*x*h0 - math.sqrt(j/(j+1))*prev
        prev,h0=h0,nxt
        yield h0
def true_matrix(N,M,g,tw=False,badhalf=False):
    # Direct physical product basis, sum both integer Weyl labels. No orbit Gram used.
    X,Y=np.indices((N,M));X=X.ravel();Y=Y.ravel();D=N*M
    shifts=np.arange(-cutoff(g),cutoff(g)+1,dtype=float);wg=np.exp(-g*shifts**2);C=wg.sum()**2
    delta=1/N-1/M
    def box(w,n):
        return np.abs(np.exp(2j*PI*delta*w[:,None]*np.arange(n)[None,:]).mean(axis=1))**2
    chi=box(shifts,N)*box(shifts,M) if tw else np.ones(len(shifts))
    out=np.zeros((D,D))
    for p,l in enumerate(shifts.astype(int)):
        pos=(X/N-Y/M+(0 if badhalf else delta)*l/2)
        co=(wg*chi)@np.cos(2*PI*shifts[:,None]*pos[None,:]); cols=((X+l)%N)*M+(Y+l)%M
        out[np.arange(D),cols]+=wg[p]*chi[p]*co/C
    return out, C
def columns(N,M,s,jmax):
    h=math.gcd(N,M);a=M//h;b=N//h;kap=b-a;L=math.lcm(N,M);eta=math.sqrt(kap/L)
    t=np.arange(L)
    W=np.empty((jmax+1,L,kap))
    for ro in range(kap):
        center=(a*s+ro*L)/kap
        # Tail outside every fixed retained Hermite turning region.
        zcut=math.ceil((13+math.sqrt(2*jmax))/max(1,L*eta)+3)
        vec=eta*(t[:,None]-center+L*np.arange(-zcut,zcut+1)[None,:])
        for j,hj in enumerate(hermites(vec,jmax)): W[j,:,ro]=math.sqrt(eta)*hj.sum(axis=1)
    return W
def sample_column(N,M,s,ro,j):
    # Direct twisted section sampler independent of the orbit center parameterization.
    h=math.gcd(N,M);K=N-M;a=M//h;kap=K//h;L=math.lcm(N,M);beta=N/M
    J=np.arange(N)[:,None,None];B=np.arange(M)[None,:,None];d0=J-B
    z=np.arange(-25,26)[None,None,:];d=d0+M*z;u=np.sqrt(beta/K)*(d-K*J/N)
    u=next(v for p,v in enumerate(hermites(u,j)) if p==j)
    r=(s+h*a*ro)%K
    f=(u*(d%K==r)).sum(axis=-1)/np.sqrt(N)
    return ((-1)**j)*math.sqrt(N*math.sqrt(kap/L))*f.ravel()
def thermal(N,M,theta):
    K=N-M;D=N*M;h=math.gcd(N,M);L=math.lcm(N,M);k=K//h
    g=PI*K/(2*D)*theta; E,C=true_matrix(N,M,g)
    Ew,Cw=true_matrix(N,M,g,tw=True)
    bad,_=true_matrix(N,M,g,badhalf=True)
    r=(theta-1)/(theta+1);delta=math.sqrt(1-r*r)/(math.sqrt(theta)*(k/L)*C)
    J=0 if r==0 else max(3, math.ceil(38/abs(math.log(abs(r)))))
    recon=np.zeros_like(E); ce=0; cnt=0
    for s in range(h):
        ids=np.array([((s+t)%N)*M+(t%M) for t in range(L)]); w=columns(N,M,s,J)
        block=sum(delta*(r**j)*(w[j]@w[j].T) for j in range(J+1))
        recon[np.ix_(ids,ids)]=block
        for ro in range(k):
            for j in range(min(2,J)+1):
                direct=sample_column(N,M,s,ro,j)
                v=np.zeros(D);v[ids]=w[j,:,ro]
                ce=max(ce,float(np.linalg.norm(direct-v)));cnt+=1
    er=float(np.linalg.norm(E-recon,ord='fro')/math.sqrt(K))
    need(er<5e-11,"Hermite reconstruction theta="+str(theta))
    need(ce<2e-12,"sample residue, parity or normalization")
    need(np.max(np.abs(bad-E))>1.e-6,"mutating half phase must be detected")
    need(np.max(np.abs(E-E.T))<1e-12,"E not Hermitian")
    eig=eigvalsh((E+E.T)/2,check_finite=False);mass=E.trace();need(mass>0,"signed trace")
    qs=np.arange(-cutoff(g*L*L),cutoff(g*L*L)+1)
    mass_formula=D*(np.exp(-g*L*L*qs*qs).sum())**2/C
    need(abs(mass-mass_formula)<2e-11*mass,"alias mass")
    u=Ew.reshape(N,M,N,M)/mass
    need(np.max(np.abs(np.einsum("abcb->ac",u)-np.eye(N)/N))<2e-12,"N marginal incomplete")
    need(np.max(np.abs(np.einsum("abad->bd",u)-np.eye(M)/M))<2e-12,"M marginal incomplete")
    if theta==1: need(int((eig>2e-10).sum())==K,"critical full rank K")
    if theta>=1: need(eig[0]>-2e-12,"positive failed")
    if theta<1: need(eig[0]<-1e-3,"subcritical sign not seen")
    return {"N":N,"M":M,"theta":theta,"matrix_error":er,"section_checks":cnt,"section_error":ce,
            "rank_at_critical":int((eig>2e-10).sum()) if theta==1 else None,
            "minus_trace_per_gap":float(-eig[eig<0].sum()/K),"thermal_target":max(0.,(1-theta)/4)}
def equal_case(n,g):
    E,C=true_matrix(n,n,g);R=E.trace()
    fft=np.fft.fft(np.eye(n))/math.sqrt(n)
    rng=np.random.default_rng(108+n)
    U=fft@np.diag(np.exp(2j*PI*rng.random(n)))@fft@np.diag(np.exp(2j*PI*rng.random(n)))
    Q=np.kron(U,np.conjugate(U));b=np.eye(n).ravel()/math.sqrt(n)
    need(np.linalg.norm(Q@b-b)<1e-12 and np.linalg.norm(E@b-b)<1e-12,"exact Bell exception")
    radial=eigvalsh(E-np.outer(b,b),check_finite=False)
    need(radial.min()>-2e-12,"subtraction is positive")
    # Fourier formula v=0 kept and Poisson tails at every v.
    bins=np.arange(n);bs=np.arange(-8,9)
    z=np.exp(-PI**2*(bins[:,None]+n*bs[None,:])**2/(g*n*n)).sum(1)
    z/=np.exp(-PI**2*bs*bs/g).sum()
    spec=np.sort((z[:,None]*z[None,:]).flatten())
    need(np.max(np.abs(np.sort(eigvalsh(E))-spec))<1e-11,"equal-level aliases")
    # A nonmixing control must retain a non-Bell return, so algebra does not prove (1).
    if R>1.1: need(abs(np.trace(E@np.eye(n*n))/R-1/R)>0.08,"nonmixing negative control")
    return {"n":n,"t":g*n*n,"mass":float(R),"bell":float(1/R)}
def orbit_exact():
    n=0;badg=0;badphase=0
    for M in range(3,19,2):
        for N in range(M+2,35,2):
            h=math.gcd(N,M);a=M//h;b=N//h;k=b-a;L=math.lcm(N,M)
            seen={((s+t)%N,t%M) for t in range(L) for s in range(h)}
            need(len(seen)==N*M==h*L,"orbit not a bijection")
            badg+=math.gcd(h,k)>1
            for s in range(h):
                for t in range(0,L,max(1,L//16)):
                    x,y=(s+t)%N,t%M
                    for u,l in [(1,-2),(-2,3),(3,1),(-1,-1)]:
                        phi=u*(F(2*x+l,2*N)-F(2*y+l,2*M))
                        one=F(u*(2*a*s-2*k*t-k*l),2*L)
                        need((phi-one).denominator==1,"ordinary half mismatch")
                        badphase+=(phi-F(u*(a*s-k*t),L)).denominator>1
                        n+=1
    need(badg>=1 and badphase>100,"insufficient gcd or half-phase stress")
    return {"rational_phase_checks":n,"reduced_flux_nonprimitive_level_pairs":badg,
            "half_phase_mutations_rejected":badphase}
def fejer_checks():
    rng=np.random.default_rng(81);tests=0
    for n in [5,21,66]:
        phi=rng.random(n);weights=rng.random(n);weights/=weights.sum()
        for T in (1,3,7,17,29):
            ks=np.arange(-2*T+1,2*T);w=1-np.abs(ks)/(2*T)
            f=lambda k: np.abs(np.exp(2j*PI*np.asarray(k)[:,None]*phi[None,:])@weights)**2
            for A in (-88,-3,0,9,119,477):
                lhs=f(A+np.arange(1,T+1)).sum();mid=2*w@f(A+ks);rhs=2*w@f(ks)
                need(lhs<=mid+1e-9 and mid<=rhs+1e-9,"shifted Fejer majorant")
                tests+=1
    return tests
if __name__=="__main__":
    pairs=[(5,3),(9,3),(15,9),(21,3),(21,15),(35,21),(33,29)]
    out={"phase":orbit_exact(),"thermal":[thermal(N,M,t) for N,M in pairs for t in (.5,1.,2.)],
         "equal":[equal_case(n,g/n**2) for n in (3,7,13) for g in (.15,2.,18.,73.)],
         "shifted_fejer":fejer_checks()}
    far=[r for r in out["thermal"] if r["M"]>=15 and r["theta"]<1]
    need(all(abs(r["minus_trace_per_gap"]-r["thermal_target"])<5e-6 for r in far),"large-level negative mass")
    out["scope"]="Finite orbit, sampling, spectral/thermal and Fejer identities only; native asymptotic dynamics is analytic."
    print(json.dumps(out,indent=2))
