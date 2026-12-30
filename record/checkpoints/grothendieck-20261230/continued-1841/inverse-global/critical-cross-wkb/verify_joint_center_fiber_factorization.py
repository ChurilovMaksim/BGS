#!/usr/bin/env python3
if not __debug__: raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys,argparse,json,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'coherent-cross-echo'))
from verify_native_fixed_difference_echo import basef,section,norm

def require(c,m):
    if not c:raise RuntimeError(m)
def check(N,M,a,b,bad):
    K=N-M;beta=N/M;j=np.arange(N)[:,None];k=np.arange(M)[None,:];d=j-k
    f=lambda q,d:basef(K,q,d)
    def samp(a,b,f):
        q=(j+a)/N
        return sum(np.exp(-2j*np.pi*b*t)*f(q,d+t*M) for t in range(-15,16))/np.sqrt(N)
    p=np.arange(256)[None,None,:]/256;p0=(k+a)/M
    Y=0
    for t in range(-7,8):
        dt=d+t*M;pt=p0-t
        val=np.mean(np.exp(2j*np.pi*(K*pt[:,:,None]-dt[:,:,None])*p)*section(K,-p,pt[:,:,None]),axis=2)
        Y+=np.exp(-2j*np.pi*b*t)*np.sqrt(beta/N)*val
    def D(n):
        x=np.arange(n)
        return np.exp(2j*np.pi*(x[:,None]+a)*(x[None,:]+b)/n)/np.sqrt(n)
    E=D(N)@samp(b,a if bad=='Fourier' else -a,f)@D(M).conj().T
    err=norm(E-Y);require(err<1e-10,'false twisted Fourier input center')
    c=2
    z=samp(a,b+(-1 if bad=='chirp' else 1)*c*a,lambda q,d:np.exp(2j*np.pi*c/2*(N*q*q-(N*q-d)**2/M))*f(q,d))
    w=np.exp(2j*np.pi*c/2*((j+a)**2/N-(k+a)**2/M))*samp(a,b,f)
    ec=norm(w-z);require(ec<1e-10,'false twisted chirp center shear')
    u,l=3,-2
    j2=(j+l)%N;h=(j+l-j2)//N;k2=(k-l)%M;g=(k-l-k2)//M
    X=samp(a,b,f)
    V1=samp(a,b,lambda q,d:np.exp(2j*np.pi*u*(q+l/(2*N)))*f(q+l/N,d+l))
    W1=np.exp(2j*np.pi*(u*(j+a+l/2)/N+b*h))*X[j2,k]
    V2=samp(a,b,lambda q,d:np.exp(2j*np.pi*u*(q+(K*q-d-l/2)/M))*f(q,d+l))
    W2=np.exp(2j*np.pi*(u*(k+a-l/2)/M+((1 if bad=='Weyl' else -1)*b*g)))*X[j,k2]
    e1=norm(V1-W1);e2=norm(V2-W2);require(e1<1e-10 and e2<1e-10,'false twisted signed Weyl boundary phase')
    return dict(N=N,M=M,a=a,b=b,fourier_error=err,chirp_error=ec,Weyl1_error=e1,Weyl2_error=e2)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--bad',choices=['Fourier','chirp','Weyl'],default='');args=parser.parse_args()
    pairs=[(5,3),(7,3),(11,9),(13,9)] if not args.bad else [(5,3)]
    out=[check(N,M,a,b,args.bad) for N,M in pairs for a,b in [(.14,.37),(.71,-.25)]]
    if args.bad: raise RuntimeError('negative control did not fail as intended')
    print(json.dumps(out,indent=2))
