#!/usr/bin/env python3
"""Finite entrance derivative from physical dense matrices vs independently transported midpoint modes."""
import mpmath as mp,json
from fractions import Fraction as Q
from collections import defaultdict
from replay_boundary_lacunary_response import gcoeff,Tinv,ck
R=lambda f:mp.mpf(f.numerator)/f.denominator if isinstance(f,Q) else mp.mpf(f)
E=lambda f:mp.expjpi(2*f)
wedge=lambda v,w:v[1]*w[0]-v[0]*w[1]

def step(h,j):
 for _ in range(j):h=Tinv(h)
 return h
def centered(x,n):return (x+n//2)%n-n//2
def dirs(j):w=3-2*mp.sqrt(2);return -4*w**j,3*w**j-(w**(j-1) if j>=2 else 0)
def mode_derivative(n,a,r):
 out=defaultdict(lambda:mp.mpc(0));base=Tinv((a,0));L=mp.mpc(0)
 for h,(x,y) in gcoeff().items():
  c=mp.mpc(R(x),R(y));v=h
  for j in range(1,r+1):
   d=dirs(j);f=E(a*(d[0]*h[0]+d[1]*h[1])/n);v=Tinv(v)
   if j==1:
    G=step((a+h[0],h[1]),1);coeff=mp.j*n*c*(f*E(R(Q(-a*h[1],2*n)))-E(R(Q(a*h[1],2*n))))
   else:
    G=(v[0]+base[0],v[1]+base[1]);coeff=mp.j*n*c*(f-1)*E(R(Q(wedge(v,base),2*n)))
   if G[1]%n==0:out[G[0]%n]+=coeff*((-1)**((G[0]*(G[1]//n))%2))
 return dict(out)
def character_coeff(n,a,out):
  w=3-2*mp.sqrt(2);z=mp.mpf(0)
  for k,c in out.items():
   v=centered(k,n)-a*w
   z+=abs(c)**2*mp.sinpi(v)/(n*mp.sinpi(v/n))
  return z
def dense(n,a,r):
 w=3-2*mp.sqrt(2);tau=mp.mpf('1e-80');M=mp.matrix([[E(mp.mpf((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n) for y in range(n)] for x in range(n)]);D=mp.diag([E(mp.mpf(a*x)/n) for x in range(n)]);rr=lambda x:(1-mp.cospi(14*x))*(1+mp.cospi(2*x));
 def V(s):
  q,p=map(R,s);A=mp.zeros(n)
  for x in range(n):
   y=(x+q)/n;A[x,x]=mp.cospi(14*y)+rr(y)*(mp.mpf('.1')+mp.sinpi(2*y)/100)-mp.mpf('.1');v=mp.mpc(-3,-4)/1000*rr(y+mp.mpf('.5')+mp.mpf(1)/(2*n))*E(p/n);A[x,(x+1)%n]+=v;A[(x+1)%n,x]+=v.conjugate()
  return mp.expm(mp.j*n*tau*A)*M
 U=V((0,0));B=mp.eye(n)
 for j in range(1,r+1):
  d=dirs(j);F=V((a*d[0],a*d[1]));B=(D*F if j==1 else F)*B
 B=(U.H**r)*B;diag=[B[i,i]/tau for i in range(n)];o=mode_derivative(n,a,r);theo=[sum(c*E(mp.mpf(k*x)/n) for k,c in o.items()) for x in range(n)];p_err=max(abs(x-y) for x,y in zip(diag,theo));
 s=sum(diag[x]*diag[y].conjugate()*E(-a*w*centered(x-y,n)/n) for x in range(n) for y in range(n))/n**2;coef=character_coeff(n,a,o)
 ck(max(p_err,abs(s-coef))<mp.mpf('1e-67'),'actual dense physical entrance product vs genuine finite Weyl first-order coefficient at literal tau')
 return dict(N=n,a=a,entrance_length=r,tau='1e-80',direct_dense_scalar_over_tau_squared=mp.nstr(s.real,30),finite_frequency_derivative_prediction=mp.nstr(coef,30),max_normalized_diagonal_error=mp.nstr(p_err,6),scalar_error=mp.nstr(abs(s-coef),6))
def asym(n,a):
 r=20;c=mode_derivative(n,a,r);v=character_coeff(n,a,c);return dict(N=str(n),a=a,r=r,finite_scaled_scalar=mp.nstr(v,32),aliased_mode_count=len([k for k,x in c.items() if abs(x)>mp.mpf('1e-70')]))
if __name__=='__main__':
 mp.mp.dps=160;rows=[dense(n,a,r) for n,a,r in [(3,1,6),(7,1,6),(9,2,6),(11,1,6),(13,7,5)]];sc=[asym(n,a) for n in (101,1009,104729,1000000007,1000000000000000003) for a in (1,7,42,245)]
 print(json.dumps(dict(scope='literal physical dense finite entrance products at small odd N vs independent exact-order midpoint transport; large N are first-order Weyl computations, not physical finite form factors',decimal_precision=mp.mp.dps,dense=rows,finite_derivative=sc),indent=2))
