#!/usr/bin/env python3
"""Independent Bernoulli-polynomial exact n=33 integral and full non-autonomous holomorphic monodromy tests."""
from fractions import Fraction as Q
from math import comb,factorial
from collections import Counter
import numpy as np,scipy.linalg as la,json
C=Counter();E={}
def ck(x,k):
 if not x:raise ArithmeticError(k)
 C[k]+=1
def near(x,y,k,tol):
 err=float(abs(x-y));E[k]=max(E.get(k,0.),err);ck(err<tol,k)
# Independent implementation of the quadrature via Bernoulli polynomials.
B=[Q(1)]
for m in range(1,28):B.append(-sum(comb(m+1,t)*B[t] for t in range(m))/(m+1))
def S(m,v):
 return sum(comb(m+1,b)*B[b]*((v+1)**(m+1-b)-1) for b in range(m+1))/(m+1)
for l in range(25):
 for v in (0,1,2,6,36,95):
  ck(S(l,v)==sum(j**l for j in range(1,v+1)),'independent_Bernoulli_power_sum')
def Hseg(l,q):
 h=Q(5,q); bounds=(q//4,3*q//10,7*q//20);s=Q(0)
 for x,y,c in zip(bounds,bounds[1:],(Q(5,4),Q(7,4))):
  s+=256*h**l*(h**2*(S(l+2,y)-S(l+2,x))-2*c*h*(S(l+1,y)-S(l+1,x))+c*c*(S(l,y)-S(l,x)))
 return s
nu=Q(6603300-112,4000**2);N=41**33;s=Q(N,10**80);b=N*s*s
mom=[]
for l in range(23):
 vals=[Hseg(l,41**(j+1)) for j in range(33)];mom.append(sum(Q(1,41**(2*j))*(v-(vals[j-1] if j else 0)) for j,v in enumerate(vals)))
 ck(all(vals[j]>vals[j-1] for j in range(1,33)),'conductor_inclusion_exclusion_leaves_positive_moment')
coef=[(-nu*b)**l*mom[l]/factorial(l) for l in range(23)]
lb=sum(coef[:-1]);ub=lb+coef[-1]
ck(Q('16.33523084648038359830573723657995')<lb<ub<Q('16.33523084648038359830573723658001'),'exact_33_Taylor_bounds_complete_layer_sum')
# Small exponential tails are much less than 10^-100 at actual m here.
err=24*2*1280000*Q(7,4)*b*s+nu*Q(7,4)*b*340/10**26+Q(3,N)+Q(1,10**90)
ck(err<Q('8.30e-20') and lb-err>Q('16.3352308464803835982') and ub+err<Q('16.3352308464803835984'),'direct_full_level33_round_outside_R')
for n in range(34,46):
 N1=41**n;x=Q(N1,10**80);p=N1*x**2
 ck(p>=31911 and x<Q('3.77e-8') and (3150*n+3)/Q(N1)<Q(3,10**50),'all_large_literal_full_sector_cost')
ck(Q(6603300-112,4000**2)*Q(5,16)>Q(1,8) and 1280000*Q(5,10**8)<nu/4,'signed_uniform_exponent_margin')
ck(Q(5,1000)**(-3)*Q(16,100)==1280000,'complex_tail_Cauchy_constant')
ck((Q(841,1000)+2*Q(37,1000))/(1-2*Q(37,1000))<1,'entire_moving_graph_contraction')
rng=np.random.default_rng(10816)
for m in (3,4,7):
 S0=np.array([[.46,.11j],[-.08,.54j]]);Step=la.block_diag(1.,S0);K=[]
 for j in range(m):
  X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));X-=X.conj().T.copy();X[0,0]=0
  K.append(.33*X/np.linalg.norm(X))
 prior=sum((X@X)[0,0]/2 for X in K);future=prior
 for ell in range(1,85):
  Sg=np.linalg.matrix_power(S0,ell)
  for j in range(m):
   prior+=K[j][0,1:]@Sg@K[(j-ell)%m][1:,0]
   future+=K[j][0,1:]@Sg@K[(j+ell)%m][1:,0]
 vals=[]
 for u in 2*np.pi*np.arange(64)/64:
  ss=.003*np.exp(1j*u);ff=[la.expm(ss*X)@Step for X in K];M=np.eye(3,dtype=complex)
  for f in ff:M=f@M
  ev,V=la.eig(M);j=np.argmin(abs(ev-1));w=V[:,j];w=w/w[0];zprod=1.
  for f in ff:
   w=f@w;zprod*=w[0];w=w/w[0]
  near(zprod,ev[j],'holomorphic_periodic_Floquet_line_full_monodromy',5e-14)
  vals.append(np.log(ev[j])*np.exp(-2j*u)/.003**2)
 near(np.mean(vals),prior,'independent_contour_extract_signed_quadratic_all_past_dates',2e-10)
 ck(abs(prior-future)>1e-6,'incorrect_future_lags_destroy_quadratic')
print(json.dumps({'source':'88a31de5e64f1d120c4814b7531f18ce74fed993aaccb612de70a10eed78b48f','counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E},sort_keys=True,indent=2))
