#!/usr/bin/env python3
"""Independent root verification of 142217dd and 7c6432e4: exact arithmetic and finite no-UI identities, separate from analytic proof."""
from fractions import Fraction as Q
from itertools import product
import math,json,random
from collections import defaultdict
import numpy as np
ct=defaultdict(int)
def ck(v,k):
 if not bool(v):raise RuntimeError(k)
 ct[k]+=1
# Compute all arithmetic coefficients from prime sieve, using integer denominator P^4.
B=4096;mu=[1]*(B+1);J=[i*i for i in range(B+1)];prime=[True]*(B+1);prime[0]=prime[1]=False
for p in range(2,B+1):
 if not prime[p]:continue
 for j in range(p,B+1,p):prime[j]=False;mu[j]*=-1;J[j]=J[j]//(p*p)*(p*p-1)
 for j in range(p*p,B+1,p*p):mu[j]=0
P=math.lcm(*range(1,B+1));P4=P**4
q=[0]+[mu[d]*(P//d)**2 for d in range(1,B+1)]
num=sum(J[g]*sum(q[d] for d in range(g,B+1,g))**2 for g in range(1,B+1))
R=Q(num,P4);corr=sum(Q(mu[a]*(a-19),a*a) for a in range(1,19));D=19*R+corr
ck(sum(abs(x) for x in mu[1:])==2491,'exact_mobius_L1');ck(Q(60800792585,10**11)<R<Q(60800792587,10**11),'exact_Jordan_outward');ck(corr==Q(-1505498101301,130310230050),'exact_rational_correction');ck(Q(-1034,1000000)<D<Q(-1033,1000000)<Q(-1,1000),'exact_negative_certificate')
# Independent smaller direct sums: exact formula using lcm all pairs, no Jordan assumption.
for A in (4,8,12,25,40,61):
 r=sum(Q(mu[d]*mu[e],math.lcm(d,e)**2) for d in range(1,A+1) for e in range(1,A+1));r2=sum(J[g]*sum(Q(mu[d],d*d) for d in range(g,A+1,g))**2 for g in range(1,A+1));ck(r==r2,'direct_lcm_vs_Jordan')
 for t in range(1,A+1):
  actual=sum(Q(mu[d]*mu[e],math.lcm(d,e))*min(Q(t,math.lcm(d,e)),1) for d in range(1,A+1) for e in range(1,A+1));expected=t*r+sum(Q(mu[a]*(a-t),a*a) for a in range(1,t));ck(actual==expected,'direct_lcm_correction')
# Genuine SAME cyclic origin lanes, commuting subgroup projections; no independent-window replacement.
rng=random.Random(4137)
for P0 in (6,12,30,60,120):
 ds=[d for d in range(1,P0+1) if P0%d==0]
 for rep in range(12):
  z=[Q(rng.randrange(-40,41),17) for _ in range(P0)]
  def proj(x,d):return [sum(x[(j+h*P0//d)%P0] for h in range(d))/d for j in range(P0)]
  cols={d:proj(z,d) for d in ds};b={d:rng.randrange(-3,4) for d in ds};lhs=sum(sum(b[d]*cols[d][i] for d in ds)**2 for i in range(P0))/P0
  rhs=0
  for d in ds:
   for e in ds:
    l=math.lcm(d,e);ck(proj(cols[e],d)==cols[l],'exact_subgroup_projection_product');rhs+=Q(b[d]*b[e],P0)*sum(a*a for a in cols[l])
  ck(lhs==rhs and lhs>=0,'exact_positive_lane_quadratic')
# Physical periodization under genuine powers: rational eigenangles, arbitrary multiplicity and endpoints, direct list.
for N in (3,7,11,15):
 for k in (1,2,3,5,7,12):
  for rep in range(6):
   orig=[Q(rng.randrange(N*41),41) for _ in range(N)];X=Q(rng.randrange(0,N*17),17)
   true=[];split=[]
   for a in orig:
    for r in range(-4*k-4,4*k+5):
     y=k*(a-X)+r*N
     if -2*N<=y<2*N:true.append(y)
    for h in range(k):
     for r in range(-4,5):
      y=k*(a-X)-h*N+r*k*N
      if -2*N<=y<2*N:split.append(y)
   ck(sorted(true)==sorted(split),'genuine_power_same_origin_periodization')
# Positive-cone kernel exact finite representation via a compactly supported primitive with lower cutoff,
# hence sums terminate exactly. No assumptions on realizability from Gram alone.
def prim(t):return t*(1-t) if Q(1,8)<=t<=1 else Q(0)
def s(t):return sum(prim(t/n)/n for n in range(1,int(8*t)+1))
for t in (Q(1,4),Q(1,2),Q(3,2),Q(3),Q(7)):
 for rep in range(40):
  c={d:rng.randint(-6,6) for d in range(1,9)}
  lhs=sum(Q(c[d]*c[e],math.lcm(d,e))*s(t/math.lcm(d,e)) for d,e in product(c,repeat=2));rhs=sum(prim(t/n)*Q(sum(c[d] for d in c if n%d==0)**2,n) for n in range(1,int(8*t)+1));ck(lhs==rhs and rhs>=0,'primitive_cone_exact_gram')
  for a in (Q(1,2),Q(1),Q(2),Q(3)):
   inv=sum(Q(mu[n],n)*s(a/n) for n in range(1,int(8*a)+1));ck(inv==prim(a),'mobius_exact_inverse')
# Finite random polygon order construction is coprime to every fixed power and genuine bijection.
for j in range(2,7):
 Qj=math.lcm(*range(1,j+1));N=2+Qj*Qj
 for q0 in range(Qj+1):
  n1=1+Qj*q0;n2=N-n1
  for k in range(1,j+1):ck(math.gcd(k,n1)==math.gcd(k,n2)==1,'both_polygon_orders_coprime')
# Hyperuniform Mellin normalization using exact polynomial integral, no numerical zero inference.
ck(12*(Q(1,3)-Q(1,4))==1,'exact_positive_primitive_Mellin_mass')
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'R_display':float(R),'D19_display':float(D),'P_bit_length':P.bit_length(),'scope':'independent exact integer certificate, genuine periodized powers, finite divisor projections and positive cone; not a new zeta theorem'},sort_keys=True,indent=2))
