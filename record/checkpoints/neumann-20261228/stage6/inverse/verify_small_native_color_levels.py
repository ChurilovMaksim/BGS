#!/usr/bin/env python3
"""Rational enclosure of low literal 41-adic slope returns; floats only propose brackets, never certify them."""
from fractions import Fraction as Q
from math import floor,pi,tan
import math,json

def need(ok,msg):
 if not ok: raise ArithmeticError(msg)
PL=Q(3141592653589793,10**15);PU=PL+Q(1,10**15)

def pi_guard():
 def a(x):
  x=Q(1,x);ss=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(14));return ss,ss+x**29/29
 l,u=a(5);k,v=a(239);need(PL<16*l-4*v<=16*u-4*k<PU,'Machin strict pi certificate')

def trig_bds(x,sin):
 # S8 even (upper), S9 odd (lower); cos/sin alternating with decreasing terms after their first.
 term=x if sin else Q(1);ss=term
 for j in range(1,9):
  a=2*j;term=-term*x*x/(a*(a+1) if sin else (a-1)*a);ss+=term
 j=9;a=2*j;term=-term*x*x/(a*(a+1) if sin else (a-1)*a);return ss+term,ss

def cot(q):
 need(0<q<1,'angle strict inside a coherent cell')
 if q==Q(1,2):return Q(0),Q(0)
 if q>Q(1,2):l,u=cot(1-q);return -u,-l
 lo,hi=PL*q,PU*q;need(hi<PL/2,'no monotonicity seam')
 sl=trig_bds(lo,True)[0];su=trig_bds(hi,True)[1];cl=trig_bds(hi,False)[0];cu=trig_bds(lo,False)[1];need(sl>0 and cl>0,'first-quadrant interval');return cl/su,cu/sl

def single(n):
 p=41;N=p**n;T=5*p**(n-1);gr=2**26;cts=0
 def params(j):return [(Q(40,p**(a+1)),j%(p**a),p**a) for a in range(n)]+[(Q(1,N),j,T)]
 def root(j,s):
  nonlocal cts
  Pars=params(j);a,b=0.,1.
  for _ in range(54):
   x=(a+b)/2;c=sum(float(w)/tan(pi*(r+x)/m) for w,r,m in Pars)
   if c>s:a=x
   else:b=x
  k=floor((a+b)*gr/2);lo=Q(k-2,gr);hi=Q(k+3,gr)
  for x,cmp in [(lo,1),(hi,-1)]:
   vals=[(w,*cot((r+x)/m)) for w,r,m in Pars];l=sum(w*d for w,d,u in vals);u=sum(w*u for w,d,u in vals);need(l>s if cmp==1 else u<s,'strict rational endpoint sign certifies actual root bracket');cts+=1
  return lo,hi
 A=[(root(j,1),root(j,-1)) for j in range(T)];shift=p**4%T;L=U=Q(0)
 for i in range(T):
  (a,b),(c,d)=A[i];(aa,bb),(cc,dd)=A[(i+shift)%T];L+=max(0,min(c,cc)-max(b,bb));U+=max(0,min(d,dd)-max(a,aa))
 L/=T;U/=T
 # Straight physical one-step path has sum angle movement <=N*s*a; both threshold crossing costs then give physical discrepancy <=this/pi.
 phys=Q(1151,1000)*N*N/(PL*10**80);L-=phys;U+=phys
 ask={1:(Q(487337,10**6),Q(487338,10**6)),2:(Q(499333,10**6),Q(499335,10**6))};ll,uu=ask[n];need(ll<L<U<uu,'outward interval for complete physical readout')
 return dict(level=n,teeth=T,strict_angle_bracket_checks=cts,lower=float(L),upper=float(U),roundout=[str(ll),str(uu)])

def more():
 r=[]
 for n,lower in [(3,Q(4965,10000)),(4,Q(49945,100000))]:
  # arcsin x <= x/sqrt(1-x²). Square the exact coefficient after subtracting the physically tiny transport.
  N=41**n;e=Q(1,N);th=Q(1,2)-lower-Q(1151,1000)*N*N/(PL*10**80);need(th>0 and th*th>8*e/(PL*PL*(1-e)),'true physical near-equal-weight positive subclock')
  r.append([n,str(lower)])
 return r
if __name__=='__main__':pi_guard();print(json.dumps(dict(certified_low_native=[single(1),single(2)],more=more()),sort_keys=True))
