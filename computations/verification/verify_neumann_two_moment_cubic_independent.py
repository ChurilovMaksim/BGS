#!/usr/bin/env python3
"""Independent exact support, cubic carrier aliases, rational sine lower and margin checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product, permutations
from collections import defaultdict
from math import factorial
# Independently build Fourier table by convolution of complex rational pairs.
Z=(Q(0),Q(0));one={(0,0):(Q(1),Q(0))}
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(f,c):return{k:mul(v,c) for k,v in f.items()}
def plus(*fs):
 c=defaultdict(lambda:Z)
 for f in fs:
  for k,v in f.items():c[k]=add(c[k],v)
 return{k:v for k,v in c.items() if v!=Z}
def conv(a,b):
 c=defaultdict(lambda:Z)
 for k,x in a.items():
  for l,y in b.items():
   t=(k[0]+l[0],k[1]+l[1]);c[t]=add(c[t],mul(x,y))
 return{k:v for k,v in c.items() if v!=Z}
def cos(k,l=0):return{(k,l):(Q(1,2),0),(-k,-l):(Q(1,2),0)}
def sin(k,l=0):return{(k,l):(0,Q(-1,2)),(-k,-l):(0,Q(1,2))}
def raw():
 r=conv(plus(one,sc(cos(7),(-1,0))),plus(one,cos(1)))
 phase=plus(sc(cos(0,1),(Q(-3,5),0)),sc(sin(0,1),(Q(4,5),0)))
 return plus(cos(7),sc(r,(Q(1,10),0)),sc(conv(r,sin(1)),(Q(1,100),0)),sc(conv(r,phase),(Q(1,100),0)),sc(one,(Q(-1,10),0)))
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def p(v):return(v[0]%2,v[1]%2)
def at(den,n):
 x=Q(1,den);s=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n));t=s+(-1)**n*x**(2*n+1)/(2*n+1)
 return min(s,t),max(s,t)
a,b=at(5,38);c,d=at(239,16);pl,ph=16*a-4*d,16*b-4*c
assert Q(314,100)<pl<ph<Q(315,100)
def sinbr(k,N):
 x=Q(k,N)*(pl+ph)/2
 rad=Q(abs(k),N)*(ph-pl)/2 + abs(x)**48/factorial(48)
 val=sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(24))
 return val-rad,val+rad
def times(x,y):
 z=[a*b for a in x for b in y];return min(z),max(z)
def check():
 g=raw();assert len(g)==32 and (0,0) not in g
 v=((9,0),(8,1),(7,1))
 assert [g[k] for k in v]==[(0,Q(1,800)),(Q(3,4000),Q(1,1000)),(Q(3,2000),Q(1,500))]
 assert all(len({(k%N,l%N) for k,l in g})==len(g) for N in [41,1681,68921])
 sizes=[]
 for N in [41,1681,68921]:
  for r in [1,2]:assert not any(sum(k for k,l in w)%N==24%N and sum(l for k,l in w)%N==2%N for w in product(g,repeat=r))
  triples={w for w in product(g,repeat=3) if {p(x) for x in w}=={(1,0),(1,1),(0,1)} and sum(k for k,l in w)%N==24%N and sum(l for k,l in w)%N==2%N}
  assert triples==set(permutations(v));sizes.append(len(triples))
 dets=[];lo=hi=Q(0);signs=set();poly=defaultdict(int)
 for seq in permutations(v):
  w=(0,4);prod_sin=(Q(1),Q(1));dets1=[];terms={0:1};coef=(Q(1),Q(0))
  for u in seq:
   k=det(u,w);assert 11<=k<=54;dets1.append(k);prod_sin=times(prod_sin,sinbr(k,41))
   # orientation opposite to replay; common cubic sign may flip, not magnitude
   ex=(-4*pow(2,-1,41)*k)%164;new=defaultdict(int)
   for e,t in terms.items():new[(e+ex)%164]+=t;new[(e-ex)%164]-=t
   terms=new;coef=mul(coef,sc({u:g[u]},(4000,0))[u]);w=(w[0]+u[0],w[1]+u[1])
  for e,t in terms.items():
   assert coef[0].denominator==1 and coef[1].denominator==1
   poly[e]+=t*int(coef[0]);poly[(e+41)%164]+=t*int(coef[1])
  lo+=prod_sin[0];hi+=prod_sin[1];signs.add(sum(dets1)%2);dets.append(dets1)
 # reduce by Phi_164(x)=Phi_41(-x²)=sum_j(-1)^j x^(2j), monic degree80
 for e in range(163,79,-1):
  t=poly[e];poly[e]=0
  for j in range(40):poly[e-80+2*j]-=t*(-1)**j
 rem={k:v for k,v in poly.items() if v};assert rem
 assert len(signs)==1 and lo*hi>0
 metric=Q(2*(2*41)**3,6*800**2*400)*min(abs(lo),abs(hi));assert metric>Q(1,10000)
 assert Q(2*44**3,800**2*400)>Q(1,10000)
 return sizes,(min(k for ds in dets for k in ds),max(k for ds in dets for k in ds)),len(rem),max(rem),rem[max(rem)],float(metric)
def guards():
 C=700;M=10;ss=32;C2=6001;tau=Q(1,10**80);c0=Q(1,10**4);e=3*C*C*M*6*tau
 rho_lo=c0/(64*C**3*M*M*6)
 assert C*M*tau<=Q(1,2) and 4*(C*M)**4*tau<=c0/4
 assert rho_lo>Q(1,10**18) and 12*C2*e*M*M<=rho_lo/2 and 6*C2*e*M<=Q(1,2)
 assert 2*e*M*1000<Q(1,2)
 # Tail rational inequalities (scaled) on 0≤x≤1/2: sum r x^r from r3 and r4 bound.
 for j in range(501):
  x=Q(j,1000);assert (3-2*x)/(1-x)**2<=16 and 2/(1-x)<=4
 return tuple(map(float,[rho_lo,4*(C*M)**4*tau,12*C2*e*M*M,6*C2*e*M]))
if __name__=='__main__':print('independent exact cross triples / det extrema / cyclotomic remainder / interval lower:',check());print('exact lower rho and rough/tail/absorption guards:',guards())
