"""Exact frequency dissociation and discrete L1 dual/native clock convolution checks."""
import numpy as np
def require(ok,label):
    if not ok: raise ArithmeticError(label)
# Exact subset sums certify the {-1,0,1} dissociation for the finite example.
x,y=1,0
A={(0,0)}
for k in range(18):
    B={(a+x,b+y) for a,b in A}
    require(not A.intersection(B),("L^T dissociation",k))
    A|=B
    x,y=3*x-2*y,-4*x+3*y
require(len(A)==2**18, "subset count")
# Periodic convolution scaled by averaging over the auxiliary FFT grid.
# Spectral sample is deterministic, not a kicked cat, to isolate identities.
err=0.
for N in (5,17,49):
    D=64*N
    x=(19*np.arange(N)**2+13*np.arange(N))%D
    m=np.arange((5*N+3)//4, 7*N//4+1)
    sqrtw=4*np.maximum(0,1-4*np.abs(m/N-1.5))
    t=np.arange(D)
    E=np.exp(2j*np.pi*m[:,None]*t[None,:]/D)
    phi=(sqrtw @ E)/N
    F=np.sum(phi[(t[None,:]-x[:,None])%D],axis=0)
    sig=np.divide(np.conj(F),np.abs(F),out=np.zeros_like(F),where=np.abs(F)>1e-14)
    alpha=sqrtw*(E @ sig)/D
    B=alpha @ np.conj(E[:,x])
    lhs=np.mean(B)
    rhs=np.mean(np.abs(F))
    require(np.max(np.abs(B))<=N*np.mean(np.abs(phi))+1e-11,"op")
    require(np.sum(np.abs(alpha[sqrtw>0]/sqrtw[sqrtw>0])**2)<=1+1e-12,"Parseval")
    V=np.sum((sqrtw*np.abs(np.mean(E[:,x],axis=1)))**2)
    require(abs(np.mean(np.abs(F)**2)-V)<2e-11,"V norm")
    err=max(err,abs(lhs-rhs))
require(err<1e-11,"dual identity")
print("PASS exact dissociation",len(A),"subsets; discrete L1 dual max residual",err)
