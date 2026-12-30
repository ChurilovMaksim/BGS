#!/usr/bin/env python3
if not __debug__: raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys,math,json,argparse
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'coherent-cross-echo'))
from verify_native_fixed_difference_echo import basef,sample,F,C,section,norm

def require(c,m):
    if not c: raise RuntimeError(m)
def bloch(N,M,a,b,f):
    q=(np.arange(N)[:,None]+a)/N;r=np.arange(M)[None,:]
    T=math.ceil((N+M+65)/M)
    return sum(np.exp(-2j*np.pi*b*t)*f(q,r+t*M) for t in range(-T,T+1))/np.sqrt(N)
def check(N,M,bad=''):
    K=N-M;beta=N/M;j=np.arange(N)[:,None];k=np.arange(M)[None,:];q=j/N;d=j-k
    f=lambda q,d:basef(K,q,d)
    X=sample(N,M,f);T=192;p=np.arange(T)[None,None,:]/T
    out=np.zeros_like(X)
    for a in range(-4,5):
        da=d+a*M;p0=(j-da)/M
        if bad=='dilation': p0=q+0*da
        val=np.mean(np.exp(2j*np.pi*(K*p0[:,:,None]-da[:,:,None])*p)*section(K,-p,p0[:,:,None]),axis=2)
        out+=val*np.sqrt(beta/N)
    ef=norm(F(N)@X@F(M).conj().T-out)
    require(ef<1e-10,'false exact Fourier dilation')
    xp=sample(N,M,lambda q,d:np.exp(2j*np.pi*(-K*q*q+2*q*d-(d-K*q)**2/M))*f(q,d))
    ec=norm(C(N,2)@X@C(M,2).conj().T-xp)
    require(ec<1e-10,'false exact corrected chirp')
    maxcen=maxgl=0.;wind=0
    for a,b in [(.14,.37),(.71,-.25),(-.21,.53)]:
        z=bloch(N,M,a,b,f)
        A=lambda q,d:np.exp(2j*np.pi*N*q)*f(q,d)
        B=lambda q,d:f(q,d+M)
        e=max(norm(bloch(N,M,a,b,A)-np.exp(2j*np.pi*a)*z),norm(bloch(N,M,a,b,B)-np.exp(2j*np.pi*b)*z),norm(bloch(N,M,a,b+1,f)-z))
        require(e<1e-10,'false central character');maxcen=max(maxcen,e)
        r=np.arange(M);rp=(r-K)%M;h=(r-K-rp)//M
        wind=int(h.sum())
        require(wind==-K,'false determinant winding')
        y=np.concatenate((z[1:],(z[0,rp]*np.exp(((-1 if bad=='gluing' else 1)*2j*np.pi*b)*h))[None,:]),axis=0)
        eg=norm(bloch(N,M,a+1,b,f)-y)
        require(eg<1e-10,'false Bloch gluing sign');maxgl=max(maxgl,eg)
    # Direct Parseval: integrate a by common uniform quadrature and b by DFT,
    # compare independent q-cell / coefficient norm with no phase gluing used.
    Q=128;Bs=64;L=0.;R=0.
    for a in (np.arange(Q)+.5)/Q:
        qa=(np.arange(N)[:,None]+a)/N;r=np.arange(M)[None,:]
        T=math.ceil((N+M+65)/M)
        aa=np.zeros((Bs,N,M),complex)
        for t in range(-T,T+1):
            c=f(qa,r+t*M)/np.sqrt(N)
            if bad=='parseval' and t!=0:c*=2
            aa[t%Bs]+=c
            R+=norm(f(qa,r+t*M)/np.sqrt(N))**2/Q
        L+=norm(np.fft.fft(aa,axis=0))**2/(Q*Bs)
    require(abs(L-R)<1e-10,'false joint Bloch Parseval')
    return dict(N=N,M=M,fourier_error=ef,chirp_error=ec,center_error=maxcen,gluing_error=maxgl,winding=wind,parseval_error=abs(L-R))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--bad',choices=['dilation','gluing','parseval'],default='');args=parser.parse_args()
    cases=[(5,3),(7,3),(11,9),(13,9),(19,17),(23,19)] if not args.bad else [(5,3)]
    out=[check(N,M,args.bad) for N,M in cases]
    if args.bad: raise RuntimeError('negative control did not fail as intended')
    print(json.dumps(out,indent=2))
