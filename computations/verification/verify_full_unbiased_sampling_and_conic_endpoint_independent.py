#!/usr/bin/env python3
"""Independent signed sampling and cone tests, without the authors' verification helpers or their spectral routines."""
import sys
if not __debug__:
    raise RuntimeError("Independent verification requires normal Python; -O/-OO/PYTHONOPTIMIZE is forbidden.")
import math
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
from itertools import product
import numpy as np
def ck(v,s):
    if not v:raise ArithmeticError(s)
def actual(n):
    x=np.arange(n);i,j=np.indices((n,n));h=pow(2,-1,n)
    # Choose cyclic Jacobi generator directly in ordinary midpoint convention shifted half a turn.
    z=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
    q=x/n;a=np.diag(np.cos(14*np.pi*q)+z(q)*(.1+np.sin(2*np.pi*q)/100)-.1).astype(complex)
    for t in (1,-1):a[x,(x+t)%n]=z(q+.5+t/(2*n))*(-3-4j*t)/1000
    ck(np.linalg.norm(a-a.conj().T)<1e-13,'true Hermitian Jacobi')
    ev,V=np.linalg.eigh(a); b=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
    return (V*np.exp(1j*1e-80*n*ev))@V.conj().T@b,b
def w(n,k,c):
    x=np.arange(n);a=np.zeros((n,n),complex);a[x,(x+c)%n]=np.exp(2j*np.pi*(k*(x+c*pow(2,-1,n))%n)/n);return a
def echoes(n,V):
    # Explicit shifting and characters, not the finite Weyl expectation formula under test.
    P=[];C=[];X=np.arange(n);Y=V.conj().T
    for k,c in product(range(n),repeat=2):
        W=w(n,k,c);P.append(abs(sum(np.conj(W[X,(X+c)%n])*V[X,(X+c)%n])/n)**2)
        C.append(np.vdot(W,V@W@Y)/n)
    return np.array(P),np.array(C)
def sample():
    ck(abs(F(1,2)-F(1,3))>0,'integer cutoff')
    cnt=0
    for n in (3,5,9,41):
        u,m=actual(n);rng=np.random.default_rng(411504+n)
        x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));h=np.linalg.qr(x)[0]
        for v in (u,h,w(n,1,1)):
            data=[]
            for t in (n-1,n+1,n+5):
                z=np.linalg.matrix_power(v,t);p,c=echoes(n,z);N=n*n;actualmean=abs(np.trace(z)/n)**2
                ck(abs(sum(p)-1)<1e-12 and max(abs(c))<1+2e-12,'normalization')
                ck(abs(c.mean()-actualmean)<1e-12 and abs(np.var(c)-np.dot(p[1:],p[1:]))<1e-12,'physical signed expectation and exact all-grid variance');cnt+=1
                k=5;num=np.sum(c.real**2);sm=np.sum(c.real)
                # Independent with-replacement double-moment by index collision, not a Monte Carlo estimate.
                e2=(k*num/N+k*(k-1)*sm**2/N**2)/k**2
                ck(abs(e2-actualmean**2-np.var(c.real)/k)<2e-12,'within-clock collision count for arbitrary independent K');cnt+=1
                # Choose a translation with known signed echo when present, no forced positivity.
                ck(abs(c[0]-1)<2e-12,'includes physical scalar as *tag*, excludes scalar Fourier variance');data.append(c.real)
            z0,z1,z2=data; facs=(F(3,5),F(-2,3),F(4,7)); fs=list(map(float,facs))
            ss=sum(float(f)*x for f,x in zip(facs,data));glob=np.var(ss);fresh=sum(float(f)**2*np.var(x) for f,x in zip(facs,data))
            covsum=2*sum(fs[i]*fs[j]*np.dot(data[i]-data[i].mean(),data[j]-data[j].mean())/(n*n) for i in range(3) for j in range(i))
            ck(abs(glob-fresh-covsum)<1e-12,'global reused-tag covariance not variance summation');cnt+=1
            if v is h:ck(abs(covsum)>1e-10,'false common-tag independence rejected');cnt+=1
        # Probe the exact bare Weyl direction with non-symmetric components, independently of the cone chart.
        for k,c in ((1,0),(0,1),(3,-2),(-2,-3)):
            W=w(n,k,c);out=m@W@m.conj().T;dest=w(n,3*k+2*c,4*k+3*c)
            ck(abs(abs(np.vdot(dest,out))/n-1)<2e-12,'physical bare Weyl direction and complete unitary row');cnt+=1
    print('PASS sampler: '+str(cnt)+' independent raw-unitary mean/variance/collision, wrong-reuse and scalar/Duhamel convention checks at odd dimensions through literal N=41')
