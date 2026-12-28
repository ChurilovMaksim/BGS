#!/usr/bin/env python3
"""Finite constituent checks of ordinary paired coordinates, squeezed AW relative convolution, carrier products and rate budgets.
Does not simulate or certify the underlying actual semiclassical monitor gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json,random
from fractions import Fraction
import numpy as np

def W(n,a,b):
    x=np.arange(n);M=np.zeros((n,n),complex);M[x,(x+a)%n]=np.exp(2j*np.pi*b*(x+a/2)/n);return M

def perm(n):
    P=np.zeros((n*n,n*n))
    for x,y in product(range(n),repeat=2):P[x*n+(y-x)%n,x*n+y]=1
    return P

def transforms():
    rng=np.random.default_rng(625);ct=par=0;worst=0.
    for n in (3,5,7,9,15):
        P=perm(n)
        for _ in range(100):
            a,b,c,d=(int(x) for x in rng.integers(-3*n,3*n,size=4));L=P@np.kron(W(n,a,b),W(n,c,d).T)@P.T;R=np.kron(W(n,a,b+d),W(n,-a-c,d));err=np.max(abs(L-R));assert err<1e-10;worst=max(worst,err);ct+=1
            # Same identity in center/relative Fourier labels, including ordinary-half wrap.
            np_,nq,jp,jq=(int(x) for x in rng.integers(-3*n,3*n,size=4));L=P@np.kron(W(n,np_-jp,nq-jq),W(n,jp,jq).T)@P.T;R=np.kron(W(n,np_-jp,nq),W(n,-np_,jq));err=np.max(abs(L-R));assert err<1e-10;worst=max(worst,err);par+=1
    return ct,par,worst

def gauss(n,width):
    x=np.arange(n);A=sum(np.exp(-((x+t*n)/width)**2/2) for t in range(-4,5));return A/np.linalg.norm(A)
def frame(g):
    n=len(g);return np.array([W(n,-q,p)@g for q,p in product(range(n),repeat=2)])
def relative_frame():
    rng=np.random.default_rng(6252);ct=harm=0;worst=0.
    for n in (3,5,7,9):
        w=n**.2;gc=gauss(n,n/w);gd=gauss(n,w);Fc=frame(gc);Fd=frame(gd);assert np.linalg.norm(Fc.conj().T@Fc/n-np.eye(n))<1e-11;assert np.linalg.norm(Fd.conj().T@Fd/n-np.eye(n))<1e-11
        ref_c=abs(np.fft.fft(gc,norm='ortho'))**2;ref_d=abs(gd)**2;ref=np.outer(ref_c[(-np.arange(n))%n],ref_d)
        for _ in range(12):
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));X/=np.linalg.norm(X);P=abs(Fc.conj()@X@Fd.conj().T)**2/n**2;assert abs(np.sum(P)-1)<1e-10
            P=P.reshape(n,n,n,n);aw=np.zeros((n,n))
            for qc,pc,qd,pd in product(range(n),repeat=4):aw[(-pc)%n,qd]+=P[qc,pc,qd,pd]
            exact=abs(np.fft.fft(X,axis=0,norm='ortho'))**2;exact=exact[(-np.arange(n))%n,:]
            conv=np.fft.ifft2(np.fft.fft2(exact)*np.conj(np.fft.fft2(ref))).real;err=np.linalg.norm(aw-conv);assert err<1e-10;worst=max(worst,err);ct+=1
            for j in product(range(n),repeat=2):
                # relative mode in exact c,d position variables.
                jp,jq=j;v=np.kron(W(n,-jp,0),W(n,0,jq));exp=np.vdot(X.ravel(),v@X.ravel());refexp=np.vdot(np.kron(gc,gd),v@np.kron(gc,gd));grid=np.exp(2j*np.pi*(jp*np.arange(n)[:,None]+jq*np.arange(n)[None,:])/n);mom=np.sum(aw*grid);assert abs(mom-exp*refexp.conjugate())<1e-10;harm+=1
    return ct,harm,worst

def embed():
    rng=np.random.default_rng(671);ct=0;worst=0.
    for n in (3,5,9,17):
        for _ in range(40):
            a,b=(int(x) for x in rng.integers(-3*n,3*n,size=2));v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v);J=100;L=(2*J+1)*n;j=np.arange(-J*n,(J+1)*n);f=v[j%n]/math.sqrt(2*J+1);output=np.zeros_like(f);inside=(j+a>=j[0])&(j+a<=j[-1]);output[inside]=np.exp(2j*np.pi*b*(j[inside]+a/2)/n)*f[(j[inside]+a)-j[0]];target=(W(n,a,b)@v)[j%n]/math.sqrt(2*J+1);assert np.max(abs(output[inside]-target[inside]))<1e-10;e=np.linalg.norm(output-target);assert e<=math.sqrt((abs(a)//n+2)/(2*J+1))+1e-12;ct+=1;worst=max(worst,e)
    return ct,worst

def products_carrier():
    rng=np.random.default_rng(877);ct=0;worst=0.
    for n in (5,9,17,41):
        for _ in range(80):
            a,b,c,d=(int(v) for v in rng.integers(-3*n,3*n,size=4));phase=np.exp(1j*np.pi*(a*d-b*c)/n)
            X=W(n,a,b)@W(n,c,d);Y=phase*W(n,a+c,b+d);err=np.max(abs(X-Y));assert err<1e-10;worst=max(worst,err)
            h=int(rng.integers(1,3*n));carrier=W(n,0,h);U=W(n,a,b+h)@carrier.conj().T;ratio=np.exp(-1j*np.pi*a*h/n)*W(n,a,b);assert np.max(abs(U-ratio))<1e-10;ct+=2
    return ct,worst

def margins():
    # exact exponent inequalities for supercritical envelope and sqrt-paired frame.
    a=Fraction(11,30);assert Fraction(1,3)<a<Fraction(2,5)
    for beta in (Fraction(1,2),Fraction(11,20),Fraction(3,5)):
        assert -2+3*a<0 and a-(1-beta)<0 and beta*Fraction(3,2)-1<0
        assert 1-3*a<0 and -a*Fraction(1,2)<0
    ct=0
    for N in (10**4,10**6,10**8,10**12):
        h=int(N**.59);K=N/h
        for t in (Fraction(1,7),Fraction(1,11),Fraction(2,13)):
            s=round(math.sqrt(float(t)/h)*K)/K;assert abs(h*s*s-float(t))<=2*math.sqrt(float(t)*h)/K+h/K**2+1e-12
            # Second centered flow difference removes constant and first derivative exactly for a quadratic in time.
            s0=Fraction(1,12);A=Fraction(5,9);B=Fraction(7,11);C=Fraction(4,17);f=lambda u:A+B*u+C*u*u/2;assert f(2*s0)-2*f(s0)+f(0)==C*s0*s0;ct+=1
    return ct
if __name__=='__main__':
    a,b,c=transforms();d,e,f=relative_frame();g,h=embed();i,j=products_carrier();k=margins();print(json.dumps({'ordinary_pair_coordinate_cases':a,'center_relative_label_cases':b,'max_pair_coordinate_defect':c,'exact_squeezed_frame_convolutions':d,'relative_fourier_aw_checks':e,'max_squeezed_convolution_defect':f,'finite_repeat_embedding_cases':g,'max_boundary_embedding_tail':h,'ordinary_product_carrier_checks':i,'max_ordinary_product_defect':j,'second_difference_and_scale_cases':k,'status':'PASS'},sort_keys=True));print('PASS: narrow finite arithmetic/squeezed-frame constituents; no native spectral-gap simulation.')
