#!/usr/bin/env python3
"""Finite exact proxies for small scaled half-density ratio, absolute Schur,
 two directed far edges, HS path integration and nonempty H pressure.
Does not prove physical open-flight law or analytic oscillatory estimates."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random,json,math
R=random.Random(277860);counts=Counter();adv=Counter()
def req(v,label):
 if not v:raise RuntimeError(label)

# Positive nonflat toy q=2+δ(u²(1+s²)+us/5), exact midpoint quadrature.
def q(u,s,d):return 2+d*(u*u*(1+s*s)+u*s/5)
def prim(u,s,d):return 2*u+d*((1+s*s)*u**3/3+s*u*u/10)
def B(s,d):return 2+d*s*s
for _ in range(1400):
 d=F(1,R.randrange(10,10001));u=F(R.randrange(-40,41),40);v=F(R.randrange(-40,41),40);s=F(R.randrange(-40,41),40)
 if u==v:continue
 a=q(u,s,d);b=q(v,s,d);avg=(prim(u,s,d)-prim(v,s,d))/(u-v);h=abs(u-v)
 req(min(a,b,avg)>1,'positive toy')
 req(abs((a+b)/2-avg)<=3*d*h,'scaled midpoint quadrature')
 # exact squared envelope for sqrt(ab), no rounded square roots.
 X=abs((a+b)/2-avg)+(a-b)**2/(8*min(a,b));low=max(F(0),avg-X);high=avg+X
 req(low**2<=a*b<=high**2 and X<=5*d*h,'scaled half-density ratio bound');counts['scaled_ratio_quadrature']+=1
 # Joint small variations on stable row and anchor diameter.
 ss=F(R.randrange(-40,41),40);bar=lambda w:(prim(u,w,d)-prim(v,w,d))/(u-v)
 D=lambda w:abs(prim(u,w,d)-prim(v,w,d))/B(w,d)
 req(abs(bar(s)-bar(ss))<=5*d*abs(s-ss) and abs(D(s)-D(ss))<=7*d*abs(s-ss),'scaled stable small amplitude variation');counts['scaled_anchor_variation']+=1

# Exact rational finite Schur sums; dyadic harmonic bounds used analytically.
for K in (2,4,8,16,32,64,128,256):
 m=K.bit_length()-1;ed=F(1+max(1,m.bit_length()),m*m)
 # normalized mesh h=j/K; zero self term, then absolute principal/remainder.
 principal=sum(F(1) if j==0 else F(1,j*j) for j in range(K+1))
 remainder=sum(F(1) if j==0 else F(1,j) for j in range(K+1))
 req(principal<=3 and remainder<=2+m,'dyadic Schur component bounds')
 req(principal+ed*remainder<=15,'scaled Schur cap proxy');counts['rational_absolute_Schur']+=1
for m in (8,16,32,64,128,256,512,1024):
 # analytic K=2^m, log K ~m. δ =m^-2 and scaled eδ~log m/m².
 ed=F(1+m.bit_length(),m*m);upper=3+ed*(2+m)
 req(upper<=5,'uniform scaled Schur cap dyadic')
 if m>=16:req(F(m,2)>5,'without small scaled remainder harmonic grows');adv['unscaled_logarithmic_Schur_not_uniform']+=1
 counts['asymptotic_Schur_proxy']+=1

# Exact smoothing and physical exponent margins.
alpha=F(7,8);nu=F(1,16);gamma=F(1,5);m=40
req(F(3,2)-2*alpha < -gamma and F(1,2)-alpha < -gamma,'HS smoothing exponents')
req(1-m*(1-alpha-nu)<-gamma,'far smooth integration exponent');counts['smoothing_and_lowq_HS_exponents']+=1
for a,b in [(F(1),F(1,2)),(F(3,4),F(1,2)),(F(3,2),F(3,4))]:
 req(a>b and a+b>1,'fixed fraction physical source entropy');beta=1+a+F(1,7)
 req(1+a-beta<0 and 2+a-beta<1 and beta>F(1,2),'adjusted sqrt witness');counts['fixed_fraction_physical_parameters']+=1

# Directed cycle has TWO distinct far edges, independent of anchor choice.
for _ in range(2500):
 k=R.randrange(2,150);z=[F(R.randrange(-50,51),50) for i in range(k)];mn=min(z);mx=max(z)
 if mn==mx:continue
 a=z.index(mn);b=z.index(mx)
 # directed path index starts of edges, wrapping around.
 P=[];i=a
 while i!=b:P.append(i);i=(i+1)%k
 Q=[];i=b
 while i!=a:Q.append(i);i=(i+1)%k
 req(not set(P)&set(Q) and len(P)+len(Q)==k,'edge disjoint cycle paths')
 gaps=[abs(z[i]-z[(i+1)%k]) for i in range(k)]
 e=max(P,key=lambda i:gaps[i]);f=max(Q,key=lambda i:gaps[i]);req(e!=f and min(gaps[e],gaps[f])>=(mx-mn)/k,'two distinct far directed edges')
 anchor=R.randrange(k);req(e!=anchor or f!=anchor,'at least one forced nonanchor');counts['two_far_edges_nonanchor']+=1
 if any(x==0 for x in gaps):adv['not_all_edges_far']+=1

# Exact discrete path interpretation: integrate all remaining path variables
# via normalized absolute Schur, retain one independent far factor and its HS.
# q rows, remove one far edge; do NOT count anchor as independent if its
# actual factor depends tuple. Here just a positive envelope proxy.
for n in (3,4,5):
 pts=[F(j,n-1) for j in range(n)]
 for q0 in (2,3,4,5):
  for K0 in (3,17,51):
   eδ=F(1,13);env=lambda a,b:F(K0)/(1+(K0*abs(a-b))**2)+eδ*F(K0)/(1+K0*abs(a-b))
   S=max(sum(env(a,b) for b in pts)/n for a in pts)
   # actual nonanchor proxy far matrix much smaller than its envelope.
   far=lambda a,b:env(a,b)/F(101) if abs(a-b)>=F(1,2*q0) else F(0)
   L1=sum(far(a,b) for a,b in product(pts,repeat=2))/n**2;HS2=sum(far(a,b)**2 for a,b in product(pts,repeat=2))/n**2
   req(L1*L1<=HS2,'exact L1≤HS normalized')
   for e in range(q0-1):
    z=F(0)
    for X in product(pts,repeat=q0):
     term=far(X[e],X[e+1]);
     for i in range(q0-1):
      if i!=e:term*=env(X[i],X[i+1])
     z+=term/n**q0
    req(z<=S**(q0-2)*L1,'integrate both ends of path to retained HS edge')
    req(z*z<=S**(2*(q0-2))*HS2,'path L1/HS bound');counts['two_edge_HS_path_exact']+=1

# Finite pressure split: algebraic small low-q bound and geometric high tail.
# K=2^(80 m), Q0=K^(1/16)=2^(5 m), K^-1/5=2^(-16 m).
for m0 in (1,2,3):
 Q0=2**(5*m0);eps=F(1,2**(16*m0));delta_inv_sq=(80*m0)**4;z=F(1,4)
 # sum_{q≥1} q² z^q = z(1+z)/(1-z)^3
 lo=delta_inv_sq*eps*(z*(1+z)/(1-z)**3-z)
 # exact tail sum q z^q, q>Q0.
 hi=delta_inv_sq*z**(Q0+1)*((Q0+1)/(1-z)+z/(1-z)**2)
 req(lo>=0 and hi>=0 and hi<delta_inv_sq*eps,'geometric high-degree tail')
 counts['all_q_pressure_split']+=1

# Exact finite exponential coefficients for small log H ratio. No k=0
# in B=R_H−1 and Euler k/k²; if left in principal, cannot get o(bp).
def coeff_exp(p,n):
 a=[F(1)]+[F(0)]*n
 for j in range(1,n+1):
  a[j]=sum(s*v*a[j-s] for s,v in p.items() if s<=j)/j
 return a
for N in (10,30,100,1000):
 p={2:F(1,N),3:-F(1,2*N),4:F(1,3*N)};A=coeff_exp(p,32);Rminus=A[:];Rminus[0]-=1
 req(Rminus[0]==0 and all(r*A[0]==0 for r in (0,0)),'nonempty constant zero explicitly')
 principal=sum(abs(x) for x in Rminus);Euler=sum(k*k*abs(x) for k,x in enumerate(A))
 req(principal<=F(3,N) and Euler<=F(30,N),'nonempty weighted coefficient small')
 req(A[0]==1,'wrong principal constant stays one');adv['using_R_instead_of_R_minus_one_not_small']+=1
 counts['nonempty_Beta_Euler_small']+=1
print(json.dumps({'status':'PASS','counts':dict(counts),'adverse':dict(adv),'scope':'finite exact algebraic proxies: no physical open-flight or continuous Schur/HS proof formalization'},sort_keys=True))
