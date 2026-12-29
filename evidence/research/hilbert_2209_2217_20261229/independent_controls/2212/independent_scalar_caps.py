"""Finite conditional budget diagnostics; independent of the author LP."""
from fractions import Fraction as F
from collections import Counter
import itertools,math,json,random
cnt=Counter()
# Enumerate all (bounded complex normalized) weights over a short Gaussian integer grid,
# compare exact attainable modulus to REAL threshold values; also zero and ties.
cir=[(a,b) for a in range(-3,4) for b in range(-3,4) if a*a+b*b<=9]
for n in (2,3,4):
 for zs in itertools.combinations_with_replacement(range(5),n):
  # intrinsic bound t, sort-based primal without optimization module
  t=zs[(n-1)//3] # quantile ceil(n*(3-1)/(2*3))-1
  target=n*t+3*sum(abs(z-t) for z in zs)
  for prefix in itertools.product(cir,repeat=n-1):
   a=n-sum(v[0] for v in prefix); b=-sum(v[1] for v in prefix)
   if a*a+b*b>9: continue
   seq=prefix+((a,b),)
   z1=sum(k[0]*z for z,k in zip(zs,seq)); z2=sum(k[1]*z for z,k in zip(zs,seq))
   assert z1*z1+z2*z2<=target*target
   cnt['genuine_complex_normalized_weights']+=bool(z2)
  # mean-one fractional tie attains modulus
  hi=sum(z>t for z in zs);lo=sum(z<t for z in zs);te=n-hi-lo
  w=F(n-3*hi+3*lo,te);assert abs(w)<=3
  assert sum(z*(w if z==t else (3 if z>t else -3)) for z in zs)==target
  cnt['real_threshold_attained']+=1
# Exact Weyl integration formula via alternants vs LIS permutations.
# Fourier coefficient of exp(t(x+x^-1)) in product determinant, rationally
# truncated. Independent of first moment union bound.
def mul(a,b,lim):
 out=[F(0)]*(lim+1)
 for i,x in enumerate(a):
  if x:
   for j in range(lim+1-i):out[i+j]+=x*b[j]
 return out
M=16
def col(d):
 return [F(1,math.factorial((k+d)//2)*math.factorial((k-d)//2)) if k>=abs(d) and (k-d)%2==0 else F(0) for k in range(M+1)]
from bisect import bisect_left
liscount={};import functools
for k in range(M//2+1):
 n=Counter()
 for pi in itertools.permutations(range(k)):
  u=[]
  for x in pi:
   j=bisect_left(u,x)
   if j==len(u):u.append(x)
   else:u[j]=x
  n[len(u)]+=1
 liscount[k]=n
for dim in range(1,7):
 sig=[F(0)]*(M+1)
 for pi in itertools.permutations(range(dim)):
  prod=[F(1)]+[F(0)]*M
  for i,q in enumerate(pi):prod=mul(prod,col(i-q),M)
  sgn=(-1)**sum(pi[i]>pi[j] for i in range(dim) for j in range(i+1,dim))
  for k,x in enumerate(prod):sig[k]+=sgn*x
 for k,n in liscount.items():
  expected=sum(v for l,v in n.items() if l<=dim)
  assert sig[2*k]*math.factorial(k)**2==expected
  cnt['exact_Haar_Weyl_integral_coefficients']=cnt.get('exact_Haar_Weyl_integral_coefficients',0)+1
# grid scalar W1 stability using *different* atomic laws and rational quantile coupling
rng=random.Random(67)
for _ in range(500):
 xs=sorted(rng.randrange(40) for k in range(13));ys=sorted(rng.randrange(40) for k in range(13))
 for L in (F(1),F(27,26),F(7,3),F(19)):
  for pos in (0,1):
   def opt(z):
    return min(t+L*sum((max(0,k-t) if pos else abs(k-t)) for k in z)/len(z) for t in (0,*z))
   assert abs(opt(xs)-opt(ys))<=L*sum(abs(x-y) for x,y in zip(xs,ys))/len(xs)
   cnt['quantile_transport_cost_bounds']+=1
print(json.dumps(dict(status='PASS',**cnt),sort_keys=True))
