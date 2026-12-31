if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Directed literal endpoints plus adverse Fejer and pair/interval checks. No gigantic unitary diagonalization."""
from fractions import Fraction as Q
from math import isqrt, comb
from functools import lru_cache
from collections import Counter
import json
import numpy as np
rng=np.random.default_rng(4132532)
C=Counter()
def ck(v,s):
    if not v: raise RuntimeError(s)
    C[s]+=1
def ce(x): return -((-x.numerator)//x.denominator)
sc=10**100
def sqrtup(x):
    x=Q(x); k=isqrt(x.numerator*sc*sc//x.denominator)
    if k*k*x.denominator<x.numerator*sc*sc:k+=1
    return Q(k,sc)
def sph(L,k):
    a=[L]
    for j in range(1,k+1):
        a.append(((L+1)**(j+1)-1-sum(comb(j+1,i)*a[i] for i in range(j)))//(j+1))
    return a[k]
def window(N,D,r=0):
    z=Q(0)
    for lo,hi,c in [(5*N//(4*D),3*N//(2*D),Q(5,4)),(3*N//(2*D),7*N//(4*D),Q(7,4))]:
        for j,g in ((r,c*c),(r+1,-2*c),(r+2,1)):
            z+=256*g*Q(D,N)**j*(sph(hi,j)-sph(lo,j))
    return z
def W(t): return max(Q(0),4-16*abs(t-Q(3,2)))**2
scale=10**45; hfloor=[0]
for k in range(1,16385):hfloor.append(hfloor[-1]+scale//k)
def logU(x):
    z=(x-1)/(x+1); z2=z*z; p=z;a=Q(0)
    for j in range(38):a+=2*p/(2*j+1);p*=z2
    b=a+2*p/(77*(1-z2))
    return Q((a*scale).__floor__(),scale),Q(ce(b*scale),scale)
l2=logU(Q(2))
@lru_cache(None)
def H(k):
    if k<=16384:return Q(hfloor[k],scale),Q(hfloor[k]+k,scale)
    z=Q(k,16384);h=0
    while z>2:z/=2;h+=1
    a,b=logU(z);a+=h*l2[0];b+=h*l2[1];t=Q(1,16384)
    x,y=H(16384);delta=(Q(1,k)-t)/2
    return x+a+delta,y+b+delta+(t**3+t*t/2)/6
def calc(n):
    N=41**n; T=5*N//41; J=10**18; s=Q(N,10**80)
    if n<25:
        x=Q(8,5)*s;de=Q(T,4)*(x*sqrtup(Q(3,T))+3*x*x*sqrtup(Q(T,8))+x*x)
        ck(de<Q(1,10**20),'one-exact-bare-coboundary')
        return
    if n>29:return
    ck(4*41**(n//2)*J<T and 150*s<Q(1,10**20),'uniform-cut-and-small-skew')
    ck(Q(1151,1000)**2*(sqrtup(2*(Q(9,8)+128*(n-1)))+sqrtup(2*(Q(9,8)+32*(n-1)))*(1+Q(6*J,T)))<180,'true-arithmetic-mode-ceiling')
    sig=Q(66037,160000); b=150*s; h=s*sqrtup(sig*T/(8*J));d=2*b*h+b*s;c=s+d
    Y=180*s*s*T/(10**9);h2=180*s*s*T/(Q(14,5)*J);g=sqrtup(sig*s*s*T)+Y
    E=T*(2*b**3+2*b*h*h+4*b*b*h+h2*(2*c+d)+c*d)+42*J*g*sqrtup(2*J+1)/T
    S=J
    while S:
        A=(S+15)//16 if S>1 else 0
        # 1/sqrt(2 A) = sqrt(1/(2 A)); upward, never downward denominator.
        fac=sqrtup(Q(1,2*A)) if A else 1
        E+=g*g*(2*sqrtup(2*A+1)+sqrtup(2*(S-A)))*fac/Q(157,50)
        ck(A<S,'strict-fixed-seam-descent');S=A
    de=E/4+g/Q(157,25);ck(de<Q(6,10**12),'two-gauge-true-grid-distance')
    u=13*E;v=(Q(41,5)*g)**2; c1=u+Q(41,5)*Y+Q(1151,1000)*s;B=8*n+1
    ep=2*(1+3*n)*c1+8*(500*u+40*v)
    ev=2*(130*n+100)*c1+8*B*(Q(32,5)*u+4*v)
    ck(ep<Q(2,10**15) and ev<Q(1,10**14),'complete-real-paired-kernel-errors')
    ck(Q(16,1000)*B+Q(5,328)*Q(4,3)*(Q(41,5)*(1+4*n)+B)<40,'harmonic-local-row-constant')
    ck(2*(1+4*n)/Q(157,50)+(Q(82,5)+B)/4+Q(20,82)*(Q(41,5)*(1+4*n)+B)<500,'harmonic-global-row-constant')
    for r,cap in enumerate((Q(2667,1000),Q(4001,1000),Q(6017,1000))):
        ck(window(N,1,r)/N<cap,'true-complete-raw-kernel-heights')
    bare=window(N,1)/N**2;K=(N-1)//4
    lo,hi=H(K);lo/=N;hi/=N;S=Q(K,N); rawS=window(N,1,1)/N
    for j in range(n):
        P=41**j;d=T//P
        bare+=(Q(1,P**2)-Q(1,(41*P)**2))*window(N,d)
        l,h=H(K//d);lo+=Q(336,41*P)*l;hi+=Q(336,41*P)*h
        S+=(Q(1,P)-Q(1,41*P))*(K//d)
        rawS+=(Q(1,P)-Q(1,41*P))*window(N,d,1)
    ck(S<1+3*n and rawS<130*n+100,'full-clock-bare-modulus-sums')
    ck(Q('21.7401410448137149')<bare<Q('21.7401410448137151'),'exact-full-squared-tent-bare')
    ck(Q('13.338930599089')<lo-ep and hi+ep<Q('13.338930599093'),'direct-full-harmonic-interval')
    ck(Q('21.74014104481369')<bare-ev and bare+ev<Q('21.74014104481374'),'complete-literal-full-raw-interval')
    return {'level':n,'E':float(E),'gamma':float(g),'delta':float(de),'prefix_error':float(ep),'raw_error':float(ev),'p_direct_lo':float(lo-ep),'p_direct_hi':float(hi+ep),'raw_bare_exact_numerator_digits':len(str(bare.numerator))}
levels=[x for n in range(1,33) if (x:=calc(n))]
# Explicit finite direct tent quadrature independent of power-sum algebra.
for N in range(5,100,2):
    for D in (1,2,3,7):
        for r in range(3):
            ck(window(N,D,r)==sum((Q(k*D,N)**r*W(Q(k*D,N)) for k in range(1,2*N//D+1)),Q(0)),'explicit-small-tent-vs-Faulhaber')
# Exact endpoints for literal count, and rational upper logarithm via exp polynomials.
for d,goal in ((Q(1,50),Q(8,5)),(Q(1,10),3)):
    ck(Q(140,41)-7*Q(82,5)*Q(22,7)/10000/d>goal,'literal-unheated-pair-mass')
for m,x in ((206,Q(533,100)),(42,Q(374,100))):
    ck(sum((x**j/npf for j,npf in enumerate(__import__('itertools').accumulate([1]+list(range(1,38)),lambda a,b:a*b))),Q(0))>m,'rational-log-majorant')
ck(Q('14.14')+Q('64.76')*Q('5.33')<360 and Q(8,7)*Q(1,50)**2*(Q(1,2)+2*360)<Q(1,3),'actual-time-one-over-N')
ck(Q('14.14')+Q('64.76')*Q('3.74')<257 and Q(8,7)*Q(1,10)**2*(Q(1,2)+Q(2*257,200))<Q('0.036'),'actual-time-200-over-N')
# Independent direct finite Fejer block and exponential pressure checks, incl. collisions.
for n in (5,8,11,17,26):
  for typ in range(4):
    a=(np.zeros(n) if typ==0 else np.arange(n)*2*np.pi/n if typ==1 else rng.uniform(-np.pi,np.pi,n) if typ==2 else np.r_[np.zeros(n//2),rng.uniform(-np.pi,np.pi,n-n//2)])
    delta=a[:,None]-a[None,:]
    for k in range(1,n):
      dm=np.abs(np.exp(1j*np.arange(40*k+1)[:,None]*a).sum(axis=1))**2
      pk=sum(dm[j]/j for j in range(1,k+1))/n
      for b in (1,2,4,11,22):
        mid=b*k+(k+1)//2
        st=sum((1-abs(r)/k)*dm[mid+r] for r in range(1-k,k))
        un=sum((1-abs(r)/k)*dm[abs(r)] for r in range(1-k,k))
        ck(sum(dm[b*k+1:(b+1)*k+1])/2<=st+1e-8 and st<=un+1e-8,'translated-positive-Fejer-physical-spectrum')
      for d in (.02,.1,1,4):
        r=np.exp(-d/n)
        E=-np.log(abs(1-r*np.exp(1j*delta))).sum()/n
        hi=pk+2*(n/k+2*pk)*np.log1p(n/(k*d))
        ck(np.exp(-d*k/n)*pk<=E+1e-8 and E<=hi+1e-8,'complete-positive-pressure-vs-prefix')
print(json.dumps(dict(status='PASS',levels=levels,checks=dict(C),total=sum(C.values())),indent=2,sort_keys=True))
