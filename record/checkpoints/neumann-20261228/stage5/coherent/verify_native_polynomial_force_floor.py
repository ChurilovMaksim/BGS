#!/usr/bin/env python3
"""Source-specific finite and inequality guards for the polynomial native force floor, not a proof of the limiting floor."""
if not __debug__:raise RuntimeError('No optimized execution; all explicit scientific checks are mandatory.')
import itertools,math,random,json
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from verify_native_one_unread_and_five_residue import actual
def ck(v,t):
 if not v:raise RuntimeError(str(t))
rng=random.Random(301971)
def cone(u,s):return 1 if abs(s)>=2*abs(u) else -1 if 2*abs(s)<=abs(u) else 0
def V(M):return 16*mp.log1p(mp.mpf(M)/10**6)**2
def conic():
 # Independent exact rational interval endpoint tests in eigencoordinates: encompass irrational lambda
 # by [5.82,5.83], inverse in [.171,.173]. Every outer endpoint bound then has slack.
 count=0;by=[0,0,0];ratio=mp.mpf(0); tests=0
 for u,s in itertools.product(range(-17,18),repeat=2):
  if not (u or s):continue
  M=max(abs(u),abs(s));cl=cone(u,s)
  for la,si in itertools.product([F(582,100),F(583,100)],[F(171,1000),F(173,1000)]):
   for j,h in itertools.product([-1,0,1],repeat=2):
    a=la*u+F(j*M,100);b=si*s+F(h*M,100);cb=cone(a,b);m=max(abs(a),abs(b));count+=1;by[cl+1]+=1
    if cl==-1:ck(cb==-1 and m>=5*M,'unstable cone expansion')
    elif cl==0:ck(cb==-1 and m>=2*M,'neutral to unstable')
    elif cb==1:ck(4*m<=M,'stable cone contraction')
 for x in [F(1,2),1,2,100,10**5,10**6,10**8,10**12,10**18,10**50,10**120]:
  a=mp.mpf(x.numerator)/int(x.denominator);d=min(V(a)-V(a/4),V(2*a)-V(a),V(a))
  ck(d>mp.mpf('1e-13'),'strict low escape')
  if a>=10**12:ck(d>=4*mp.log(a),'polynomial large escape')
  if a<=10**12:ck(mp.e**(-d)*(1-mp.mpf(1000)*mp.mpf('1e-80'))**(-mp.ceil(16*a)-2)+mp.mpf('1e-70')<1-mp.mpf('1e-14'),'quantitative low margin')
  for j in [1,100,10**6,10**25]:
   ck(V(1000*j)+V(6009*j)<j,'entire discontinuous far-weight cost')
   tests+=1
 ck(50*F(1,10**12)**2<F(1,1000*2000),'A_H vs excursion logarithmic exponent')
 return count,by,tests
