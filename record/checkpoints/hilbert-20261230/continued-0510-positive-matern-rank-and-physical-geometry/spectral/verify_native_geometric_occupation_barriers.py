#!/usr/bin/env python3
"""Finite arithmetic, transverse dimension logic, single soft unions and literal-word Fourier readers. LY itself is an analytic input."""
import sys
if not __debug__:raise SystemExit("refuses disabled assertions")
import itertools,math,json
from collections import Counter,defaultdict
from fractions import Fraction as F
import mpmath as mp
C=Counter();mp.mp.dps=94
def expup(x,n):
    s=sum(x**j/math.factorial(j) for j in range(n+1));return s+x**(n+1)/math.factorial(n+1)/(1-x/(n+2))
def explot(x,n):return sum(x**j/math.factorial(j) for j in range(n+1))
def mincost(H,q,p):return 2*q*H*p
# Certified logarithm brackets of both rates without machine logs.
hh=F(1762747,10**6); hhh=F(1762748,10**6);l=F(1791760,10**6)
lower=F(582842712,10**8); upper=lower+F(1,10**8)
assert (lower-3)**2<8<(upper-3)**2 and expup(hh,28)<lower and explot(hhh,28)>upper and explot(l,28)>6
a=hh-F(1,10**6); b=hhh+F(1,10**6);cg=2*a-b;cp=2*a
for h,r,s in [(b,F(500002,10**6),F(250001,10**6)),(l,F(50824,10**5),F(25412,10**5))]:
 assert h/(2*cg)<r and h/(2*cp)<s
assert 1-2*F(51,100)*cg/l<-F(1,1000);assert 1-2*F(26,100)*cp/l<-F(1,100)
# Positive-dimension and upper entropy implication for product exponents of unequal sizes.
for i,j in itertools.product(range(1,8),repeat=2):
 lambdas=[F(11+i,10),F(11+j,10)];hm=max(lambdas)
 for x,y in itertools.product(range(12),repeat=2):
  d1,d2=F(x,11),F(y,11);h=lambdas[0]*d1+lambdas[1]*d2
  assert h<=hm*(d1+d2)
  if h>hm:assert d1+d2>1
  C['unequal_product_exponents_and_conditional_dimensions']+=1
# Exact complimentary-plane transversal at nonstandard tilted splittings.
for s in (-4,-1,0,2,7):
 for n in itertools.product(range(-2,3),repeat=4):
  if not any(n):continue
  # two unstable/stable graphs (u,0,su,0), (0,v,0,sv); stable graphs with s+1
  u=(n[0]+s*n[2],n[1]+s*n[3]);v=(n[0]+(s+1)*n[2],n[1]+(s+1)*n[3])
  assert any(u+v);C['all_normal_transverse_to_at_least_one_plane']+=1
# Positive law for the CLASSICAL entropy calibrations only. Enumerate exact full word probabilities:
# nonergodic mixture of diagonal/product symbols, or a pinned periodic atom/product symbols.
for n in (2,3):
 for m in (1,2,3):
  atom=(0,)*m;words=list(itertools.product(range(n),repeat=m))
  for s in [F(i,6) for i in range(1,6)]:
   for which in ['relation','point']:
    probs=[]
    for x,y in itertools.product(words,repeat=2):
     p=(1-s)/n**(2*m)
     if which=='relation' and x==y:p+=s/n**m
     if which=='point' and x==y==atom:p+=s
     probs.append(p)
    assert sum(probs)==1
    H=-sum(float(x)*math.log(float(x)) for x in probs)
    bulk=float(2*(1-s)+(s if which=='relation' else 0))*m*math.log(n)
    hs=-sum(float(x)*math.log(float(x)) for x in [s,1-s])
    assert -1e-12<=H-bulk<=hs+1e-12;C['finite_entropy_cost_mixture_calibrations']+=1
