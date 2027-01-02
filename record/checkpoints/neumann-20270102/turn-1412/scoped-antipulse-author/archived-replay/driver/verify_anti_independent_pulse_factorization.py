#!/usr/bin/env python3
"""Finite calibrated anti-root pulse checks, NOT a proof of the N→∞ estimates."""
if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys, json, numpy as np, mpmath as mp
from scipy.linalg import expm
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'inverse-global'/'periodic-center-scattering'))
from verify_periodic_center_scattering import L,lam,Ps,Pu,deck,bare,symbol,weyl
mp.mp.dps=200

def require(c,m):
    if not c:raise RuntimeError(m)

def check(N,h,ts,bs):
    tau=.002 # deliberately nonliteral diagnostic strength to expose phase/sign errors
    M=bare(N);co=symbol();W={k:weyl(N,*k).toarray() for k in co}; I=np.eye(N,dtype=complex)
    def U(x):
        y=L*x;v=np.array([float(mp.fmod(t,N)) for t in y]);A=sum(c*np.exp(2j*np.pi*np.dot(k,v)/N)*W[k] for k,c in co.items());return expm(1j*N*tau*A)@M
    def G(z):
        a,b=deck(z);u=-b;l=a;uu=u%N;ll=l%N;sg=(-1)**((u*l-uu*ll)//N);return sg*weyl(N,uu,ll).toarray()
    def P(x,q):
        if q<0:return P((L**q)*x,-q).conj().T
        F=I.copy();v=x.copy()
        for _ in range(q):F=U(v)@F;v=L*v
        return F
    def H(b,x):
        s=Ps*b;u=-Pu*b;J=20
        Sm=P(x,J).conj().T@P(x+s,J);Tm=P(x,-J).conj().T@P(x+u,-J)
        return Sm@G(b)@Tm.conj().T
    n=mp.matrix([17,-11]);x=(L**h+mp.eye(2))**-1*n
    ds=[(L**h+mp.eye(2))**-1*mp.matrix(b) for b in bs]
    xprime=x+sum((L**(-t)*d for t,d in zip(ts,ds)),mp.matrix([0,0]))
    z=(L**(2*h)-mp.eye(2))*x;zp=(L**(2*h)-mp.eye(2))*xprime
    direct=G(-zp)@P(xprime,2*h)
    pulse=I.copy(); bad=I.copy()
    for q in range(2*h):
        xq=L**q*x;V=U(xq);ins=None
        for t,b in zip(ts,bs):
            if q==t:ins=mp.matrix(b)
            if q==t+h:ins=-mp.matrix(b)
        if ins is None:pulse=V@pulse;bad=V@bad
        else:pulse=V@H(ins,xq)@pulse;bad=V@H(-ins,xq)@bad
    pulse=G(-z)@pulse;bad=G(-z)@bad
    err=abs(abs(np.trace(direct))-abs(np.trace(pulse))); wrong=abs(abs(np.trace(direct))-abs(np.trace(bad)))
    require(err<5e-9,'anti-root pulse placement mismatch')
    require(wrong>1e-5,'negative pulse sign control failed')
    return dict(N=N,h=h,pulse_dates=ts,winding_vectors=bs,modulus_error=float(err),wrong_sign_modulus_error=float(wrong))

if __name__=='__main__':
    inputs=[(3,48,[7,31],[(1,0),(2,-1)]),(5,54,[6,34],[(2,1),(-1,3)]),(7,56,[5,23,41],[(1,3),(-2,1),(3,-1)]),(5,35,[1,18],[(1,0),(1,1)])]
    print(json.dumps(dict(tau_nonliteral=.002,cases=[check(*args) for args in inputs]),indent=2))
