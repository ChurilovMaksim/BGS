"""Exact finite Q(sqrt2), quotient and power-phase controls; no native W6 asymptotic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import gcd,lcm
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
rng=Random(19151916)
# Exact Wiener exponent safety using elementary rational lower bound log(lambda)/2 > .8.
# exp(1.6)<5 via finite exponential series + geometric tail; lambda>5.
def factorial(n):
 out=1
 for j in range(1,n+1):out*=j
 return out
x=F(8,5);M=15
upper=sum(x**j/factorial(j) for j in range(M+1))+x**(M+1)/factorial(M+1)/(1-x/F(M+2))
check(upper<5,"rational_log_lambda_lower")
# Stronger log(lambda)/2>.85, enough margin >.4; lambda>29/5 (sqrt2>7/5)
x=F(17,10);upper=sum(x**j/factorial(j) for j in range(M+1))+x**(M+1)/factorial(M+1)/(1-x/F(M+2))
check(upper<F(29,5),"strong_log_lambda_lower")
omega=F(21,100000)
for q in [F(i,2) for i in range(-2000,2001)]:
 check(F(85,100)-omega*(abs(q)+abs(q-1))>F(2,5),"power_margin")
 check(F(85,100)-2*omega*abs(q)>F(2,5),"primitive_weight_margin")
# Exact log(1/(1-.0002)) <= t/(1-t) < .000201 by series bound.
t=F(2,10000)
check(t/(1-t)<F(201,10**6),"wiener_log_budget")
# Complex phase error using arbitrary rational Pythagorean unit phases and
# rational magnitudes, no division by vanishing amplitudes.
def ca(a,b):return(a[0]+b[0],a[1]+b[1])
def cs(t,a):return(t*a[0],t*a[1])
def cn(a):return a[0]**2+a[1]**2
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def cm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pwc(a,n):
 b=(F(1),F(0))
 for _ in range(n):b=cm(b,a)
 return b
ph=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0))]
for p,q in product(range(1,9),repeat=2):ph.append((F(p*p-q*q,p*p+q*q),F(2*p*q,p*p+q*q)))
for _ in range(4000):
 a,b=rng.choice(ph),rng.choice(ph); r=F(rng.randrange(0,100),19);s=F(rng.randrange(0,100),17)
 check(cn(a)==cn(b)==1,"phase_pythagorean")
 check(r*r*cn(sub(a,b))<=4*cn(sub(cs(r,a),cs(s,b))),"weighted_phase_inequality")
 h=rng.randrange(1,15)
 check(cn(sub(pwc(a,h),pwc(b,h)))<=h*h*cn(sub(a,b)),"harmonic_telescope")
# Exact arrangement of once-counted toral rectangles with wraps; reconstruct
# via arrangement atoms in each coordinate, check union incl boundary convention.
for q in range(3,18):
 for _ in range(20):
  rect=[(rng.randrange(q),rng.randrange(q),rng.randrange(q),rng.randrange(q)) for _ in range(4)]
  def interval(x,a,b):return (a<=x<b) if a<=b else (x>=a or x<b)
  direct={(x,y) for x,y in product(range(q),repeat=2) if any(interval(x,a,b) and interval(y,c,d) for a,b,c,d in rect)}
  cutsx=sorted({0,q}|{v for a,b,c,d in rect for v in (a,b)})
  cutsy=sorted({0,q}|{v for a,b,c,d in rect for v in (c,d)})
  cells=Counter()
  for l,r in zip(cutsx,cutsx[1:]):
   for u,v in zip(cutsy,cutsy[1:]):
    pts=set(product(range(l,r),range(u,v)))
    hit=bool(pts&direct)
    check(not hit or pts<=direct,"rectangle_cell_constant")
    if hit:cells.update(pts)
  check(set(cells)==direct and all(v==1 for v in cells.values()),"once_counted_union")
# Exact ordered real quadratic field operations and signs.
def qa(a,b):return(a[0]+b[0],a[1]+b[1])
def qs(a,b):return(a[0]-b[0],a[1]-b[1])
def qm(a,b):return(a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def qcon(a):return(a[0],-a[1])
def qsign(a):
 x,y=a
 if x>=0 and y>=0:return int(x>0 or y>0)
 if x<=0 and y<=0:return -int(x<0 or y<0)
 return (1 if x*x>2*y*y else -1)*(1 if x>0 else -1)
def qabs(a):return a if qsign(a)>=0 else (-a[0],-a[1])
def qle(a,b):return qsign(qs(a,b))<=0
lam=(3,2);li=(3,-2);one=(1,0);zero=(0,0)
def qp(t):
 a=one;b=lam if t>=0 else li;t=abs(t)
 while t:
  if t&1:a=qm(a,b)
  b=qm(b,b);t//=2
 return a
def norm(a):return qm(a,qcon(a))[0]
# Exact nearest balancing threshold choose adjacent t such that ratio in [1,lambda²].
def balance(a):
 u=qabs(a);v=qabs(qcon(a));t=0
 while qle(u,v) and u!=v:u=qm(u,lam);v=qm(v,li);t+=1
 while not qle(u,qm(v,qp(2))):u=qm(u,li);v=qm(v,lam);t-=1
 b=qm(a,qp(t));return b,t
for _ in range(400):
 a=(rng.randrange(-40,41),rng.randrange(-40,41))
 if norm(a)==0:continue
 a=qm(a,qp(rng.randrange(-180,181)))
 b,t=balance(a);D=abs(norm(a));limit=qm((D,0),qp(2))
 check(norm(a)==norm(b),"balance_det_invariance")
 check(qle(qm(qabs(b),qabs(b)),limit) and qle(qm(qabs(qcon(b)),qabs(qcon(b))),limit),"quadratic_balance_bound")
 check(qm(b,qp(-t))==a,"exact_huge_unit_factorization")
 # fused pair determinant after independent balancing and shortest lag
 a2=(rng.randrange(-30,31),rng.randrange(-30,31))
 if norm(a2)==0:continue
 a2=qm(a2,qp(rng.randrange(-150,151)));b2,t2=balance(a2)
 m=rng.randrange(2,101);d0=rng.randrange(-1000,1001)
 d=(d0-t2+t)%m
 if 2*d>m:d-=m
 check(2*abs(d)<=m,"shortest_fused_lag")
 B=qa(b,qm(b2,qp(d)));U2=qm((max(D,abs(norm(a2))),0),qp(2))
 est=qm(qm((4,0),U2),qp(abs(d)))
 check(qle((abs(norm(B)),0),est),"balanced_pair_det_bound")
 check((norm(B)==0)==(B==zero),"centralizer_irreducibility")
# Exact cyclic quotient group additional low-exponent subgroup K0,
# condition on B and compare all extension fibre multiplicities.
for q in range(2,25):
 for d in range(1,q+1):
  if q%d:continue
  K0=set(range(0,q,d));R=q//d;Kdual=[g for g in range(q) if all(g*k%q==0 for k in K0)]
  for c in range(1,q+1):
   B={((q//gcd(q,c))*j)%q for j in range(q)}
   total={ (x+y)%q for x in B for y in K0}
   for a in [1,2,3,q-1]:
    pre=[x for x in range(q) if a*x%q in total]
    for g0 in Kdual:
     allowed=[g for g in Kdual if all((g-g0)*b%q==0 for b in B)]
     actual=Counter(a*g%q for g in allowed)
     expect={u for u in range(q) if all((u-a*g0)*x%q==0 for x in pre)}
     check(set(actual)==expect and len(set(actual.values()))==1,"quotient_conditional_extension")
     check(len(K0)<=R,"low_exponent_cardinality")
# Nonnative countercontrol: uniform energy over M roots of unity but
# split phase-zero energy into M² small coefficients, inflating coherent sum.
# Work with coefficient polynomials: energy Fourier full geometric series
# vanishes at nontrivial M-th roots; amplitude poly = that series + (M-1)/sqrt(M).
for k in range(2,24):
 M=k*k
 a=F(1,k);b=F(1,M*k)
 check(M*M*b*b==a*a==F(1,M),"energy_phase_uniform_countercontrol")
 check(M*M*b-a==F(M-1,k)>0,"energy_l1_coherent_countercontrol")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS exact finite algebra; no native fixed-pin evaluation.")