# Singular jet test on the nonreduced cusp (y²−x³)^k and zero normals at the origin.
for k in range(1,10):
 for i in range(3*k+1):
  for j in range(2*k+1):
   if i//3+j//2==k and i%3==j%2==0:
    a=(-1)**(i//3)*math.comb(k,i//3)
    assert a and i+j>=2*k;C['singular_level_jet_nonzero_derivatives']+=1
# Blur/compact-net single smooth Boolean lower and upper acceptance, checked as exact rational moments.
def step(t):
 if t<=0:return F(0)
 if t>=1:return F(1)
 return t*t*(3-2*t)
pts=[(F(-1),F(0)),(F(0),F(0)),(F(1,2),F(-1,2)),(F(1),F(1)),(F(1),F(-1))]
params=[(F(1),F(-1),F(0)),(F(1),F(1),F(0)),(F(0),F(1),F(-1)),(F(1),F(0),F(0))]
u=F(1,5);p0=F(1,2);p1=F(3,4)
for w in itertools.combinations_with_replacement(range(len(pts)),6):
 accepted=False;possible=False;fprod=F(1)
 for a1,b1,c1 in params:
  vals=[abs(a1*pts[k][0]+b1*pts[k][1]+c1) for k in w]
  f=sum(step((3*u-v)/u) for v in vals)/len(w)
  accepted|=(sum(v<=u for v in vals)>=len(w)*p1)
  possible|=(sum(v<=3*u for v in vals)>=len(w)*p0)
  fprod*=1-step((f-p0)/(p1-p0))
 H=1-fprod
 assert 0<=H<=1 and (not accepted or H==1) and (possible or not H)
 C['simultaneous_unknown_relation_gate_envelopes']+=1
# Native N=3, exact symbolic-frequency orientation of raw midpoint sample, 94 digits for frozen tau.
N=3;ii=mp.j;tw=2*mp.pi;M=mp.matrix(N);A=mp.matrix(N)
R=lambda t:(1-mp.cos(7*t))*(1+mp.cos(t))
for x in range(N):
 t=tw*x/N;A[x,x]=mp.cos(7*t)-mp.mpf('.1')+R(t)*(mp.mpf('.1')+mp.mpf('.01')*mp.sin(t))
 for d in (-1,1):
  z=tw*((x+2*d)%N)/N;A[x,(x+d)%N]+=R(z)*(-3-4*d*ii)/1000
 for y in range(N):M[x,y]=mp.exp(ii*tw*((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/N)/mp.sqrt(N)
E,B=mp.eighe(A);bare=B.H*M*B;U=mp.diag([mp.exp(ii*N*mp.mpf('1e-80')*e) for e in E])*bare
assert mp.mpf('1e-80')<mp.norm(U-bare)<mp.mpf('1e-78')
K=mp.matrix(9);tags=[]
for i,j in itertools.product(range(3),repeat=2):
 tags.append(int(i==j))
 for a1,b1 in itertools.product(range(3),repeat=2):K[3*i+j,3*a1+b1]=U[i,a1]*mp.conj(U[j,b1])
for m in (4,5):
 words=[(w,mp.fprod(U[w[(j+1)%m],w[j]] for j in range(m)),sum(E[i] for i in w)) for w in itertools.product(range(N),repeat=m)]
 for h in [mp.mpf(0),mp.mpf('.4')]:
  channels=[mp.mpc(0)]*(m+1)
  for x,a,ex in words:
   for y,b0,ey in words:
    k=sum(i==j for i,j in zip(x,y))
    channels[k]+=a*mp.conj(b0)*mp.exp(ii*h*(ex-ey)/N)
  for l in range(m+1):
   phase=[mp.exp(ii*(tw*l*tags[k]/(m+1)+h*(E[k//3]-E[k%3])/N)) for k in range(9)]
   T=mp.diag(phase)*K;W=T**m
   assert abs(sum(W[i,i] for i in range(9))-sum(z*mp.exp(ii*tw*l*k/(m+1)) for k,z in enumerate(channels)))<mp.mpf('1e-85')
   C['literal_fixed_kick_common_phase_and_occupation_reader']+=1
  C['literal_twoshore_pairs_for_joint_occupation_and_charge']+=len(words)**2
# Counterexample to mistaking small temporal mean for pointwise tracking.
xx=[-1,1]*17;yy=[-i for i in xx];assert sum(xx)==sum(yy) and sum(x==y for x,y in zip(xx,yy))==0
print(json.dumps(dict(C),sort_keys=True,indent=2))