def ctr(a,n):return (a+n//2)%n-n//2
def crossing():
 c=0;negative=False
 for n in [2047,4097,8193,32769,100003,1000003,2000003]:
  hh=max(1,n//100000);step_lim=n//100000
  K={0,1,-1,n//512,-n//512,n//64,-(n//64)}
  K|={rng.randint(-n//64,n//64) for _ in range(40)}
  for k in K:
   if abs(k)>n/64:continue
   for v in [-hh,0,hh]:
    for j in sorted({0,max(0,step_lim-1)}):
     for d,e in itertools.product([-1,0,1],repeat=2):
      dk=9*j*d;dc=j*e
      for b,a in [(3*k+2*v+dk,4*k+3*v+dc),(3*(k+dk)-2*(v+dc),-4*(k+dk)+3*(v+dc))]:
       B,A=ctr(b,n),ctr(a,n)
       ck(not(abs(B)>n/64 and abs(A)<=hh),'low-to-high impossible in actual forward/inverse lifts')
       if j==0 and abs(B)>n/64 and abs(A)>hh:negative=True
       c+=1
 ck(negative,'bare can cross horizontally if vertical aperture is removed');return c
def norm_evidence(U):
 n=len(U);m=5 if n<=3 else 4;X=list(itertools.product(range(n),repeat=m));W=np.array([math.prod(U[x[j],x[(j+1)%m]] for j in range(m)) for x in X]).reshape([n]*m);A=np.arange(n);Z=np.exp(2j*np.pi*A[:,None]*A/n)/math.sqrt(n)
 K={(a,b):U*np.conj(U[np.ix_((A+a)%n,(A+b)%n)]) for a,b in itertools.product(range(n),repeat=2)}
 high=np.array([min(k,n-k)>0 for k in A]);total=0;zero=0
 # Fourier fibers include ordinary-midpoint phases depending on labels; scalar edge gauges cancel on a cyclic word.
 B={(a,b):Z.conj().T@E@Z for (a,b),E in K.items()}
 for x in X:
  W2=np.roll(W,tuple(-v for v in x),tuple(range(m)));raw=np.sum(W*W2.conj())
  Y=np.eye(n,dtype=complex);D=np.eye(n,dtype=complex);runs=0j
  for i,s in enumerate(x):
   t=x[(i+1)%m];Y=Y@K[s,t];E=B[s,t].copy()
   if s==0:E[0,:]=0
   if t==0:E[:,0]=0
   D=D@E
  ck(abs(raw-np.trace(Y))<4e-12 and abs(raw-int(not any(x))-np.trace(D))<4e-12,'complete physical d and exact scalar line')
  if (total%113)==0:
   for masks in itertools.product([False,True],repeat=m):
    J=[np.flatnonzero(high==y) for y in masks];Z0=np.eye(len(J[0]),dtype=complex)
    for i,s in enumerate(x):
     t=x[(i+1)%m];Z0=Z0@B[s,t][np.ix_(J[i],J[(i+1)%m])]
    runs+=np.trace(Z0)
   ck(abs(raw-runs)<3e-12,'exact cyclic horizontal run expansion');zero+=2**m
  total+=1
 return total,zero
def excursion():
 count=0;huge=0
 # Modest examples: verify exact wrapped maximum bound and high-entry growth,
 # not the asymptotically chosen H,R ratio which cannot be reached numerically.
 for n,H,R in [(101,1,7),(211,2,19),(503,3,33),(1009,4,43)]:
  for _ in range(150):
   x=[rng.randint(-H,H),rng.randint(-H,H)]
   for _ in range(250):x.append(ctr(6*x[-1]-x[-2]+rng.randint(-2*H,2*H),n))
   a=[max(abs(u),abs(v)) for u,v in zip(x,x[1:])];small=[i for i,v in enumerate(a) if v<=H]
   for i,j in zip(small,small[1:]):
    if i+1==j:continue
    M=max(abs(k) for k in x[i+1:j+1]);ck(8*M>=n-2*H,'nonbase excursion requires genuine wrap');huge+=1
   for i in range(len(a)-1):
    ck(a[i+1]<=7*a[i]+2*H,'one-step growth true modulus')
    count+=1
 # Explicit kick-free shadow orbit starts at low and actually wraps before any forced return.
 ck(huge>0,'nonvacuous complete excursions')
 return count,huge
def go():
 mp.mp.dps=112;c=conic();r=crossing();P=[]
 for n in [3,5]:
  for t in ['1e-80','.137']:
   U,M,z=actual(n,mp.mpf(t));P.append((n,t)+norm_evidence(np.array(U.tolist(),complex)))
 return {'result':'PASS','reviewed_source_sha256':'a87fca6cb7f65f9345ec90ec367783ef23df6cae2625b2d71372f54eadee3eb6','exact_core_corner_tests_and_cone_histogram_and_weight_guards':c,'exact_bidirectional_finite_alias_guards':r,'literal_and_declared_stress_N_tau_dword_count_sector_products':P,'modular_excursion_local_checks_and_nonempty_complete_examples':excursion(),'negative':'bare crosses horizontal cutoff without low-vertical output; high horizontal channel cannot be replaced by bare','scope':'Finite exact controls and stress only; no numerical claim about asymptotic or startup dimension.'}
if __name__=='__main__':print(json.dumps(go(),sort_keys=True,indent=2))
