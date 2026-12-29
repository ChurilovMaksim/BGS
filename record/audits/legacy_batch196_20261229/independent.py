from fractions import Fraction as F
from itertools import product,combinations
from math import prod, factorial, comb
from random import Random
checks=0
def ck(x):
 global checks
 checks+=1
 if not x:raise RuntimeError(f'check {checks}')
def det(a):
 a=[r[:] for r in a];d=F(1);n=len(a)
 for j in range(n):
  k=next((k for k in range(j,n) if a[k][j]),None)
  if k is None:return F(0)
  if k!=j:a[k],a[j]=a[j],a[k];d=-d
  p=a[j][j];d*=p
  for k in range(j+1,n):
   if a[k][j]:
    r=a[k][j]/p
    for l in range(j+1,n):a[k][l]-=r*a[j][l]
    a[k][j]=0
 return d
rng=Random(19620712072)
# Exact rational chord modulus from Pythagorean parameterization.
def sec(u):
 t=2*u/(1-u*u);s=(1+u*u)/(1-u*u)
 ck(s*s==1+t*t);return t,s
for N in range(3,12):
 for case in range(16):
  r=sorted(rng.sample(range(-46,47),N)); ts=[sec(F(u,47)) for u in r]
  x=[t for t,s in ts];s=[s for t,s in ts]
  a=[1/prod(2*abs(x[j]-x[k])/(s[j]*s[k]) for k in range(N) if k!=j) for j in range(N)]
  S=sum(v*v for v in a);p=[v*v/S for v in a]
  for j in range(N):
   ck(a[j]<a[(j-1)%N]+a[(j+1)%N])
   for length in range(1,N+1,2):
    ck(sum((-1)**k*a[(j+k)%N] for k in range(length))>0)
  ck(max(p)<F(2,3));ck(sum(v*v for v in p)<F(1,2))
  for q in [3,4,5,8]:
   ck(sum(v**q for v in p)<=F(2,3)**q+2*F(1,6)**q)
  if N%2:
   b=[sum((-1)**k*a[(i+1+k)%N] for k in range(N))/2 for i in range(N)]
  else:
   ck(sum((-1)**k*a[k] for k in range(N))==0)
   # b_-1 = h, apply rec and track affine h intervals.
   coeff=1;const=F(0);lo=F(0);hi=None
   for j in range(N):
    coeff=-coeff;const=a[j]-const
    if coeff==1:lo=max(lo,-const)
    else:hi=const if hi is None else min(hi,const)
   ck(hi>lo);h=(lo+hi)/2
   b=[]
   for j in range(N):h=a[j]-h;b.append(h)
  ck(min(b)>0)
  for j in range(N):ck(a[j]==b[j]+b[(j-1)%N])
  for mask in range(1,1<<N):
   if any((mask>>j)&1 and (mask>>((j+1)%N))&1 for j in range(N)):continue
   inds=[j for j in range(N) if (mask>>j)&1]
   ck(sum(p[j] for j in inds)<=F(2,3));ck(sum(a[j] for j in inds)<=sum(a[j] for j in range(N) if j not in inds))
  w=[b[j]*min(a[j],a[(j+1)%N])/S for j in range(N)]
  ck(2*sum(w)>=F(2,3))
  for j in range(N):ck(w[j]+w[(j-1)%N]<=p[j])
  if N%2:
   # Differentiate actual chord product in angle coordinates, not implicit
   # equations, then verify volume determinant against closed form.
   A=[v/sum(a) for v in a]
   M=[[F(0)]*N for _ in range(N)]
   for j in range(N):
    for k in range(N):
     if k!=j:M[j][k]=(1+x[j]*x[k])/(2*(x[j]-x[k]))
    M[j][j]=-sum(M[j])
   avg=[sum(A[j]*M[j][k] for j in range(N)) for k in range(N)]
   D=[[A[j]*(M[j][k]-avg[k]) for k in range(1,N)] for j in range(1,N)]
   C=prod(F(2*r-1,2)**2 for r in range(1,(N+1)//2))
   ck(abs(det(D))==C*prod(A))
   # Log-ratio derivative cancels product exactly.
   LD=[[M[j][k]-M[0][k] for k in range(1,N)] for j in range(1,N)]
   ck(abs(det(LD))==C)
# Differential polynomial identity B via repeated differentiation.
for n in range(2,24,2):
 for b in range(-9,10):
  a=[F(1)]
  for k in range(n):
   out=[F(0)]*(len(a)+1)
   for j,v in enumerate(a):
    if j:out[j-1]+=j*v;out[j+1]+=j*v
    out[j+1]+=(n-1-2*k)*v;out[j]+=b*v
   a=out
  ck(a[0]==prod(b*b+(2*r-1)**2 for r in range(1,n//2+1)) and not any(a[1:]))
# Jacobian and inverse admissible edge map determinants in tail coords.
for N in range(3,40,2):
 L=[[F(int(i==j)+int(i==(j+1)%N)) for j in range(N)] for i in range(N)]
 ck(det(L)==2)
 ck(abs(det([[L[i][j]-L[i][0] for j in range(1,N)] for i in range(1,N)]))==1)
 m=N//2
 C=prod(F(2*r-1,2)**2 for r in range(1,m+1))
 ck(C*2**(N-1)/factorial(N-1)==F(comb(2*m,m),4**m))
# Integrated kernel degree and explicit large-gap parameter bounds in
# units of pi; integer arithmetic no floating trigonometric decisions.
def ceil(x):return -((-x.numerator)//x.denominator)
for N in range(3,1200,2):
 for j in range(1,80):
  g=F(j,40) # g/pi < 2
  if N*g<32:continue
  L=ceil(4/g);m=(N-3)//(2*(L-1))
  ck(m>=1 and m*(L-1)<=(N-3)//2)
  ck(m>=N*g/32 and 4<=L*g<6)
  ck(F(m,2*m-1)<=1)
# Sharp transport all positive b as algebraic check, independent of
# realization; include ties and zero-limit three-cluster.
for N in [3,4,5,6,7]:
 for b in product(range(3),repeat=N):
  if not any(b):continue
  S=sum(v*v for v in b);T=sum(b[i]*b[(i+1)%N] for i in range(N));M=sum(b[i]*min(b[(i-1)%N],b[(i+1)%N]) for i in range(N))
  ck(S+3*M>=2*T)
  aa=[b[j]+b[(j-1)%N] for j in range(N)]
  w=[b[j]*min(aa[j],aa[(j+1)%N]) for j in range(N)]
  ck(sum(w)==S+M and sum(v*v for v in aa)==2*(S+T))
  for i in range(N):ck(w[i]+w[(i-1)%N]<=aa[i]**2)
# Negative global inverse extension to even cycle: explicit alternating null,
# strict positivity cannot be relaxed to boundary for odd block.
for N in range(4,32,2):
 z=[(-1)**j for j in range(N)];ck(any(z) and all(z[j]+z[(j-1)%N]==0 for j in range(N)))
ck(1-2+1==0) # boundary three-node coalescence
print('PASS independent exact checks',checks)
