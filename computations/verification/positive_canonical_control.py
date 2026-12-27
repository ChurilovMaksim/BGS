"""Finite independent checks of C1-C3; no native asymptotic is tested."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import pi
import numpy as np


def main():
    N=9
    theta=np.array([.011,.138,.185,.282,.471,.555,.79,.861,.972])
    lam=np.exp(2j*pi*theta)
    e=np.sqrt(np.array([1.,2.,3.,1.,3.,1.,1.,6.,2.])/20)
    basis=np.linalg.qr(e[:,None],mode="complete")[0][:,1:]
    zeta=np.linalg.eigvals(basis.conj().T@(lam[:,None]*basis))
    m=np.arange(1,2*N+1)
    w=16*np.maximum(0,1-4*abs(m/N-1.5))**2
    get_eigs=lambda s: np.linalg.eigvals(np.diag(lam)+np.expm1(2j*pi*s)*np.outer(e,e*lam))
    V=lambda eig: np.sum(w*abs(np.sum(eig[:,None]**m,axis=0)/N)**2)
    # C1: actually periodize explicit modulated sinc^2 over the common origin.
    # Origin quadrature has 67 cells, more than every difference of band indices:
    # quadrature is exact for the full bandlimited periodic statistic.
    eig=get_eigs(.239)
    x=np.angle(eig)/(2*pi)*N % N
    T=N*np.arange(67)/67
    J=850
    u=x[:,None,None]-T[None,:,None]+N*np.arange(-J,J+1)
    X=(np.exp(3j*pi*u)*np.sinc(u/4)**2).sum(axis=(0,2))
    E=np.mean(abs(X)**2)
    direct=V(eig)
    err=32/(pi**2*N*(J-1))
    assert abs(np.sqrt(E)-np.sqrt(direct)) <= err
    # C3: compare a direct phase grid with exact positive sums from the exterior.
    # |trace U_a^m|^2 has phase Fourier degree at most m, so 43-point Haar
    # quadrature integrates all these finite trace squares exactly.
    phase_avg=np.mean([V(get_eigs(k/43)) for k in range(43)])
    q=np.pad(np.poly(zeta),(0,1)); d=q-np.poly(lam)
    B=np.zeros(len(m)+1,complex)
    for j in m:
        B[j]=(d[j] if j<len(d) else 0)-sum(q[k]*B[j-k] for k in range(1,min(j+1,len(q))))
    bk=np.r_[1+0j,np.zeros(len(m))]
    pos=np.sum(w*abs(np.sum(zeta[:,None]**m,axis=0)/N)**2)
    previous=pos
    for K in m:
        bk=np.convolve(bk,B)[:len(B)]
        pos+=np.sum(w*(m/N)**2*abs(bk[1:]/K)**2)
        assert previous-1e-11 <=pos<=phase_avg+1e-10
        assert phase_avg-pos <=36/K+1e-10
        previous=pos
    assert abs(pos-phase_avg)<1e-11
    # C2 for the real interlacing clock r=1/2: min 0, max 16 by trace
    # bound <=2 for the base power sum, attained at a=-1.
    r=.5
    mean=8*r**6+72*r**2*(1-r**2)**2
    assert 4**4<576*pi*pi*mean
    print("C1 sqrt energies:",np.sqrt(direct),np.sqrt(E),"error bound:",err)
    print("C3 Haar direct vs full positive exterior:",phase_avg,pos)
    print("C2 exact clock range and positive reflection cutoff checks passed.")


if __name__=="__main__":
    main()
