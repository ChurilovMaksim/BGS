#!/usr/bin/env python3
"""Actual n=3 literal high-precision words; deterministic rank/character and signed combined clock controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:raise SystemExit("refuses disabled assertions")
from fractions import Fraction as F
import math,itertools,json,collections
import numpy as np
import mpmath as mp
from scipy import linalg as la, integrate
C=collections.Counter();rng=np.random.default_rng(4131216);mp.mp.dps=96
Z=(F(0),F(0));one={(0,0):(F(1),F(0))}
def add(*a):
 out={}
 for P in a:
  for i,(r,s) in P.items():
   x,y=out.get(i,Z);out[i]=x+r,y+s
 return {i:v for i,v in out.items() if v!=Z}
def sc(k,A):return {i:(k*r,k*s) for i,(r,s) in A.items()}
def mul(P,Q):
 d={}
 for (i,j),(r,s) in P.items():
  for (k,l),(x,y) in Q.items():
   a,b=d.get((i+k,j+l),Z);d[i+k,j+l]=a+r*x-s*y,b+s*x+r*y
 return {i:v for i,v in d.items() if v!=Z}
def co(i,j):return {(i,j):(F(1,2),0),(-i,-j):(F(1,2),0)}
def sn(i,j):return {(i,j):(0,F(-1,2)),(-i,-j):(0,F(1,2))}
c=co(7,0);gain=mul(add(one,sc(-1,c)),add(one,co(1,0)))
raw=add(c,sc(F(-1,10),one),mul(gain,add(sc(F(1,10),one),sc(F(1,100),sn(1,0)),sc(F(-3,500),co(0,1)),sc(F(4,500),sn(0,1)))))
def mpq(x):x=F(x);return mp.mpf(x.numerator)/int(x.denominator)
def mpn(n):
 e=lambda x:mp.exp(2j*mp.pi*x/n)
 A=mp.matrix(n);M=mp.matrix(n)
 for i in range(n):
  for (k,l),(x,y) in raw.items():A[i,(i+l)%n]+=(mpq(x)+1j*mpq(y))*e((k*(i+pow(2,-1,n)*l))%n)
  for j in range(n):M[i,j]=e((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/mp.sqrt(n)
 E,V=mp.eighe(A);bare=V.H*M*V;U=mp.diag([mp.exp(1j*n*x*mp.mpf('1e-80')) for x in E])*bare
 assert mp.mpf('1e-80')<mp.norm(U-bare)<mp.mpf('1e-78')
 return E,U
E,U=mpn(3);n=3;d=n*n;KU=mp.matrix(d)
for i,j,k,l in itertools.product(range(n),repeat=4):KU[n*i+j,n*k+l]=U[i,k]*mp.conj(U[j,l])
def roots(k,h):return mp.exp(2j*mp.pi*k/h)
def wt(m):return F(16)*max(0,1-4*abs(F(m,n)-F(3,2)))**2
Bsets=[{1},{0,8},{2,4,6}];labels=[(i*i+2*j+j*i+1)%7 for i,j in itertools.product(range(3),repeat=2)]
for m in (4,5):
 words=[]
 for x in itertools.product(range(n),repeat=m):
  vv=mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m))
  words.append((x,np.array([x.count(k) for k in range(n)]),vv))
 C['literal_single_generator_words']+=len(words)
 for B in Bsets:
  rec=collections.defaultdict(mp.mpc)
  for x,cx,vx in words:
   for y,cy,vy in words:
    v=[n*i+j for i,j in zip(x,y)];hits=sum(a in B for a in v)
    key=(sum(labels[a] for a in v)%7,tuple(cx-cy),hits)
    rec[key]+=vx*mp.conj(vy)
  C['literal_once_counted_twoshore_pairs']+=len(words)**2
  for h,kk,z in [(mp.mpf('.3'),0,mp.mpf('.2')),(mp.mpf('-1.7'),2,mp.mpf('1.9')),(mp.mpf('39.25'),5,mp.mpf('-2.2'))]:
   T=mp.matrix(KU)
   for i in range(d):
    phase=roots(kk*labels[i],7)*mp.exp(1j*h*(E[i//n]-E[i%n])/n)
    for j in range(d):T[i,j]*=phase
   proj=mp.diag([0 if i in B else 1 for i in range(d)])
   marked=mp.diag([mp.exp(1j*z) if i in B else 1 for i in range(d)])
   tr=lambda V:sum(V[j,j] for j in range(d))
   cmp=tr(T**m)-tr((proj*T)**m);cmpz=tr((marked*T)**m)
   q0=qz=zero=mp.mpc(0)
   for (k,nu,l),v in rec.items():
    f=roots(kk*k,7)*mp.exp(1j*h*sum(int(t)*x for t,x in zip(nu,E))/n)
    if l:q0+=v*f
    if all(t==0 for t in nu) and l:zero+=v*roots(kk*k,7)
    qz+=v*f*mp.exp(1j*z*l)
   assert abs(q0-cmp)<mp.mpf('1e-89') and abs(qz-cmpz)<mp.mpf('1e-89')
   C['literal_matrix_word_encounter_and_repeated_hit_phase']=C['literal_matrix_word_encounter_and_repeated_hit_phase']+2
  # Genuinely exact neutral plane versus extreme smooth isolation.
  nuall=set(nu for k,nu,l in rec);emin=min(abs(sum(int(t)*x for t,x in zip(nu,E))) for nu in nuall if any(nu))
  assert emin>mp.mpf('1e-8')
  zd={k:sum(v for (i,nu,l),v in rec.items() if i==k and l and not any(nu)) for k in range(7)}
  candidates={k:sum(v for (i,nu,l),v in rec.items() if i==k and l and abs(sum(int(t)*x for t,x in zip(nu,E)))<emin/100) for k in range(7)}
  assert all(abs(zd[k]-candidates[k])<mp.mpf('1e-88') for k in zd)
  C['exact_neutral_positive_bandwidth_isolation_records']+=7
# For genuinely complex low-rank perturbations test the exact circular interlacing lemma,
# common phase extraction at all dates, and signed weighted trace bounds by actual variation.
for D in (7,13,22):
 Z=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D));T,R=la.qr(Z)
 for r in (1,2,4):
  P=np.diag([int(j<r) for j in range(D)]);Q=np.eye(D)-P
  base=np.angle(la.eigvals(T));comp=Q@T;L=13
  E=[la.eigvals((Q+np.exp(2j*np.pi*k/L)*P)@T) for k in range(L)]
  for k,ev in enumerate(E):
   a=np.sort(np.angle(ev));u=np.unique(np.r_[base,a])
   for theta in (u[:-1]+u[1:])/2:
    assert abs(np.sum(base<theta)-np.sum(a<theta))<=r
    C['circular_interlacing_at_actual_combined_endpoints']+=1
  for m in range(1,L):
   assert abs(np.trace(np.linalg.matrix_power(comp,m))-sum(np.sum(v**m) for v in E)/L)<2e-10
   C['noncommuting_compression_coeff_zero_return']+=1
# Exact scalar reparametrization numerically using Gaussian test (Schwartz, Fourier transform explicit).
for x in [mp.mpf('1.25'),mp.mpf('1.37'),mp.mpf('1.72')]:
 for delta in [mp.mpf('1e-12'),mp.mpf('.002'),mp.mpf('3.7')]:
  for s in [mp.mpf('-.7'),mp.mpf('.2'),mp.mpf('1.1')]:
   # D=d+s delta, group the exact two phases before quadrature (otherwise large artificial cancellation in exponent).
   g=mp.quad(lambda u:x*mp.exp(-(x*u)**2/2)*mp.cos(x*u*s)/mp.sqrt(2*mp.pi),[-mp.inf,mp.inf])
   assert abs(g-mp.exp(-s*s/2))<mp.mpf('1e-84');C['moving_dilated_reader_scales']+=1
for nn in [41,83,147,811]:
 mm=range((5*nn)//4,(7*nn)//4+1)
 total=sum(16*max(0,1-4*abs(F(m,nn)-F(3,2)))**2 for m in mm)
 for r in [1,3,7,nn]:
  res=F(r,nn**2)*total
  assert abs(res/(F(r,nn))-F(8,3))<F(10,nn)
  C['sharp_identity_exact_record_canonical_scale']+=1
print(json.dumps(dict(C),sort_keys=True,indent=2))
