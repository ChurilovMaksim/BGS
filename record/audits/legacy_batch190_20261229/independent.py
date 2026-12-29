from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import prod, factorial
counts=Counter()
def ck(v,k):
 if not v:raise ArithmeticError(k)
 counts[k]+=1
def symp(x,y):return sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(0,len(x),2))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
# explicit mixed bridge path in dims 4 and 6; test two-component arbitrary nonzero targets.
for d in (2,3):
 n=2*d-2
 a=(1,0)+(0,)*(n-2);b=(1,0)
 for v in product(range(-2,3),repeat=n):
  if not any(v):continue
  if v!=a:
   if symp(a,v):ck(symp(a,sub(v,a))!=0,'2055_directV')
   else:
    h=next(h for h in product(range(-2,3),repeat=n) if symp(a,h) and symp(h,v))
    ck(symp(a,sub(h,a)) and symp(h,sub(v,h)),'2055_bridgeV')
  for w in product(range(-3,4),repeat=2):
   if not any(w):continue
   if w!=b:
    if symp(b,w):ck(symp(b,sub(w,b))!=0,'2055_directW')
    else:
     h=next(h for h in product(range(-2,3),repeat=2) if symp(b,h) and symp(h,w))
     ck(symp(b,sub(h,b)) and symp(h,sub(w,h)),'2055_bridgeW')
   ck(symp(v+(0,0),(0,)*n+w)==0,'2055_orthogonal_pure')
# finite symplectic spectator exact nonzero label and modular overlap
for N in (3,5,9,15,21,41):
 for a,b,c,d in product(range(-3,4),repeat=4):
  ck(symp((a,b,0,0),(0,0,c,d))%N==0,'2055_spectator')
# pair stripping normalized budgets, independent tests for weighted preimage map in circle.
for a in range(-13,14):
 if not a:continue
 for N in (3,9,15,41,81):
  for v in range(N):
   y=F(v,N);t=y/a
   ck((a*t-y)%1==0,'2056_weight_circle_preimage')
   # round to grid; approximate angle, not modular division
   j=round(t*N)
   ck(abs(a*F(j,N)-y)<=F(abs(a),2*N),'2056_weight_round')
for p in range(1,31):
 for h in range(p+1):
  for L in range(h,31):
   if h:ck(F(h,p)<=F(L,p),'2056_strip_bound')
# Exact autocorrelation and tensor transfer for a rational orthogonal 3x3 matrix.
U=((F(3,5),F(4,5),F(0)),(F(-4,5),F(3,5),F(0)),(F(0),F(0),F(1)))
def f(x):return prod(U[x[j]][x[(j+1)%len(x)]] for j in range(len(x)))
for m in range(1,7):
 P=list(product(range(3),repeat=m)); vals={x:f(x) for x in P}; C={}
 for z in P:
  v=sum(vals[x]*vals[tuple((a+b)%3 for a,b in zip(x,z))] for x in P)
  w=sum(prod(U[x[j]][x[(j+1)%m]]*U[(x[j]+z[j])%3][(x[(j+1)%m]+z[(j+1)%m])%3] for j in range(m)) for x in P)
  ck(v==w,'2057_tensor_trace')
  C[z]=v
 ck(sum(C.values())==sum(vals.values())**2,'2057_complete_sum')
 ck(C[(0,)*m]==sum(v*v for v in vals.values()),'2057_zero')
 # finite-field Parseval with exact order3 roots; reduce rational denominators.
 if m<=4:
  p=1009;g=next(g for g in range(2,p) if pow(g,3,p)==1 and g!=1)
  ff=lambda v:v.numerator*pow(v.denominator,-1,p)%p
  Fp={x:ff(y) for x,y in vals.items()}
  ft=lambda a:sum(Fp[x]*pow(g,sum(i*j for i,j in zip(x,a))%3,p) for x in P)%p
  rhs=sum((ft(a)*ft(tuple(-i%3 for i in a)))**2 for a in P)*pow(3**m,-1,p)%p
  ck(ff(sum(v*v for v in C.values()))==rhs,'2057_parseval')
# canonical weight Riemann formula: explicitly bounded Riemann error and interior lower bound.
def w(t):return 16*max(F(0),1-4*abs(t-F(3,2)))**2
for N in range(3,402,2):
 s=sum(w(F(m,N)) for m in range(N,2*N))
 ck(abs(s/N-F(8,3))<=F(32,N),'2057_weight')
 for m in range((11*N+7)//8,(13*N)//8+1):ck(w(F(m,N))>=4,'2057_band')
# Rational complex coefficients represented by pairs; direct convolution.
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def csc(a,s):return tuple(s*x for x in a)
def ca(a,b):return tuple(x+y for x,y in zip(a,b))
def cd(a,b):return csc(cm(a,(b[0],-b[1])),1/(b[0]**2+b[1]**2))
r={0:F(1),1:F(1,2),-1:F(1,2),6:F(-1,4),-6:F(-1,4),7:F(-1,2),-7:F(-1,2),8:F(-1,4),-8:F(-1,4)}
rr=lambda h:r.get(h,F(0))
gh=lambda h:(F(int(abs(h)==7),2)+rr(h)/10,(rr(h+1)-rr(h-1))/200)
gv=lambda h:csc((F(-3,1000),F(-4,1000)),(-1 if h%2 else 1)*rr(h))
for n,want in [(0,(F(0),F(1,400))),(1,(F(-1,20),F(1,400))),(6,(F(7),F(21,400)))]:
 s=(F(0),F(0))
 for h in range(-10,11):s=ca(s,csc(cm(gh(h),gv(n-h)),h))
 ck(cd(s,gv(n))==want,'2058_second_jet')
 for k in (-1,1):
  for h in range(-100,101):ck(-4*h+3*k!=0,'2058_no_vertical_alias')
# Literal remainder margins with rational pi bracketing.
tau=F(1,10**80)
ck(2*3*tau*F(1,20)-2*10**35*tau*tau>tau/4,'2058_mismatch')
ck(12*10**35*tau*tau<tau/100,'2058_path_budget')
ck(26*tau+10**32*tau*tau<F(1,2),'2058_ratio_denominator')
for n in range(-120,121):
 m=(3*n-2,-4*n+3);h=(3,-4)
 ck(abs(m[0]*h[1]-m[1]*h[0])==1,'2058_unimodular_step')
print(dict(sorted(counts.items())),sum(counts.values()))
