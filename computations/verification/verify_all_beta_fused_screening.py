#!/usr/bin/env python3
"""Exact Laurent-torus integrals, rational spectral match, special-function diagnostics.
No fixed deterministic map, crypto calculations, or asymptotic claims from experiment.
"""
from fractions import Fraction as Q
from math import comb,factorial,prod
from functools import lru_cache
from collections import defaultdict
from itertools import combinations
import argparse,json
if not __debug__:raise RuntimeError('optimized Python prohibited')

def req(c,msg):
 if not c:raise AssertionError(msg)
@lru_cache(None)
def fc(a,j):return (-1 if j%2 else 1)*comb(2*a,a+j) if abs(j)<=a else 0
@lru_cache(None)
def flow(m,l):
 d={(0,)*m:1}
 for i,j in combinations(range(m),2):
  e=defaultdict(int)
  for ks,v in d.items():
   for s in range(-l,l+1):
    z=list(ks);z[i]+=s;z[j]-=s;e[tuple(z)]+=v*fc(l,s)
  d={z:v for z,v in e.items() if v}
 return d
@lru_cache(None)
def ct(l,pows):
 # Integrate every variable's Laurent polynomial by extracting its zero frequency.
 return sum(v*prod(fc(a,-j) for a,j in zip(pows,js)) for js,v in flow(len(pows),l).items())

def Am(n,k,l):
 G=lambda i:factorial(l*i)
 c=prod(Q(G(i),G(i+k)) for i in range(k))
 return Q(factorial(n),factorial(n-k)*n**k)*Q(1,n**(l*k*(k-1)))*G(1)**k*c*Q(prod(map(G,range(n+1,n+k))),prod(map(G,range(n-k+1,n)))) # factor (2*pi)^(lambda k(k-1)) suppressed

def Ak(k,l):
 G=lambda i:factorial(l*i)
 return l**(l*k*(k-1))*G(1)**k*prod(Q(G(i),G(i+k)) for i in range(k))

def jbk(k,l):
 # flat unit interval Selberg normalization, full labeled measure
 return prod(Q(factorial(l*j)**2*factorial(l*(j+1)),factorial(1+(k+j-1)*l)*factorial(l)) for j in range(k))

def beta2(k):return Q(1,prod(factorial(j)**2 for j in range(1,k)))*prod(Q(1,(2*j+1)**2*comb(2*j,j)**4) for j in range(k))

def exact(mut):
 ward=bl=fuse=finite=successive=flat=sat=hal=0
 for l in [1,2,3]:
  for m in range(0,(6 if l==1 else 5)):
   for k in [1,2,3,4,7,9,13]:
    a=l*k; n=m+k;G=lambda i:factorial(l*i)
    Z=ct(l,(a,)*m)
    Z0=Q(G(m),G(1)**m)
    fused=prod(Q(G(j+2*k)*G(j),G(j+k)**2) for j in range(m));req(Z==Z0*fused,'direct torus charge vs Morris');fuse+=1
    U=Q(4*m*ct(l,(a-1,)+(a,)*(m-1)),Z) if m else Q(0)
    theory=Q(2*l*k*m*(m+2*k),(2*k+1)*(2*l*k-1))
    if mut and m>0 and l*k>2:theory=Q(2*l*k*m*(m+k),(2*k+1)*(2*l*k-1))
    req(U==theory,'Ward mean from direct torus integral');ward+=1
    if a>2:
     p2=16*m*ct(l,(a-2,)+(a,)*(m-1)) if m else 0
     pq=16*m*(m-1)*ct(l,(a-1,)*2+(a,)*(m-2)) if m>=2 else 0
     V=Q(p2+pq,Z)-U*U;req(V>=0 and (a-2)*V<=2*U*U,'BL closure checked from actual variance integral');bl+=1
    # Direct finite normalization, independent of prefix telescope.
    raw=Q(factorial(n),factorial(n-k)*n**k)*Q(Z*G(1)**n,G(n)*n**(l*k*(k-1)));req(raw==Am(n,k,l),'exact unfolded factorial normalization');finite+=1
 for n in range(2,27):
  for k in range(1,n):
   for l in (1,2,3,4):
    r=Am(n,k+1,l)/Am(n,k,l)/(Ak(k+1,l)/Ak(k,l));G=lambda j:factorial(l*j)
    ex=Q(n-k,n)*Q(G(n+k),G(n-k)*(l*n)**(2*l*k));req(r==ex and 0<ex<8,'finite consecutive correction');successive+=1
 for k in range(1,36):
  req(Ak(k,1)*jbk(k,1)/factorial(k)==beta2(k),'historic sine-two relative constant reduction');flat+=1
  for n in (k,k+1,2*k,3*k,8*k):
   z=Q(k*k,n*n);require1=(1-z)/4+z/6;req(require1==Q(1,4)-z/12,'bulk-to-saturation interpolation');sat+=1
 for k in range(1,30):
  for n in range(k+1,k+18):
   req(comb(n,k)<=(k+1)*comb(n,k+1),'factorial to exact mass with extras');hal+=1
 return dict(actual_Laurent_Ward=ward,actual_Laurent_BL_variance=bl,actual_Laurent_Morris=fuse,finite_normalization=finite,consecutive_constants=successive,historic_beta2=flat,saturation=sat,extras=hal)

def diagnostics():
 import mpmath as mp
 mp.mp.dps=95;noninteger=0;det=0;maxwd=0;drows=[]
 for bs in ['0.4','0.9','1.5','2.3','3.7','5.1']:
  be=mp.mpf(bs);l=be/2
  for k in (10,16,24):
   # Independent continuous real beta integrals for m=1, evaluated in the angular coordinate.
   z=mp.quad(lambda u: mp.sin(u)**(be*k),[0,mp.pi/2,mp.pi]); w=mp.quad(lambda u: mp.sin(u)**(be*k-2),[0,mp.pi/2,mp.pi])/z
   ideal=be*k/(be*k-1);err=float(abs(w-ideal));maxwd=max(maxwd,err);req(err<1e-69,'noninteger Ward quadrature');noninteger+=1
 for k in (4,8,12,16,20,24):
  mp.mp.dps=max(100,8*k)
  A=(2*mp.pi)**(k*(k-1))*mp.fprod(mp.factorial(i)/mp.factorial(i+k) for i in range(k))
  for kind in (0,1):
   x=([mp.mpf(j)/(k-1) for j in range(k)] if not kind else [(1-mp.cos(mp.pi*mp.mpf(2*j+1)/(2*k)))/2 for j in range(k)])
   D=mp.fprod(x[j]-x[i] for j in range(k) for i in range(j));K=mp.matrix([[mp.sinc(mp.pi*(x[i]-x[j])) for j in range(k)] for i in range(k)])
   ratio=mp.det(K)/(A*D**2);v=mp.fsum((t-sum(x)/k)**2 for t in x)/k;tar=mp.exp(-mp.pi**2*v/2);err=float(abs(ratio/tar-1));req(0<ratio<=1 and err<0.022,'genuine sine determinant against screening profile');det+=1;drows.append((k,kind,round(err,9)))
 return dict(real_beta_Ward=noninteger,max_Ward_quad_error=round(maxwd,75),real_beta2_determinants=det,relative_screening_errors=drows)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--negative-control',action='store_true');p.add_argument('--exact-only',action='store_true');a=p.parse_args();d=exact(a.negative_control)
 if not a.exact_only:d.update(diagnostics())
 print(json.dumps(dict(status='PASS',scope='finite/rational algebra and separate numerical diagnostics, not a native BGS proof',**d),sort_keys=True))
