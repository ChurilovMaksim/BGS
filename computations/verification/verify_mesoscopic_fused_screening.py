#!/usr/bin/env python3
"""Independent exact Jacobi simplex integrals, intrinsic truncations and critical-edge diagnostic."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import combinations
from collections import defaultdict
from math import comb,prod
from random import Random
import argparse,json

def need(c,s):
 if not c:raise AssertionError(s)
def delta(k,beta):
 e={(0,)*k:1}
 for i,j in combinations(range(k),2):
  f=defaultdict(int)
  for p,t in e.items():
   for s in range(beta+1):
    z=list(p);z[i]+=s;z[j]+=beta-s;f[tuple(z)]+=((-1)**s)*comb(beta,s)*t
  e={u:v for u,v in f.items() if v}
 return e

def monomial(ds):
 a=0;m=1
 for d in ds:a+=1+d;m*=a
 return Q(1,m)
def simplex(k,be):
 # Integral on strictly ordered simplex where Vandermonde has positive sign even for odd integer beta.
 DD=delta(k,be);d={}
 def pin(inc):
  key=tuple(inc)
  if key not in d:d[key]=sum(v*monomial(tuple(a+b for a,b in zip(u,key))) for u,v in DD.items())
  return d[key]
 zero=(0,)*k;z=pin(zero);s1=s2=s11=Q(0)
 for i in range(k):
  a=list(zero);a[i]=1;s1+=pin(a);a[i]=2;s2+=pin(a)
  for j in range(k):
   a=list(zero);a[i]+=1;a[j]+=1;s11+=pin(a)
 return z,s1/z,s2/z,s11/z

def exact(mut):
 c=odd=0
 for k in (1,2,3,4,5):
  for be in ([1,2] if k==5 else [1,2,3,4]):
   z,p,q,t=simplex(k,be);need(z>0 and p==Q(k,2),'symmetry of actual Jacobi integrals');lhs=(3+be*(k-Q(3,2)))*q;rhs=(2+be*(k-1))*p-be*t/2
   if mut and k>1:rhs+=t/2
   need(lhs==rhs,'Jacobi integration-by-parts Ward equation');need(Q(0)<=q/k-t/k**2<=Q(1,4),'centered variance range');c+=1;odd+=be%2
 rng=Random(625529);trunc=0;reflect=0;deriv=0;dyd=0
 for k in range(3,23):
  for rep in range(22):
   a=rng.randint(1,6);P=1+a*a;us=[Q(rng.randint(-130,130),17) for _ in range(rng.randint(1,12))];gs=[1+u*u for u in us];ws=[max(-a,min(a,u)) for u in us];S=sum(1+w*w for w in ws);F=sum((1+w*w)*w for w in ws);need(S==sum(min(g,P) for g in gs) and F*F<=P*S*S,'clipped cubic field');trunc+=1
   Fref=sum((1+w*w)*(-w) for w in ws);need(Fref==-F,'cubic field must be odd after even cutoff');reflect+=1
   # Actual (f_i prime)^2/g_i and (g_i prime)^2/g_i in the unclipped range.
   En=sum(((1+3*u*u)**2)*(1+u*u)/4 for u in us if abs(u)<a);Eg=sum(u*u*(1+u*u) for u in us if abs(u)<a);need(En<=4*P**2*S and Eg<=P*S,'dual Hessian-gradient sum');deriv+=1
 for n in range(1,9):
  for den in [2,3,4,6,9,15]:
   for num in range(1,den):
    x=Q(num,den);v=prod((1-x*x/(4**(j+1)))**(-2**j) for j in range(n));need(1<=v<=1/(1-x*x/2)**2,'dyadic BL mgf iteration bound on rational product');dyd+=1
 return dict(actual_simplex_integrals=c,odd_beta_integrals=odd,clipped_fields=trunc,reflected_cubic=reflect,metric_gradients=deriv,dyadic_mgf=dyd)

def edge():
 import mpmath as mp
 mp.mp.dps=75;cs=0;sc=0;edge=[]
 for bs in ['0.4','1','2','3.7','6']:
  be=mp.mpf(bs);tar=-be*mp.pi**4/720
  for n in [12,26,52,124,310,600]:
   # Two distinct tight clouds; grouped distances make the true finite-circle product O(n) operations.
   h=n//2; b=mp.sqrt(n);d=b/(n*n*(h-1));x=mp.pi/n
   fun=lambda z: mp.log(mp.sinc(z))+z*z/6
   res=be*(2*mp.fsum((h-j)*fun(x*j*d) for j in range(1,h))+mp.fsum((h-abs(j))*fun(x*(b-(h-1)*d+j*d)) for j in range(-h+1,h)))
   err=abs(res-tar);need(err<abs(tar)*mp.mpf('0.075'),'actual critical quartet limit');cs+=1
   if n==600:edge.append((bs,float(res),float(tar)))
   # Subcritical b=n^(1/3) factor should instead disappear at rate O(b^4/n^2).
   b=mp.root(n,3);d=b/(n*n*(h-1));rs=be*(2*mp.fsum((h-j)*fun(x*j*d) for j in range(1,h))+mp.fsum((h-abs(j))*fun(x*(b-(h-1)*d+j*d)) for j in range(-h+1,h)));need(abs(rs)<be*b**4/n**2,'subcritical fourth-order control');sc+=1
 return dict(actual_critical_chord_products=cs,actual_subcritical_chord_products=sc,critical_n600=edge)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--negative-control',action='store_true');p.add_argument('--exact-only',action='store_true');a=p.parse_args();d=exact(a.negative_control)
 if not a.exact_only:d.update(edge())
 print(json.dumps(dict(status='PASS',scope='finite quadratures, exact simplex integrals and rational inequalities; no BGS limiting claim',**d),sort_keys=True))
