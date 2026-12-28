#!/usr/bin/env python3
"""Independent active-guard finite checks for the binary absolute secular slope mask."""
import numpy as np
import math, json, random
from fractions import Fraction as R
from sympy import QQ_I as G
from scipy.optimize import brentq


def require(ok,s):
    if not ok: raise ArithmeticError(s)


def arcs(x,p):
    n=len(x);answer=[]
    for i in range(n):
       lo=x[i];hi=x[(i+1)%n]+(2*np.pi if i==n-1 else 0);off=min(1e-12,(hi-lo)*1e-7)
       def field(t): return np.sum(p/np.tan((t-x)/2))
       answer.append([brentq(lambda t:field(t)-c,lo+off,hi-off,xtol=5e-15,rtol=1e-15) for c in (1,-1)])
    return np.array(answer)


def inside(t,intervals):
    return np.any([((t-a)%(2*np.pi))<(b-a) for a,b in intervals],axis=0)


def symmetric_difference(A,B):
    cut=sorted(np.r_[0,2*np.pi,A.ravel()%(2*np.pi),B.ravel()%(2*np.pi)]);width=np.diff(cut);mid=.5*(np.array(cut[:-1])+cut[1:]);return float(np.sum(width*(inside(mid,A)^inside(mid,B)))/(2*np.pi))


def field(w,x,p):
    z=np.exp(1j*x);return np.sum(p*(z+w)/(z-w))


def schurboundary(theta,x,p):
    c=(1/np.tan((theta[:,None]-x)/2))@p
    return (1j*c-1)/(1j*c+1)


def numeric():
 rng=np.random.default_rng(413233);cases=0;endpoint=0;lorentz=0;bounds=0;worst=0.
 for n in (2,3,4,5,8,11,15,19):
  for tr in range(3):
   x=np.sort(rng.uniform(0,2*np.pi,n));p=np.ones(n)/n if tr==0 else rng.dirichlet(np.full(n,1.6));A=arcs(x,p)
   require(abs(np.sum(A[:,1]-A[:,0])-np.pi)<1e-12,'exact fairness of flat and arbitrary weighted colors')
   a,b=A.T
   for c,d in ((-3,-.25),(-.7,2.1),(1.2,3)):
    leng=0
    for i in range(n):
     lo=x[i];hi=x[(i+1)%n]+(2*np.pi if i==n-1 else 0);off=min(1e-12,(hi-lo)*1e-7)
     def val(t,s):return np.sum(p/np.tan((t-x)/2))-s
     leng+=brentq(val,lo+off,hi-off,args=(c,),xtol=5e-15)-brentq(val,lo+off,hi-off,args=(d,),xtol=5e-15)
    require(abs(leng/(2*np.pi)-(np.arctan(d)-np.arctan(c))/np.pi)<3e-13,'full Cauchy one-point threshold law');lorentz+=1
   for w in (.1+.1j,.5j,-.71+.3j,.15-.67j):
    # Crossing polynomials directly give exp K, so this is not obtained by iterating a separate spectral fit.
    E=np.prod(1-np.exp(-1j*b)*w)/np.prod(1-np.exp(-1j*a)*w)
    Sh=1j*(E-1)/(E+1);h=(1+Sh)/(1-Sh);f=field(w,x,p)
    require(abs(h-f)<5e-12,'signed crossing polynomial inverse')
    m=np.arange(1,151);Bm=np.sum(np.exp(-1j*np.outer(a,m))-np.exp(-1j*np.outer(b,m)),axis=0)/(2j*np.pi*m)
    Sh_series=-np.tan(np.pi*np.sum(Bm*w**m));err=abs(Sh_series-(f-1)/(f+1));worst=max(worst,err)
    require(err<5e-12,'one-bit Fourier reconstruction of Schur observable');endpoint+=1
   X=np.sort((x+.017*np.sin(np.arange(n)*1.7334+.43))%(2*np.pi));B=arcs(X,p);delta=symmetric_difference(A,B)
   theta=(np.arange(32768)+.271)*2*np.pi/32768;s1=schurboundary(theta,x,p);s2=schurboundary(theta,X,p)
   err=np.mean(inside(theta,A)^(np.real(s1)<0));require(err<1e-4,'the mask is the left half-circle image')
   D2=float(np.mean(abs(s1-s2)**2));require(D2<=2*np.pi**2*delta+1e-6,'global upper all-clock energy bound')
   for e in (.05,.11,.25,.5,.75):
    require(delta<=2*np.arcsin(e)/np.pi + D2/e**2+1e-4,'reverse global energy bound');bounds+=1
   cases+=1
 return cases,lorentz,endpoint,bounds,worst


def exact():
 rng=random.Random(310208);count=rec=signs=0;one=G.one;I=G(0,1)
 for n in (1,3,5,7,9,11):
  for ht in range(3):
   # With odd n, antipodal complementary colored arcs impose the exact half-circle
   # fraction; the threshold roots used below are Gaussian rational and strict.
   ts=sorted([R(k,7) for k in rng.sample(range(1,50),n)])
   half=[G((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in ts];nodes=half+[-z for z in half];aa=nodes[::2];bb=nodes[1::2]
   L=13;C=[G.zero]+[sum((one/z)**m for z in aa)-sum((one/z)**m for z in bb) for m in range(1,L+1)]
   # E=exp K: logarithmic derivative recurrence, hence independent of multiplying physical crossing polynomials.
   E=[one]
   for m in range(1,L+1):E.append(sum((C[k]*E[m-k] for k in range(1,m+1)),G.zero)/m)
   def poly(zs):
    y=[one]
    for z in zs:
     y=[(y[k] if k<len(y) else G.zero)-(y[k-1]/z if k else G.zero) for k in range(len(y)+1)]
    return y
   A,B=poly(aa),poly(bb)
   for m in range(L+1):
    got=sum((E[m-j]*A[j] for j in range(min(m+1,len(A)))),G.zero)
    require(got==(B[m] if m<len(B) else G.zero),'exact logarithmic Fourier exponential equals crossing polynomial ratio');rec+=1
   for m in range(4):
    w=G(R(m+1,11),R(2-m,13));da=sum((v*w**k for k,v in enumerate(A)),G.zero);db=sum((v*w**k for k,v in enumerate(B)),G.zero)
    g=I*db/da;F=I*(g+one)/(g-one);S=(F-one)/(F+one)
    require(S==I*(db-da)/(db+da) and (F+I)/(F-I)==g,'rational-complex two-stage Möbius inverse');count+=1
 for n in range(-95,96):
  for d in (3,7,11,13):
   c=R(n,d);require(((c+1)*(c-1)<0)==(abs(c)<1),'boundary sign threshold');signs+=1
 return count,rec,signs

if __name__=='__main__':
 a,b,c,d,e=numeric();p,q,r=exact()
 print(json.dumps({'strict_spectra_and_weighted_ports':a,'three_asymmetric_Cauchy_threshold_tests':b,'disk_binary_to_Schur_comparisons':c,'two_sided_global_metric_tests':d,'max_abs_Schur_error':e,'exact_Gaussian_rational_strip_inverses':p,'exact_color_Fourier_coefficients_vs_crossing_polynomial':q,'exact_scalar_threshold_guards':r,'scope':'finite only; no native sine limit asserted'},sort_keys=True))