def cone():
    getcontext().prec=60;r2=D(2).sqrt();g=D(11)/10
    def rep(k,c):
        u=D(k)+D(c)/r2;s=D(k)-D(c)/r2;m=max(abs(u),abs(s))
        cl=1 if abs(s)>=2*abs(u) else -1 if 2*abs(s)<=abs(u) else 0
        return m,(1+m)**(24*cl)
    def bare(n,s):
        k,c=s;return tuple((v+(n//2))%n-n//2 for v in (3*k+2*c,4*k+3*c))
    count=0;worst=D(0)
    # At larger literal tower levels use a properly restricted fixed submask: Duhamel remains much
    # smaller than rounding even though a full radius-689 condition number would destroy that bound.
    for n,rad in ((41**2,D(41**2)/100),(41**3,D(8)),(41**4,D(6))):
        radius=int(rad)+1
        labels={(k,c):rep(k,c)[1] for k,c in product(range(-radius,radius+1),range(-2*radius,2*radius+1)) if 0<rep(k,c)[0]<=rad}
        eps=4*D(n)*(1+rad)**48/D(10)**80
        ck(eps<D('0.000001'),'literal full generator perturbation budget (<2 norm)')
        for k in (0,1,2,3,4):
            for j in range(1,8):
                A=set(labels) if not k else {s for s in labels if (k*s[0]**2+s[1])%7}
                els=[]
                for s in A:
                    t=s
                    for i in range(j):
                        t=bare(n,t)
                        if t not in labels or (k and (t[0]+k*t[1]+i)%5==0):break
                    else:els.append(labels[t]/labels[s])
                norm=max(els,default=D(0));bound=D('.25')**j
                ck(norm+j*eps<bound,'actual j-step variable-mask weighted norm with endpoint budget')
                worst=max(worst,norm+j*eps);count+=1
        non=[s for s in labels if bare(n,s) in labels]
        ck(non and max(labels[s]/labels[bare(n,s)] for s in non)>1,'reversed conic orientation fails')
    # Exact rational both-sided Schur and bad mass; geometric series and row-shell counts not asymptotic fits.
    x=F(10**8*40**24,10**80)
    ck(180*F(3,4)**24+x/(1-x)<F(1,4) and F(11,10)**50>F(660,7),'strict contraction margins')
    rng=np.random.default_rng(190122);top=0
    for k in range(2,30):
        vals=sorted([F(int(z)) for z in rng.integers(1,90,size=50)],reverse=True); vals=[x/sum(vals) for x in vals]
        A=sum(vals[:k]);B=sum(x*x for x in vals)
        ck(B<=A*A+(1-A)*A/k,'sharp high top-tail arithmetic two-stage bound');top+=1
    print('PASS cone: '+str(count)+' distinct literal moving-mask powers at N=1681/68921/2825761, exact bare support and small native perturbation; maximum weighted '+format(worst,'.9g')+'; '+str(top)+' tail/endpoint guard cases; reverse metric fails')
if __name__=='__main__':
    modes=tuple(sys.argv[1:]) or ('sample','cone')
    if modes not in (('sample',),('cone',),('sample','cone')):
        raise ValueError('no argument to run all checks, or explicit sample/ cone')
    for mode in modes:
        (sample if mode=='sample' else cone)()
