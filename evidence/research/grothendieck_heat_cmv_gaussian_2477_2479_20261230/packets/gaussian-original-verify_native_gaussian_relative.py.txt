#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
import numpy as np, math, itertools as it, json, argparse,sys
def req(b,t):
    if not b:raise RuntimeError(t)
def phasecheck(N,M,j,k,u,l,bad=False):
    D=N*M;K=N-M;x=M*j-N*k
    if bad:x=M*j+N*k
    p=F(u*(2*j+l),2*N)-F(u*(2*k+l),2*M)
    q=F(u*(2*x-K*l),2*D)
    req((p-q).denominator==1,'relative CRT phase')
def kernel(N,M,g,uniform=False):
    K=N-M;D=N*M; B=math.ceil(math.sqrt(42/g));k=np.arange(-B,B+1)
    w=np.exp(-g*k*k); C=w.sum()**2
    if uniform:
        for n in (N,M):
            # Real absolute square of the exact character average on each coordinate.
            z=np.exp(2j*np.pi*(-K/D)*np.arange(n)[:,None]*k[None,:]).mean(axis=0)
            w*=abs(z)**2
    wr=np.zeros(D);np.add.at(wr,k%D,w)
    ft=np.fft.ifft(wr)*D;j=np.arange(D);A=np.zeros((D,D),complex)
    for l,a in zip(k,w):
        A[j,(j-K*l)%D]+=a*ft[(j-K*l//2)%D]
    return A/C,C
def lifted(N,M,g,C):
    D=N*M;K=N-M;a=g/K**2;b=np.pi**2/(4*g*D**2)
    B=int(np.ceil(np.sqrt(42/min(a,b)))); x=np.arange(-B,B+1)
    A=np.zeros((D,D))
    for rho in range(K):
        z=x[x%K==rho]
        v=np.exp(-a*(z[:,None]-z[None,:])**2-b*(z[:,None]+z[None,:])**2)
        np.add.at(A,((z%D)[:,None],(z%D)[None,:]),v)
    return A*np.sqrt(np.pi/g)/C
def source(A,N,M):
    j=np.array([(M*n-N*m)%(N*M) for n,m in it.product(range(N),range(M))])
    req(len(set(j))==N*M,'CRT bijection')
    return A[np.ix_(j,j)]
def marg(A,N,M):
    P=source(A,N,M).reshape(N,M,N,M)
    return np.einsum('irjr->ij',P),np.einsum('iris->rs',P)
def l1(A):return float(np.linalg.svd(A,compute_uv=False).sum())
def sumtail(x):return float((sum(np.exp(-x*np.arange(-20,21)**2)))**2-1)
def case(N,M,t):
    D=N*M;K=N-M;g=t*K/D
    A,C=kernel(N,M,g);B=lifted(N,M,g,C)
    e=float(np.max(abs(A-B)));req(e<2e-10,'lifted Poisson kernel')
    ev=np.linalg.eigvalsh(A);req(np.max(abs(A-A.conj().T))<1e-10,'Gaussian Hermitian')
    req(ev[0]>-1e-9 and ev[-1]<1+1e-9,'Gaussian positive contraction')
    tr=float(np.trace(A).real); expected=D*(1+sumtail(g*D*D))/C
    req(abs(tr-expected)<1e-9,'Gaussian exact trace')
    if abs(t-np.pi/2)<1e-12:req(np.sum(ev>1e-8)==K,'minimum Gaussian exact rank')
    p,q=marg(A/tr,N,M)
    ne=l1(p-np.eye(N)/N);me=l1(q-np.eye(M)/M)
    req(ne<=2*sumtail(g*M*M)+1e-10 and me<=2*sumtail(g*N*N)+1e-10,'Gaussian partial trace bound')
    U,_=kernel(N,M,g,True);u,v=marg(U/tr,N,M)
    ue=max(l1(u-np.eye(N)/N),l1(v-np.eye(M)/M))
    req(ue<1e-9 and abs(np.trace(U)-tr)<1e-9,'uniform twirl marginals')
    return dict(N=N,M=M,t=t,kernel_error=e,min_eig=float(ev[0]),max_eig=float(ev[-1]),trace=tr,rank=int(np.sum(ev>1e-8)),N_marg_error=ne,M_marg_error=me,uniform_error=ue)
def physical_mark():
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'signed-coproduct-recovered'))
    from verify_native_signed_difference_level_coproduct import bare,symmat,symbol
    from scipy.linalg import expm
    N,M=5,3;D=N*M;K=N-M;g=np.pi*K/(2*D)
    A,C=kernel(N,M,g);Ua,_=kernel(N,M,g,True)
    p=symbol();tau=.021
    def orig(n):return np.exp(2j*np.pi*(3*n-1)/8)*expm(1j*tau*n*symmat(n,p).toarray())@bare(n)
    UN,VM=orig(N),orig(M);eps=0.
    B=math.ceil(math.sqrt(42/g))
    def z(n,U,k,l):
        j=np.arange(n);return np.sum(np.exp(2j*np.pi*k*(j+l/2)/n)*U[(j+l)%n,j])
    def chi(k,l):
        return math.prod(abs(np.exp(2j*np.pi*(-K/D)*np.arange(n)*d).mean())**2 for d in (k,l) for n in (N,M))
    for m in (-2,1,3):
        X=np.linalg.matrix_power(UN,m);Y=np.linalg.matrix_power(VM,m)
        Q=np.kron(X,Y.conj());r=np.trace(source(A,N,M)@Q);s=np.trace(source(Ua,N,M)@Q)
        calc=0j;calc_u=0j
        for k,l in it.product(range(-B,B+1),repeat=2):
            c=np.exp(-g*(k*k+l*l))*z(N,X,k,l)*np.conj(z(M,Y,k,l))/C
            calc+=c;calc_u+=c*chi(k,l)
        eps=max(eps,abs(r-calc),abs(s-calc_u))
    req(eps<1e-9,'physical all clock Gaussian marks')
    return float(eps)
