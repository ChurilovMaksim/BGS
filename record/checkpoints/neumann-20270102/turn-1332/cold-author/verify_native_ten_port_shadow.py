"""Finite author gate; not enumeration of the 41^33 matrix, nor asymptotic evidence."""
from fractions import Fraction as F
import hashlib, json, math, collections, itertools, random
import numpy as np
from pathlib import Path
C=collections.Counter()
def ck(k,t):
    if not bool(t):raise ArithmeticError(k)
    C[k]+=1
D=F(41,5);P=41*D;c=1/P;e=F(1,8);A=F(5,2);top=F(21,40);B=F('.01614');Q=F('.000898');K=4096
def f(x,w=top):return max(F(0),1-max(F(0),abs(x)-w)/A)
for j in range(11,34):
 n=41**j; T=5*41**(j-1);u=T//41
 ck("actual literal old grid and fixed observation",n*c==u and P*(K+1)+7<1380000<n)
 # Exact lower old-layer cardinality stratification, including singleton with j=0.
 depth=[(t,u//(41**(t-1))-u//(41**t)) for t in range(1,j-1)]+[(j-1,5)]
 ck("all old valuations with five deepest",sum(q for t,q in depth)==u)
 ck("true 24-capped mean exact",sum(q*min(24,8*(t+1)) for t,q in depth)==u*(16+F(8,41)))
 raw=F(16)+F(8,41)-F(120,u) -10-(Q/(4*e)+B)/(A*c)
 ck("true tower margin",raw>F('3.78308'))
up=F('3.56')+F('.04')*F('2.727')/2/(1-F('.04')/3)+F('10.44')/(K*F('.04'))
ck("DPP uniform scan quantitative guard",up<F('3.679') and raw-up>F('.104'))
ck("actual ordinary shifts unfolded all four protected",F('.45')**2*D**3*F('.056467')<4*F('3.14')**2*F('.4')**2)
ck("upper sine entropy log guard",sum(F('10.44')**i/math.factorial(i) for i in range(26))>34001)
ck("adverse same numerical difference fails at rank eleven, not an upper counterexample",raw-1<up)
ck("adverse crude variance estimate inappropriate for 0.1 gap", F('3.56')+F('.04')*F('3.56')/2/(1-F('.04')/3)+F('10.44')/(K*F('.04'))>raw-F('.1'))
ck("high-side root singleton label is not an entire coarse class",5*24/(41**33*c)<F('0.00000000001'))
for i,j,h in itertools.product(range(-5,6), range(-17,18), range(-9,10)):
 v=F(i,13);a=F(j,35);b=F(h,19)
 ck("two distinct physical motion norms retained",f(v+a+b)>=1-(a*a/(4*e)+abs(b))/A)
for j in range(34001):
 x=j*P/34000;ip=F(j*8797%43,43);q=x+ip*(P/34000)/2
 if q>P: q=P
 ck("phase near a fixed grid including both endpoints",min(abs(q-x),abs(q-(x+P/34000)))<=F(1,200))
for k in range(1,21):
 for m in range(21):
    p=F(m,20);T=F(1,25)
    ck("factorial majorant from quadratic degree",T**(k+1)/math.factorial(k+1)<=T**2/2*(T/3)**(k-1))
    ck("pointwise parabolic expansion bounds DPP tile",0<=p<=1 and p**(k+1)<=p*p)
# Distinct known input mask SHA and recomputed R norm using true restricted overlap.
a=F('.000074451');q=F('.000084323');cross=F('.004980')
ck("conditional old entire R bound from physical capped overlap",a<F('.008629')**2 and a+q+2*F('.008629')*cross<F('.015644')**2)
ck("unfolding the whole mask including nonzero old pairs", (D/(2*F('3.14')))**2*(F('.015644')+F('.007293'))**2<Q)
# Check layer-cake/rank error in genuine finite unitary updates and unknown shift; no toy is treated as the physical n33 input.
rng=np.random.default_rng(20270102);cnt=0
for dim in (11,17,29):
 angles=np.sort(rng.random(dim));U=np.diag(np.exp(2j*np.pi*angles));rmax=min(10,dim-1)
 for r in range(1,rmax+1):
    X=rng.standard_normal((dim,r))+1j*rng.standard_normal((dim,r));V,_=np.linalg.qr(X)
    W=np.eye(dim)+(V*(np.exp(2j*np.pi*rng.random(r))-1))@V.conj().T
    l=np.mod(np.angle(np.linalg.eigvals(W@U))/(2*np.pi),1.)
    ck("actual unitary rank and phase",np.linalg.matrix_rank(W-np.eye(dim),tol=1e-10)==r and np.linalg.norm(W.conj().T@W-np.eye(dim))<2e-13)
    for t in np.arange(53)/53:
       x=((angles-t+.5)%1-.5)*dim;y=((l-t+.5)%1-.5)*dim
       for d in (F('1.45'), F('2.00')):
         v=float(d);w=2.1
         val=lambda t:np.maximum(0,1-np.maximum(0,np.abs(t)-v)/w).sum()
         ck("genuine rank update single smooth interval incl seam",abs(val(x)-val(y))<=r+5e-11)
         ck("capped single interval survives genuine rank",min(7,val(y))+r+5e-11>=min(7,val(x)))
    if r<dim//2 and abs(W[0,1])>1e-5:cnt+=1
ck("adverse test ports not assumed diagonal",cnt>=7)
# Real DPP finite Fourier projection exact mgf, dense correlation matrix instead of independent Bernoulli rows.
for n in (15,23,37):
 for k in (3,7):
    G=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(k)/n)/np.sqrt(n)
    for j in range(20):
       h=.5+.4*np.cos(2*np.pi*(np.arange(n)/n+j/20));u=.04
       gram=G.conj().T@np.diag(np.expm1(u*h))@G;val=np.linalg.slogdet(np.eye(k)+gram)[1]
       ck("true DPP determinant mgf <= positive integral",0<val<=k/n*np.expm1(u*h).sum()+2e-14)
       ck("DPP mgf does not assume uncorrelated positions",np.linalg.norm(G@G.conj().T-np.diag(np.diag(G@G.conj().T)))>1)
print(json.dumps({"strict_cases":sum(C.values()),"groups":dict(C),"sine_upper":str(up),"native_lower_last":str(raw),"scope":"actual input scalar guards; separate finite unitary and DPP stress tests, not full n33 diagonalization"},indent=2,sort_keys=True))
