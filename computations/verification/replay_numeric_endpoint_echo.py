#!/usr/bin/env python3
"""True length-150 open relative E (numeric endpoints), checked against independent finite Weyl first variation."""
import mpmath as mp,json
from replay_native_boundary_finite import E,R,dirs,mode_derivative,centered
from replay_boundary_lacunary_response import ck,gcoeff,seq

def calc(n,a,l):
 w=3-2*mp.sqrt(2);tau=mp.mpf('1e-80');M=mp.matrix([[E(mp.mpf((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n) for y in range(n)] for x in range(n)]);rr=lambda x:(1-mp.cospi(14*x))*(1+mp.cospi(2*x));D=lambda z:mp.diag([E(z*x/n) for x in range(n)])
 def V(q,p):
  q,p=R(q),R(p);A=mp.zeros(n)
  for x in range(n):
   y=(x+q)/n;A[x,x]=mp.cospi(14*y)+rr(y)*(mp.mpf('.1')+mp.sinpi(2*y)/100)-mp.mpf('.1');v=mp.mpc(-3,-4)/1000*rr(y+mp.mpf('.5')+mp.mpf(1)/(2*n))*E(p/n);A[x,(x+1)%n]+=v;A[(x+1)%n,x]+=v.conjugate()
  return mp.expm(mp.j*n*tau*A)*M
 U=V(0,0);u=seq(l);beta=mp.mpf(u[-2])/u[-1];D0=D(-a*beta);S=D0;prev=mp.mpf(0)
 for j in range(1,l+1):
  theta=mp.mpf(a*u[l-j])/u[-1];S=V(-4*theta,3*theta-prev)*S
  if j==1:S=D(mp.mpf(a))*S
  prev=theta
 S=D(-mp.mpf(a)/u[-1])*S;X=(U.H**l)*S;v=sum(X[i,i] for i in range(n))/(n*tau)
 theo=single(n,a,48);err=abs(v-theo);ck(err<mp.mpf('1e-26'),'true length-150 numerical-endpoint original unitary word vs true finite Weyl tangent')
 return dict(N=n,a=a,length=l,direct_relative_trace_divided_by_Ntau=mp.nstr(v,32),independent_finite_dimensional_first_derivative=mp.nstr(theo,32),modulus_error=mp.nstr(err,6))
def single(n,a,r):
 w=3-2*mp.sqrt(2);s=mp.mpc(0)
 for k,c in mode_derivative(n,a,r).items():
  d=centered(k,n)-a*w;s+=c*E(d*(n-1)/(2*n))*mp.sinpi(d)/(n*mp.sinpi(d/n))
 return s
def classic(a):
 u=seq(20);w=3-2*mp.sqrt(2)
 return sum(8*mp.pi*a*w**j*k*mp.mpc(R(x),R(y))*E(k*w**j/2)*mp.sinc(mp.pi*k*w**j) for j in range(1,len(u)) for (k,l),(x,y) in gcoeff().items() if l==0 and a==-k*u[j])
if __name__=='__main__':
 mp.mp.dps=165;rows=[calc(n,a,150) for n,a in [(3,1),(5,1),(5,7)]];out=[]
 for a in (1,7,42,245):
  q=classic(a);vv=single(1000000000000000000000003,a,20);ck(abs(vv-q)<mp.mpf('1e-12'),'finite tangent approaches explicit numerical-end classical constant including phase');out.append(dict(a=a,classical=mp.nstr(q,32),magnitude=mp.nstr(abs(q),30),dimension_10pow24_plus3_modulus_error=mp.nstr(abs(q-vv),6)))
 print(json.dumps(dict(scope='actual finite numeric-endpoint echo U^{-150}E_150(a) at literal tau; large dimension crosschecks only the analytic first derivative, not statistical convergence rates',precision=mp.mp.dps,dense=rows,continuum=out),indent=2))
