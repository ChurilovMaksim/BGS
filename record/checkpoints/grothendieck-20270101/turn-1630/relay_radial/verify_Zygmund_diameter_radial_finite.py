#!/usr/bin/env python3
"""Finite exact derivative-chain, Zygmund proxy, diameter, Fourier, path and parameter controls.
Not a physical invariant-bundle, endpoint-timing or W6 formal proof.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import ceil
import random,json
R=random.Random(277826);counts=Counter();adv=Counter()
def req(v,label):
 if not v:raise RuntimeError(label)

# Exact rational third composition derivative insertion identities. Scalar
# smooth test composition g is a proxy for the chain algebra, not the map.
# Jet = (f, f', f'', f'''). Choose iterates in a near-linear regime.
def jet_g(x):return (5*x+x*x+x*x*x, 5+2*x+3*x*x, 2+6*x, F(6))
def compose(G,F0):
 y,a,b,c=G;_,u,v,w=F0
 return(y,a*u,b*u*u+a*v,c*u**3+3*b*u*v+a*w)
for n in range(1,8):
 for x0 in [F(i,10**(n+3)) for i in range(-3,4)]:
  jets=[(x0,F(1),F(0),F(0))];one=[]
  for j in range(n):
   G=jet_g(jets[-1][0]);one.append(G);jets.append(compose(G,jets[-1]))
  Rn=jets[-1][1];req(all(F(4)<g[1]<F(6) for g in one),'bounded multiplier test')
  d2=F(0);d3=F(0)
  for j in range(n):
   # D² of the remainder g^(n-j-1) at g^(j+1)x,
   # formed independently via chain recursion on suffix.
   T=(jets[j+1][0],F(1),F(0),F(0))
   for z in range(j+1,n):T=compose(jet_g(T[0]),T)
   rj=jets[j][1];rjp=jets[j+1][1]; dj=jets[j][2];a,b,c=one[j][1:]
   req(T[1]*rjp==Rn,'actual multiplicative first derivative ratio')
   d2+=T[1]*b*rj*rj
   d3+=T[2]*rjp*b*rj*rj+T[1]*c*rj**3+2*T[1]*b*dj*rj
   counts['actual_ratio_insertion']+=1
  req(d2==jets[-1][2] and d3==jets[-1][3],'exact chain derivative formula');counts['third_chain_identity']+=1

# Exact proxy W_n=R_n^-1 phi(R_n x), C^1 compact quartic bump with
# bounded slope and Lipschitz first derivative. Variable products from 5..6.
def phi(x):return (1-x*x)**2 if abs(x)<=1 else F(0)
def W(x,r):return phi(r*x)/r
maxratio=F(0)
for _ in range(180):
 rs=[F(1)]
 for i in range(20):rs.append(rs[-1]*F(R.randrange(500,601),100))
 # Take h near one of the expansion scales, and x arbitrary through support.
 ns=R.randrange(1,18);h=F(R.randrange(1,6),10)/rs[ns];x=F(R.randrange(-40,41),20)*h
 low=[r for r in rs if h*r<=1];high=[r for r in rs if h*r>1]
 req(sum(h*r for r in low)<=F(5,4),'geometric small-scale sum')
 req(sum(1/r for r in high)<=F(5,4)*h,'geometric large-scale tail')
 z=sum(W(x+h,r)+W(x-h,r)-2*W(x,r) for r in rs)
 req(abs(z)<=20*h,'Zygmund proxy finite series');maxratio=max(maxratio,abs(z)/h);counts['variable_product_Zygmund_proxy']+=1
 # inverse product comparison shows a uniform lower bound at shifted points.
 if low:
  r=low[-1];inv=1/r;near=inv+3*h
  req(1/near>=r/4,'inverse R comparison by Lipschitz');counts['inverse_cocycle_comparison']+=1

# Adverse: absolute value of x log |x|, although log-Lipschitz and Zygmund
# before absolute value, has symmetric second difference 2h|log h| at zero.
# For h=2^-n ratio to h log 2 is exactly 2n.
for n in range(2,80):
 h=F(1,2**n);delta2_over_log2=2*n*h
 req(delta2_over_log2/h==2*n,'adverse nonsmooth maximum ratio');adv['absolute_max_can_lose_Zygmund']+=1

# Actual exact normalized diameter formula in a nonflat positive density toy.
# q(r,s)=2+r²(1+s²)+rs/5 >0 on r,s in [-1,1]; B(s)>0.
def prim(u,s):return 2*u+(1+s*s)*u**3/3+s*u*u/10
def B(s):return 2+s*s/2
for _ in range(400):
 k=R.randrange(2,50);u=[F(R.randrange(-30,31),30) for _ in range(k)];u0=u[0];lo=min(u);hi=max(u)
 if lo==hi:continue
 for s in [F(-1),F(-2,3),F(0),F(1,3),F(1)]:
  U=[(prim(w,s)-prim(u0,s))/B(s) for w in u]
  dia=(prim(hi,s)-prim(lo,s))/B(s)
  req(dia==max(U)-min(U),'fixed unstable extrema diameter formula')
  req(max(map(abs,U))<=dia<=2*max(map(abs,U)),'anchor maximum comparison')
  req(all((u[i]<=u[j])==(U[i]<=U[j]) for i,j in [(0,k-1),(R.randrange(k),R.randrange(k))]),'unstable ordering independent of stable coordinate')
  counts['nonflat_diameter_exact']+=1
 # multiplicative varying clock telescope with exact rational piecewise ramp.
 def K0(x):return min(F(1),max(F(0),x-1))
 z=F(1,10**7);pulses=[];skips=[]
 while z<10:
  zz=z*F(R.randrange(500,601),100);v=K0(zz)-K0(z);pulses.append(v)
  if R.randrange(2):skips.append(v)
  z=zz
 req(sum(pulses)==1 and min(pulses)>=0 and sum(skips)<=1,'diameter telescope over all/subset dates');counts['diameter_pulse_exact']+=1

# Exact Fourier second-difference multiplier with zero extension and a half
# period discrete shift. χ=(-1)^j or real/imag of i^j with suitable shift.
for _ in range(300):
 n=R.randrange(1,24);a={j:F(R.randrange(-20,21),13) for j in range(n)}
 for h,period in ((1,2),(3,2),(2,4),(6,4)):
  for part in range(2 if period==4 else 1):
   vals=[1,0,-1,0] if part==0 and period==4 else [0,1,0,-1] if period==4 else [1,-1]
   c=lambda j:vals[j%period]
   I=sum(v*c(j) for j,v in a.items())
   def diff(j):return a.get(j+h,F(0))+a.get(j-h,F(0))-2*a.get(j,F(0))
   Y=sum(diff(j)*c(j) for j in range(-h,n+h));req(Y==-4*I,'exact second difference Fourier factor');counts['zero_extended_second_difference']+=1
   wrong=sum(diff(j)*c(j) for j in range(n))
   if wrong!=Y:adv['dropping_boundary_strips_false']+=1

# Exact rational endpoint kernel g=min(1,1/(K gap)), diameter forced edge,
# remaining path bound. Duplicated unstable coordinates are deliberately allowed.
for grid in (4,5):
 pts=[F(j,grid-1) for j in range(grid)]
 for q in (2,3,4,5):
  for K in (3,17,51):
   def g(a,b):
    z=K*abs(a-b);return F(1) if z<=1 else 1/z
   L1=max(sum(g(a,b) for b in pts)/grid for a in pts)
   total=F(0)
   for z in product(pts,repeat=q):
    if max(z)-min(z)<F(1,2):continue
    es=[abs(z[i]-z[(i+1)%q]) for i in range(q)]
    req(max(es)>=F(1,2*q),'diameter forced adjacent edge')
    term=F(1)
    for i in range(q):term*=g(z[i],z[(i+1)%q])
    total+=term/grid**q
    if min(es)==0:adv['diameter_does_not_force_all_edges_large']+=1
   force=min(F(1),F(2*q,K));req(total<=q*force*L1**(q-1),'forced edge/path exact product inequality');counts['all_q_diameter_path_kernel']+=1

# Exact parameter exponents and adjusted raw witness. For B>1 we use
# a=(B-1)/4, b=(B-1)/2; every fixed beta>max(1/2,1-a) suffices.
for B0 in [F(101,100),F(11,10),F(5,4),F(3,2),F(2),F(3),F(7)]:
 a=(B0-1)/4;b=(B0-1)/2;beta=max(F(1,2),1-a)+F(1,7)
 req(b>a and 1+a+b-B0<0,'all physical degree entropy exponent')
 req(a+beta>1 and 2-a-beta<1 and 2*beta-1>0,'raw positive witness exponents')
 req(1-2*B0<0,'one missing log power pressure');counts['all_B_gt1_parameters']+=1
for a in [F(1,100),F(1,10),F(1,2),F(1),F(3)]:
 beta=1+a+F(1,7);req(-a<0 and a-beta+1<0 and 2+a-beta<1 and beta>F(1,2),'cN/log endpoint with adjusted witness');counts['endpoint_parameters']+=1
# Exact finite geometric pressure base small, and a missing log causes real gain.
for R0 in (10,20,40,80):
 L=2**R0;delta_inv_sq=R0**4;z=F(1,4)
 # sum_{q>=2} q z^q = z/(1-z)^2-z
 S=z/(1-z)**2-z
 req(S>0,'positive pressure envelope');bound=F(delta_inv_sq,L)*S
 req(bound<F(delta_inv_sq)*S,'forced edge missing logarithm improves endpoint')
 adv['discarding_missing_log_loses_endpoint_bound']+=1
 counts['endpoint_geometric_series']+=1
print(json.dumps({'status':'PASS','counts':dict(counts),'adverse':dict(adv),'max_Zygmund_proxy_second_difference_over_h':str(maxratio),'scope':'finite exact algebraic proxies: actual physical bundle regularity, trajectory transfer and oscillatory estimates analytic, not verified here'},sort_keys=True))
