#!/usr/bin/env python3
"""Independent finite Wick, analytic quadrature, and optional literal-matrix checks.
No random-fibre or asymptotic conclusion is inferred from these numbers."""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from itertools import product
import json
from math import factorial
from pathlib import Path


def ck(x,name):
    if not x: raise ArithmeticError(name)


def pairs(ids):
    if not ids: yield ();return
    a=ids[0]
    for i in range(1,len(ids)):
        b=ids[i]
        for p in pairs(ids[1:i]+ids[i+1:]):
            yield ((a,b),)+p


def paircounts(d,p):
    # integer diagonal amplitudes in an exactly averaged Gaussian Hermitian Toeplitz model
    w=lambda n:(-1 if abs(n)%2 else 1)*(1+abs(n)%4)
    exact=0;k=2*p
    for ys in product(range(d),repeat=k):
        jumps=Counter(ys[(j+1)%k]-ys[j] for j in range(k))
        if jumps[0]%2 or any(jumps[n]!=jumps[-n] for n in range(1,d)):continue
        z=jumps[0]//2
        avg=factorial(2*z)//(2**z*factorial(z))
        for n in range(1,d):avg*=factorial(jumps[n])
        for n,c in jumps.items():avg*=w(n)**c
        exact+=avg
    bypair=0;pa=list(pairs(tuple(range(k))))
    for pi in pa:
        for ds in product(range(1-d,d),repeat=p):
            walk=[0]*k; wt=1
            for (a,b),n in zip(pi,ds):
                wt*=w(n)**2
                for j in range(a+1,b+1):walk[j]+=n
            bypair+=wt*max(0,d-max(walk)+min(walk))
    ck(bypair==exact,'direct complex-Gaussian expectation vs positive pairing path count')
    ck(len(pa)==factorial(k)//(2**p*factorial(p)),'pairings count')
    return dict(d=d,k=k,cyclic_words=d**k,pairings=len(pa),mean_normalized_trace=str(Q(exact,d)))


def finite_wick():
    return [paircounts(d,p) for d,p in ((3,1),(3,2),(4,2),(5,2),(3,3),(4,3),(5,3),(3,4),(4,4))]


def endpoint_guard():
    rows=[]
    for d in (1,2,3,4,5,8,17,32,63):
        bins=Counter(a+b for a in range(d) for b in range(d))
        cross=sum(t*t for t in bins.values())
        ck(cross==d*d+2*sum(j*j for j in range(1,d)) and 3*cross==2*d**3+d,'exact Toeplitz fourth-boundary correction')
        val=2+Q(cross,d**3)
        ck(val==Q(8,3)+Q(1,3*d*d),'closed fourth finite correction')
        rows.append([d,cross,str(val)])
    return rows


def classical():
    import math
    import numpy as np
    from scipy.integrate import quad
    from scipy.special import sici
    from scipy.optimize import brentq
    pi=np.pi
    def F(t):
        if abs(t)<1e-3:return 2*t-2*pi**2*t**3/9+4*pi**4*t**5/225
        return 2*sici(2*pi*t)[0]/pi-2*np.sin(pi*t)**2/(pi*pi*t)
    def J(t):
        if abs(t)<1e-3:return t*t-pi**2*t**4/6+2*pi**4*t**6/135
        return (np.euler_gamma+np.log(2*pi*t)-sici(2*pi*t)[1])/(pi*pi)
    def m(x):
        f=lambda t:2*np.sinc(t)**2
        g=F(x)-J(x)/x
        knots=np.arange(1,x)
        q=quad(lambda u:2*f(u)*((1-u/x)*(F(u)+F(x-u))-J(x-u)/x),
             0,x,points=knots,limit=max(1000,len(knots)+500),epsabs=5e-12)[0]
        return (float(g),float(q))
    rows=[]
    for x in (.035,.15,.3,.5,1,1.5,2,4,8,32,100):
        g,q=m(x)
        rows.append(dict(xi=x,m2=g,m4=q,kurtosis=q/g**2,excess_times_xi=x*(q-3*g*g)))
    def diff(x):
        g,q=m(x);return q-3*g*g
    root=brentq(diff,1,1.5)
    ck(diff(.3)<-.02 and diff(2)>.009 and abs(diff(root))<1e-11,'fourth sign controls')
    # Independent angular-space diagonal/offdiagonal pairing quadrature at xi=1:
    # each noncross is an integral of squared row mass, and crossing is a three-vertex box.
    x=1.
    Fint=lambda z:(F(abs(z))/2)*(1 if z>=0 else -1)
    nn=quad(lambda a:(Fint(a)+Fint(x-a))**2,0,x,epsabs=1e-12)[0]/x
    def cq(a,b):
        lower=max(0.,b-a);upper=min(x,x+b-a)
        return np.sinc(a-b)**2*(Fint(upper-b)-Fint(lower-b))
    cc=quad(lambda a:quad(lambda b:cq(a,b),0,x,points=[a],epsabs=1e-12)[0],0,x,epsabs=1e-12)[0]/x
    residual=abs(2*nn+cc-m(x)[1]);ck(residual<1e-12,'independent angular fourth integral')
    # Independent variable mesh Riemann sum vs continuum for a band of sinc-weighted Toeplitz diagonals.
    rr=[]
    for x,d in ((.3,96),(1.,96),(2.,96),(1.,384)):
        delta=x/d
        u=np.arange(1-d,d,dtype=float)*delta
        p=np.sinc(u)**2*delta; ab=np.abs(u)
        g=np.sum(p*np.maximum(0,1-ab/x))
        # symmetric iid signs (including zeros) give this expression exactly even on the mesh
        v=np.sum((p[:,None]*p[None,:])*(np.maximum(0,1-np.maximum(ab[:,None],ab[None,:])/x)+
                                          2*np.maximum(0,1-(ab[:,None]+ab[None,:])/x)))
        a,b=m(x)
        rr.append(dict(xi=x,d=d,m2_error=float(g-a),m4_error=float(v-b)))
        ck(abs(g-a)<3e-4 and abs(v-b)<4e-4,'finite Toeplitz mesh quadrature')
    # E min = integral of squared survival; tail asymptotic 1/(pi^4 R).
    R=500
    minimum=quad(lambda u:(1-F(u))**2,0,R,points=np.arange(1,R),limit=3000)[0]+1/(pi**4*R)
    ck(abs(minimum-2/pi**2)<1e-9,'exact min-absolute-excursion constant')
    return dict(continuum_model='v=1, not physical large-N samples',rows=rows,
                one_observed_root_not_unique_claim=float(root),angular_fourth_non_cross_each=float(nn),
                angular_fourth_cross=float(cc),angular_fourth_residual=float(residual),
                finite_mesh=rr,min_abs_tail_integral=float(minimum),exact_min_abs_constant='2/pi^2')


def physical(N,R=6,T=3):
    import mpmath as mp
    mp.mp.dps=215
    r=mp.sqrt(2);lam=3+2*r;t=mp.mpf('1e-80');E=mp.eye(N);h=pow(2,-1,N)
    pp=mp.pi;ww=[mp.exp(2j*pp*i/N) for i in range(N)]
    C0=pp**2*(mp.mpf(7)/500000+mp.mpf(29967903)/2000000*r)/2
    inv8=pow(8,-1,N)
    M=mp.matrix([[ww[-inv8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N) for y in range(N)] for x in range(N)])
    def step(q_shift,p_shift):
        A=mp.matrix(N); rr=lambda q:(1-mp.cospi(14*q))*(1+mp.cospi(2*q))
        for x in range(N):
            q=(x+q_shift)/N
            A[x,x]+=mp.cospi(14*q)+rr(q)/10+rr(q)*mp.sinpi(2*q)/100-mp.mpf('.1')
            alpha=mp.mpc(-3,-4)/1000*rr((x+h+q_shift)/N)*mp.exp(2j*pp*p_shift/N)
            A[x,(x+1)%N]+=alpha;A[(x+1)%N,x]+=mp.conj(alpha)
        return mp.expm(1j*N*t*A)*M
    U=step(mp.mpf(0),mp.mpf(0));Ui=U.H;H=C0*E
    for sgn in (-1,1):
        a,b=E.copy(),E.copy()
        for ell in range(R):
            d=sgn*lam**(-ell)
            a=a*step(d/2,-d/(2*r))
            b=step(-d/(2*lam),-d/(2*r*lam))*b
        K=((U**(-R))*b*a*(U**(-R))-E)/t
        H-=K.H*K/4
    X=sum((Ui**j*H*U**j for j in range(T)),mp.matrix(N))/mp.sqrt(T);X=(X+X.H)/2
    # scalar rescaling preserves all compared homogeneous finite identities and avoids excessive powers
    X/=max(1,mp.norm(X))
    ze=mp.exp(mp.mpc(0,'.314159'));_,W=mp.eighe((ze*U+mp.conj(ze)*Ui)/2)
    Uhat=W.H*U*W;ph=[mp.arg(Uhat[j,j])/(2*pp)%1 for j in range(N)]
    ures=mp.norm(Uhat-mp.diag([Uhat[j,j] for j in range(N)]));ck(ures<mp.mpf('1e-100'),'literal U eigensystem')
    def tr(m):return sum(m[j,j] for j in range(m.rows))/N
    power={j:U**j for j in range(-10,11)}
    res=mp.mpf(0);factorizations=0
    for ns in [(-2,1,0,1),(1,2,-1,2),(-2,1),(0,1,-1,0,1,-1),(0,-1,1,2,3,-2),(0,)]:
        zz=E.copy()
        for n in ns:zz=zz*power[n]*X
        zz2=power[sum(ns)].copy()
        for j in range(len(ns)):
            r0=sum(ns[j+1:]);zz2=zz2*power[-r0]*X*power[r0]
        res=max(res,mp.norm(zz-zz2));factorizations+=1
    ev,V=mp.eighe(X);fk=mp.mpc(0);sand=0
    # independently evaluate a finite smoothed trace by all multi-frequency words
    D=2;center=mp.mpf('.218');w=mp.mpf('.41')
    hatf={n:w*mp.sincpi(n*w)*mp.exp(-2j*pp*n*center)*(1-abs(n)/mp.mpf(D)) for n in range(1-D,D)}
    F0=sum((hatf[n]*power[n] for n in hatf),mp.matrix(N))
    for k in (2,3,4):
        z=mp.mpc(0)
        for ns in product(hatf,repeat=k):
            A=E.copy(); fac=1
            for n in ns:fac*=hatf[n];A=A*power[n]*X
            z+=fac*tr(A)
        res=max(res,abs(z-tr((F0*X)**k)))
    B=W.H*X*W
    for center,wd in [(mp.mpf('.1'),mp.mpf('.47')),(mp.mpf('.42'),mp.mpf('.58'))]:
        sel=[i for i in range(N) if ((ph[i]-(center-wd/2))%1)<wd]
        if not sel:continue
        P=W*mp.diag([int(j in sel) for j in range(N)])*W.H
        C=mp.matrix([[B[i,j] for j in sel] for i in sel])
        for k in (2,3,4,6):
            res=max(res,abs(tr(C**k)-tr((P*X)**k)))
            AXk=V*mp.diag([abs(a)**k for a in ev])*V.H
            f=lambda j:[mp.mpf(int(j in sel)),mp.sinpi(2*ph[j])+mp.mpf('.21'),mp.mpf('.16')+mp.cospi(2*ph[j])]
            factors=[];rhs=mp.mpf(1)
            for i in range(k):
                v0=[f(j)[i%3] for j in range(N)]
                Z=W*mp.diag(v0)*W.H;factors.append(Z)
                absZ=W*mp.diag([abs(u) for u in v0])*W.H
                rhs*=max(abs(u) for u in v0)**(k-1)*mp.re(tr(absZ*AXk))
            P1=E.copy()
            for Z in factors:P1=P1*Z*X
            ck(abs(tr(P1))**k<=rhs+mp.mpf('1e-100'),'literal arbitrary signed phase word Schatten sandwich')
            sand+=1
    ck(res<mp.mpf('1e-100'),'all literal exact finite mixed identities')
    return dict(N=N,tau='1e-80',T=T,R=R,physical_generator='cyclic raw Jacobi',dps=mp.mp.dps,
                coupling_scale='stable H/tau^2, center replaced up to 1e-31; X also divided by max(1,norm(X))',
                unchecked_asymptotics='All verified matrix identities are exact finite algebra, not word-to-classical estimates.',
                three_smooth_Fourier_moments='2,3,4',suffix_factorizations=factorizations,signed_word_bounds=sand,
                max_matrix_identity_residual=mp.nstr(res,5),U_eigen_residual=mp.nstr(ures,5))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--matrix',action='store_true')
    a=parser.parse_args()
    o=dict(status='PASS',finite_wick=finite_wick(),exact_unweighted_fourth=endpoint_guard(),continuum=classical(),sha256_script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if a.matrix:o['literal_matrix_controls']=[physical(n) for n in (3,5,7,9)]
    print(json.dumps(o,indent=2,sort_keys=True))


if __name__=='__main__':main()