def equal_level(bad=False):
    data=[]
    for n,g in ((3,.02),(5,.03),(7,.2)):
        B=math.ceil(math.sqrt(42/g));k=np.arange(-B,B+1);w=np.exp(-g*k*k);C=w.sum()**2
        wr=np.zeros(n);np.add.at(wr,k%n,w)
        ft=(np.fft.ifft(wr)*n).real
        ev=(ft[:,None]*ft[None,:])/C
        req(ev.min()>-1e-10 and ev.max()<1+1e-10,'same-level Gaussian positivity')
        expected=n*n*(1+sumtail(g*(n*n if not bad else n**4)))/C
        req(abs(ev.sum()-expected)<1e-9,'same-level exact period trace')
        data.append(dict(n=n,gamma=g,trace=float(ev.sum()),min_eig=float(ev.min())))
    return data
def run():
    phases=0
    for N,M in [(3,1),(5,3),(7,3),(9,7),(11,7),(13,9)]:
        for j,k,u,l in it.product(range(N),range(M),range(-2,3),range(-2,3)):
            phasecheck(N,M,j,k,u,l);phases+=1
    pos=[case(N,M,t) for N,M in [(3,1),(5,3),(7,3),(9,7),(13,9),(21,19)] for t in (np.pi/2,2.)]
    neg=[]
    for N,M in [(11,9),(21,19),(23,19)]:
        for t in (.7,1.2):
            A,_=kernel(N,M,t*(N-M)/(N*M)); ev=float(np.linalg.eigvalsh(A)[0])
            req(ev< -1e-5,'below-threshold negative control')
            neg.append(dict(N=N,M=M,t=t,min_eig=ev))
    print(json.dumps(dict(exact_phase_count=phases,positive_cases=pos,negative_cases=neg,physical_NONLITERAL_error=physical_mark(),same_level=equal_level()),sort_keys=True))
def adverse(x):
    if x=='phase':phasecheck(5,3,1,1,1,1,True)
    elif x=='positivity':
        A,_=kernel(11,9,.7*2/99);req(np.linalg.eigvalsh(A)[0]>=0,'below threshold not PSD')
    elif x=='marginal':
        A,_=kernel(11,9,np.pi*2/(2*99));p,q=marg(A/np.trace(A),11,9);req(l1(p-np.eye(11)/11)<1e-9,'untwirled marginal fails')
    elif x=='rank':
        A,_=kernel(21,19,np.pi*2/(2*399));req(np.sum(np.linalg.eigvalsh(A)>1e-8)==1,'false coherent rank one')
    elif x=='period':equal_level(True)
    else:raise RuntimeError('unknown adverse')
    raise RuntimeError('adverse unexpectedly survived')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=('phase','positivity','marginal','rank','period'));a=p.parse_args()
    adverse(a.adverse) if a.adverse else run()
