"""Independent controls: p-adic divisor strata, exact finite tent, full pair-log and shifted Fejer."""
import json,math
from fractions import Fraction as F
from collections import Counter
import mpmath as mp
import numpy as np
from pathlib import Path
C=Counter();mx=0;rows=[]
def check(k,test):
 if not test: raise ArithmeticError(k)
 C[k]+=1
mp.mp.dps=123
def sum2(m):return m*(m+1)*(2*m+1)//6
def prog(N,h):
 def side(lo,hi,sgn,b):
  a=(lo+4*h-1)//(4*h);z=hi//(4*h)
  if z<a:return F(0)
  return F(256*h*h*(sum2(z)-sum2(a-1)),N*N)+F(32*sgn*b*h*(z*(z+1)//2-(a-1)*a//2),N)+b*b*(z-a+1)
 # endpoints of tent contribute zero; center is never a multiple for odd N
 return side(5*N,6*N,1,-20)+side(6*N,7*N,-1,28)
def compute(n):
 N=41**n;K=(N-1)//4;T=5*N//41
 vp=F(1,N*N)*prog(N,1);pp=mp.harmonic(K)/N
 for j in range(n):
  h=T//41**j;l=F(1,41**(2*j))-F(1,41**(2*j+2));vp+=l*prog(N,h)
  pp+=mp.mpf(N*l.numerator)*mp.harmonic(K//h)/(h*l.denominator)
 return pp,mp.mpf(vp.numerator)/vp.denominator
for N in range(3,53,2):
 for h in range(1,N+3):
  v=sum(max(F(0),4-16*abs(F(m,N)-F(3,2)))**2 for m in range(0,2*N+1,h))
  check('independent-piecewise-Faulhaber',v==prog(N,h))
for n in range(1,33):
 N=41**n;T=5*N//41;s=mp.mpf(N)/10**80;u=s*mp.mpf('1.6')
 if n<=24:
  delta=T*(u*mp.sqrt(mp.mpf(3)/T)+3*u*u*mp.sqrt(mp.mpf(T)/8)+u*u)/4
  check('early-all-level-single-gauge',delta<mp.mpf('1e-20'))
 if 25<=n<=29:
  J=10**18;sig=mp.mpf(66037)/160000
  b=150*s;h=s*mp.sqrt(sig*T/(8*J));d2=2*b*h+b*s;c=s+d2;h2=180*s*s*T/(mp.mpf('2.8')*J);ys=180*s*s*T/mp.sqrt(J);gam=s*mp.sqrt(sig*T)+ys
  E=T*(2*b**3+2*b*h*h+4*b*b*h+h2*(2*c+d2)+c*d2)+42*J*gam*mp.sqrt(2*J+1)/T
  k=J
  while k:
   l=(k+15)//16 if k>1 else 0
   E+=gam**2*(2*mp.sqrt(2*l+1)+mp.sqrt(2*(k-l)))/(mp.pi*(mp.sqrt(2*l) if l else 1));k=l
  dx=E/4+gam/(2*mp.pi);cap=mp.mpf('1.151')**2*(mp.sqrt(2*(mp.mpf(9)/8+128*(n-1)))+mp.sqrt(2*(mp.mpf(9)/8+32*(n-1)))*(1+mp.mpf(6)*J/T))
  check('finite-full-hypotheses',4*41**(n//2)*J<T and mp.log(T)<121 and cap<180 and 150*s<mp.mpf('1e-20'))
  x=13*E;y=(mp.mpf(41)*gam/5)**2
  pe=2*(1+3*n)*(x+mp.mpf(41)*ys/5+mp.mpf('1.151')*s)+8*(500*x+40*y)
  ve=2*(130*n+100)*(x+mp.mpf(41)*ys/5+mp.mpf('1.151')*s)+8*(8*n+1)*(mp.mpf('6.4')*x+4*y)
  p,v=compute(n)
  check('genuine-full-two-test-enclosure',mp.mpf('13.338930599089')<p-pe<p+pe<mp.mpf('13.338930599093') and mp.mpf('21.74014104481369')<v-ve<v+ve<mp.mpf('21.74014104481374'))
  check('transport-claimed-margin',dx<mp.mpf('6e-12') and ve<mp.mpf('1e-14') and pe<mp.mpf('2e-15'))
  rows.append([n,str(mp.nstr(p,29)),str(mp.nstr(v,29)),float(pe),float(ve)])
rng=np.random.default_rng(4130)
for N in (3,5,8,11,16,41):
 for ang in [np.zeros(N),np.linspace(0,2*np.pi,N,endpoint=False),rng.uniform(0,2*np.pi,N),rng.choice(4,N)*np.pi/2]:
  rads=ang[:,None]-ang[None,:]
  for K in range(1,N):
   tmax=11*K+1;clock=np.arange(tmax+1)
   po=np.abs(np.exp(1j*clock[:,None]*ang[None,:]).sum(axis=1))**2
   p=np.dot(po[1:K+1],1/np.arange(1,K+1))/N
   for k in (1,2,5,8):
    iv=np.arange(k*K+1,(k+1)*K+1);center=(int(iv[0])+int(iv[-1]))//2
    z=np.arange(-(K-1),K);fw=1-abs(z)/K
    f0=np.dot(fw,po[abs(z)]);fc=np.dot(fw,po[abs(z+center)])
    check('shifted-positive-block',po[iv].sum()<=2*fc+1e-7 and fc<=f0+1e-7 and f0<=N*N+2*K*N*p+1e-6)
   for d in (.02,.1,3.8):
    r=np.exp(-d/N);E=-.5*np.log((1-r)**2+4*r*np.sin(rads/2)**2).sum()/N
    check('exact-all-pair-Abel-log',np.exp(-d*K/N)*p-5e-9<=E<=p+2*(N/K+2*p)*np.log1p(N/(K*d))+5e-9)
for d,t,cap in [(mp.mpf('.02'),1,mp.mpf(1)/3),(mp.mpf('.1'),200,mp.mpf('.036'))]:
 E=mp.mpf('14.14')+2*(mp.mpf('4.1')+2*mp.mpf('14.14'))*mp.log1p(mp.mpf('4.1')/d)
 check('complete-heat-pressure',8*d*d/7*(mp.mpf('.5')+2*E/t)<cap)
 G=mp.mpf(140)/41-7*(82*mp.pi/5)*mp.mpf('.0001')/d
 check('unheated-lower-in-radians',G>(mp.mpf('1.6') if t==1 else 3))
print(json.dumps({'source':'84f1c482cb54008c4950b74725c46dc609aa70594a81551c4562f94692c01642','scope':'independent divisor and analytic-error propagation, genuinely complete finite tests, positive-heat vs time-zero separation','counts':dict(C),'closed-five-level-replay':rows},sort_keys=True,indent=2))
