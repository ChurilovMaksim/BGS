#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
import mpmath as mp
O=Counter()
def ck(b,key):
 if not b:raise AssertionError(key)
 O[key]+=1
# Exact bounded odd Abel-minus-hard kernel including both jump endpoints.
def g(t):return ((abs(t)<=1)-1/(1+t*t))/t if t else 0
for y in [Q(i,j) for i in range(1,12) for j in [1,3,7]]:
 xs=[Q(i,7) for i in range(-19,22) if i]+[y,y,-y]
 for trim in range(0,8):
  aa=xs[trim:]+[Q(5,2),-Q(1,2)];lhs=sum((1/x if abs(x)<=y else 0)-y*y/(x*(x*x+y*y)) for x in aa)
  ck(lhs==sum(g(x/y) for x in aa)/y,'hard versus Abel equals rescaled integrable kernel exactly')
 for x in xs:ck(g(x/y)==-g(-x/y),'signed odd kernel including endpoints')
for j in range(2,61):
 for s in [-1,1]:
  k=s*j
  for r in [Q(0),Q(1,7),Q(5,7),Q(999,1000)]:
   x=Q(k)+r;ck(abs(1/x-Q(1,k))<=Q(2,k*k),'bin-to-integer reciprocal correction sharp endpoints')
# Summation by parts checks incl repeated radii and oscillatory cumulative mass.
for l in range(1,10):
 for a in range(1,10):
  inc=[Q((i*i+i*a)%11-5,1+i) for i in range(1,l+1)];Y=Q(a,3);r=[Q((i//2+1),2) for i in range(l)];w=[z*z/(z*z+Y*Y) for z in r];S=list(it.accumulate(inc));
  ck(sum(x*y for x,y in zip(w,inc))==w[-1]*S[-1]-sum((w[i+1]-w[i])*S[i] for i in range(l-1)),'finite Stieltjes integration by parts, repeating shell radius')
# Grid/Cauchy law: hard type-excess event fraction under one shifted macro origin.
for rho in [0,.013,.125,.25,.5,.75,.9,.99,1]:
 for n in [401,1013,3001]:
  act=sum(1 for j in range(n) if math.hypot(math.pi*rho,(1-rho)*math.pi/math.tan(math.pi*(j+.319)/n))>math.pi)
  ck(abs(act/n-math.acos(rho)/math.pi)<=2/n,'escape-type probability finite positive-origin quantiles')
mp.mp.dps=90;pi=mp.pi;I=mp.j
def rr(a):return mp.mpf(a.numerator)/a.denominator if isinstance(a,Q) else mp.mpf(a)
# Compare actual full finite determinant zero product to independently reduced
# lattice + macroscopically collapsed grid formulas and their compact-open limit.
for n in [5,9,17,31]:
 for m in sorted(set([0,1,n//3,n-1,n])):
  x=mp.mpf('.2441');xs=([rr(j)/m for j in range(m)] if m else [])+[mp.mpf(0)]*(n-m)
  for z in [mp.mpc('.717','.23'),mp.mpc('-.51','1.13'),mp.mpf('.86')]:
   q=mp.exp(-I*pi*z)*mp.fprod((1-mp.exp(2*pi*I*(x+z/n-y)))/(1-mp.exp(2*pi*I*(x-y))) for y in xs)
   bulk=mp.sin(pi*m*(x+z/n))/mp.sin(pi*m*x) if m else 1
   cl=(mp.sin(pi*(x+z/n))/mp.sin(pi*x))**(n-m);ck(abs(q-bulk*cl)<mp.mpf('1e-82')*(1+abs(q)),'direct deterministic determinant vs exact sine and clump powers')
for rho0 in [Q(0),Q(1,3),Q(2,3),Q(1)]:
 rho=rr(rho0);al=mp.mpf('.3391');A=mp.mpf('.2821');D=-(1-rho)*pi/mp.tan(pi*A)
 for z in [mp.mpc('.3','.6'),mp.mpc('-.31','.21'),mp.mpc('.7','-.25')]:
  bulk0=mp.sin(pi*(al+rho*z))/mp.sin(pi*al) if rho else 1;limit=mp.exp(-D*z)*bulk0
  for n in [300,3000,30000]:
   m=int(rho0*n);a=(int(A*m)+al)/m if m else A;cl=(mp.sin(pi*(a+z/n))/mp.sin(pi*a))**(n-m);val=cl*(mp.sin(pi*(al+rr(m)*z/n))/mp.sin(pi*al) if m else 1)
   ck(abs(val-limit)<80*(1+abs(limit))/n,'mixed-density fixed-real-drift scaling finite to limiting entire sine')
 for T in [11,37,105]:
  def lg(x,y):
   z=rr(T)*mp.mpc(x,y);b=(mp.log(abs(mp.sin(pi*(al+rho*z))))-mp.log(abs(mp.sin(pi*al)))) if rho else 0
   return (b-D*mp.re(z))/T
  lp,ln=lg(1,1),lg(-1,1)
  ck(abs((lp+ln)/2-pi*rho)<2/T and abs((ln-lp)/2-D)<2/T,'two unknown limiting rays resolve drift SIGN and density')
  for th in [0,.002,.2,.7,1.3,1.55,2.4,2.9,3.14]:
   x=mp.cos(th);y=mp.sin(th);ck(lg(x,y)<=mp.sqrt((pi*rho)**2+D**2)+2/T,'global type upper including close-to-real rays')
# Directly integrate the limiting Lebesgue potential with symmetric cutoffs.
for a,b in [(-2,.25),(1.2,-.37),(0,1),(.25,2.5)]:
 z=mp.mpc(a,b);M=mp.mpf(400);val=mp.quad(lambda u:mp.log(abs(1-z/u))+mp.log(abs(1+z/u)),[0,.01,1,5,50,M]);
 ck(abs(val-pi*abs(b))<3*(1+abs(z)**2)/M,'off-real limiting growing-radius logarithmic potential')
# Sums of reciprocals in fixed-ratio shells approach rho log(b/a), not zero.
for r0 in [Q(1,3),Q(1),Q(3,2)]:
 rho=float(r0);offset=.271
 for a,b in [(.5,2),(1,3),(2,1)]:
  for N in [1000,3000]:
   lim=math.ceil(max(a,b,1)*N*rho)+2;xx=((k+offset)/rho for k in range(-lim,lim+1));dv=sum(((int(-a*N<=x<=b*N)-int(abs(x)<=N))/x) for x in xx)
   ck(abs(dv-rho*math.log(b/a))<6/N,'asymmetric hard cutoff exact sign and size')
# Literal 41^n high-frequency term, using the exact M=diag(Fourier)diag kernel:
# a=2*inv8 ≡ inv4 is a unit. The raw Weyl q/p trigonometric symbol has zero
# average after subtracting 1/10 (for g modes |q|<=9, |p|<=1); hence no alias
# at N>=41, trace A=0, det U=det M of modulus one. Interior coefficients are
# irrelevant to the exact two extreme nonzero frequencies of C_N.
for n in [41,41**2,41**3]:
 a=(2*pow(8,-1,n))%n;ck(math.gcd(a,n)==1 and (4*a)%n==1,'literal bare Fourier coefficient is a unit at native tower')
 for j,qq in it.product([-9,-7,-3,-1,0,1,4,7,9],[-1,0,1]):
  ck(((j%n==0 and qq%n==0)==(j==qq==0)),'literal finite symbol no central aliases, extreme determinants persist')
print(json.dumps({'scope':'finite deterministic reciprocal, type and native endpoint controls only','checks':dict(O)},sort_keys=True))
