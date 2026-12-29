#!/usr/bin/env python3
"""Finite duality, same-law Pareto witnesses, positive square approximants, and N=41 actual-band reads."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,math,json
from collections import Counter
import numpy as np
import scipy.linalg as la
from scipy.special import i1,roots_legendre
C=Counter();pi=math.pi
# Exhaustive rational exterior pushforwards, not just endpoint-only extremizing distributions.
for raw in itertools.product(range(4),repeat=5):
 if not sum(raw):continue
 p=[F(x,sum(raw)) for x in raw];v=[F(-1),F(-2,3),F(1,9),F(1,2),F(1)]
 z=sum(a*b for a,b in zip(p,v));m2=sum(a*b*b for a,b in zip(p,v));th=(z+1)/2;var=m2-z*z;assert var<=4*th*(1-th)
 for T in (F(6,5),F(7,3),F(15,2)):
  M=(T+1)/2;mu=(1+z)/(2*M);assert mu==th/M
  if 0<th<1:
   lhs=(T-z)**2 *th*(1-th);rhs=(M-th)**2*var;assert lhs>=rhs
   assert (M-th)**2-(T*T-1)*th*(1-th)==(T*th-M)**2
  else:assert var==0 and 1+z/T!=2
  C['exact_joint_dual_bounds_same_probability']+=1
for M in [F(1+i,3) for i in range(3,14)]:
 T=2*M-1
 for n in range(2,20):
  for i in range(1,n):
   th=F(i,n); K=M/th;csq=(M-th)**2/(th*(1-th));norm=M*M/th+(M-1)**2/(1-th);assert norm-1==csq
   v=2*th-1;var=4*th*(1-th);assert ((T-v)**2/var)==csq and K*(1+v)/(2*M)==1
   C['two_channel_sharpness_and_minimum_exact']+=1
# Explicit FINITE mixtures of two-term nonnegative squares from positive Bessel densities, approximated independently.
s,w=roots_legendre(600);j=np.arange(151);power=[]
for A in (.68,1.3):
 for R in (.47,1.1):
  D=2*A;T=np.cosh(D*R);M=(T+1)/2;nodes=np.hypot(R,j*pi/D);u=D*R;amps=2*u*np.sinh(u)*(-1.)**j/((pi*j)**2+u*u);amps[0]/=2
  def posband(b):
   y=b*np.sqrt(1-s*s);mass=(b*b*R/2)*w*i1(R*y)/y/np.cosh(b*R);ends=1/np.cosh(b*R);assert mass.min()>0 and abs(mass.sum()+ends-1)<5e-14
   return ends*np.cos(b*nodes)+np.cos(np.outer(nodes,b*s))@mass
  fA=posband(A);fD=posband(D);dual1=fA**2;dual2=1+fD
  assert np.max(abs(dual1-(1+(-1.)**j)/(2*M)))<2e-10 and np.max(abs(T*(dual2-1)-(-1.)**j))<2e-9
  pe=np.maximum(amps,0);po=np.maximum(-amps,0);pe/=pe.sum();po/=po.sum()
  for th in (.15,.38,M/T,.85,.98):
   p=th*pe+(1-th)*po;m1=p@dual1;m2=p@dual2;vs=p@(dual2-m2)**2
   assert abs(1/m1-M/th)<1e-8 and abs((2-m2)/np.sqrt(vs)-(M-th)/np.sqrt(th*(1-th)))<4e-7
   C['finite_nonnegative_square_simultaneous_extremizers']+=2
  assert pe@(dual2-pe@dual2)**2<1e-18 and 2-pe@dual2>.02;C['mean_optimal_probability_blind_to_nonnegative_variance']+=1
# Literal physical N41 curve: the two moments below come from ONE and the same remote probability
# across both signs of h and every included clock, without replacing E[V²] by products.
n=41;i=np.arange(n);x=i[:,None];y=i[None,:];z=np.exp(2j*pi*i/n); Mx=z[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n);mat=np.zeros_like(Mx)
def env(j):return (1-np.real(z[7*j%n]))*(1+np.real(z[j%n]))
mat[i,i]=np.real(z[7*i%n])+env(i)*(.1+np.imag(z[i])/100)-.1;mat[i,(i+1)%n]=(-3-4j)/1000*env(i+pow(2,-1,n));mat[(i+1)%n,i]=np.conj(mat[i,(i+1)%n]);av,Q=la.eigh(mat);U=Q.conj().T@Mx@Q;ms=np.arange((5*n+3)//4,7*n//4+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2;D=1.75*(max(av)-min(av))+.01;V0=float(F(60072000,2825761));budget=sum(w)
def V(h):
 ev=la.eigvals(np.exp(1j*h*av/n)[:,None]*U);return float(w@abs(np.mean(ev[None,:]**ms[:,None],axis=1))**2)
assert abs(V(0)-V0)<3e-12
q,wt=roots_legendre(7);records=[]
for R in (.31,.7):
 r=.59;d=.017;B=D+r;ell=18;H=2*ell/r;stats=np.zeros((2,3))
 for t,wt0 in zip(q,wt/2):
  Rp=R+d*(1+t)/2;u=B*Rp;ns=int(B*H/pi)+1
  for j0 in range(ns+1):
   v=np.hypot(Rp,j0*pi/B)
   if v>H:continue
   amp=(np.sinh(u)/u if j0==0 else 2*u*np.sinh(u)/(u*u+(pi*j0)**2))*wt0*np.sinc(r*v/(ell*pi))**ell
   assert R<v<=H
   for h in (v,-v):
    g=V(h);stats[j0%2]+=amp/2*np.array([1.,g,g*g]);
 Z=stats[0,0]-stats[1,0];M=stats[0,0]/Z;pm=stats[:,1]/stats[:,0];ex2=stats[:,2]/stats[:,0];err=abs(V0-(M*pm[0]-(M-1)*pm[1]));assert err<=2*budget*np.cosh((R+d)*B)*2**(-ell)/Z+3e-11
 for th in (.55,M/(2*M-1),.83,.945):
  mix=np.array([th,1-th]);mean=mix@pm;var=mix@ex2-mean**2;assert var>0
  K=M/th;cv=(M-th)/np.sqrt(th*(1-th));assert V0<=K*mean+err+3e-11 and abs(V0-mean)<=cv*np.sqrt(var)+err+3e-11
  records.append([R,format(th,'.7g'),format(mean,'.8g'),format(var,'.8g')]);C['entire_real_N41_single_remote_mean_and_true_variance']+=1
print(json.dumps(dict(counts=C,N41_full_pin=format(V0,'.12g'),N41_readings=records,scope='Finite controls on true-family normalizations with negligible O(N^3*10^-80) bare baseline at N=41; no actual limiting law/variance.'),sort_keys=True,indent=2))
