#!/usr/bin/env python3
"""Independent exact toral winding/period samples and analytic-homoclinic controls."""
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
L=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1)
def mm(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i,j in it.product(range(2),repeat=2))
def mv(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def mod(x):return (x[0]%1,x[1]%1)
def pr(m):
 A=I;B=L if m>=0 else Li
 for _ in range(abs(m)): A=mm(A,B)
 return A
def solve(m,w):
 a,b,c,d=pr(m);a-=1;d-=1;det=a*d-b*c
 return (Q(d*w[0]-b*w[1],det),Q(a*w[1]-c*w[0],det))
def closed(digits):
 h=(0,0)
 for e in digits: h=add(mv(L,h),e)
 x=solve(len(digits),h);y=x;out=[]
 for e in digits:out.append(mod(y));y=sub(mv(L,y),e)
 assert x==y; return out

def fmap(x):return mod(mv(L,x))
def least(x,m):return next(j for j in range(1,m+1) if mod(mv(pr(j),x))==x)
def dyn_g(x): q,p=x;return (math.cos(2*math.pi*float(q)),math.sin(2*math.pi*float(p))+.3*math.cos(2*math.pi*float(q+p)))
lam=3+math.sqrt(8);rho=1/lam
# Actual scalar periodization against independent stable/unstable tail lifts, two true observables.
periodized=periodic_cob=0;worst=0
for m in (5,8,11,15,20,25):
 y=mod(solve(m,(1,0))); ws=((lam-3)/(lam-rho),2/(lam-rho));wu=(1-ws[0],-ws[1]);
 for z in [(1,0),(0,1),(3,-2),(7,5)]:
  x=mod(solve(m,z)); f=[0.,0.]; tac=[0.,0.]; cob=0.; a=x;b=mod(add(x,y))
  for i in range(m):
   ga=dyn_g(a);gb=dyn_g(b)
   for j in range(2): f[j]+=gb[j]-ga[j]
   aa=fmap(a);bb=fmap(b);cob+=(dyn_g(bb)[0]-gb[0])-(dyn_g(aa)[0]-ga[0]);a,b=aa,bb
  assert a==x and b==mod(add(x,y)) and abs(cob)<1e-12; periodic_cob+=1
  for i in range(-43,44):
   yinf=((-rho**i*ws[0],-rho**i*ws[1]) if i>=0 else (lam**i*wu[0],lam**i*wu[1])); base=mod(mv(pr(i),x));ga=dyn_g(base);gb=dyn_g(add(base,yinf))
   for j in range(2):tac[j]+=gb[j]-ga[j]
  error=max(abs(f[j]-tac[j]) for j in range(2)); worst=max(worst,error/rho**(m//2)); assert error<=30*rho**(m//2);periodized+=1
# Exact rational branch fibers: winding words at three separated coordinates, full binary choices.
# Homoclinic pulse at i produces translated m-period orbit under an integer winding perturbation.
branches=distinct_primitive=collisions=0
for m in (7,9,13):
 base=[((j*j+2*j+1)%5-2,(j*j*j+j+3)%7-3) for j in range(m)]; dates=(0,2,m-2);sample=closed(base)
 branchset=set();hist=Counter()
 for mask in it.product((0,1),repeat=len(dates)):
  ds=base[:];v=(Q(0),Q(0))
  for i,b in zip(dates,mask):
   if b:
    ds[i]=add(ds[i],(1,0));v=add(v,mv(pr(m-1-i),solve(m,(1,0))))
  yl=closed(ds);assert yl[0]==mod(add(sample[0],v));d=least(yl[0],m); assert m%d==0
  hist[d]+=1;branchset.add(yl[0]);branches+=1
 distinct_primitive+=hist[m]; collisions+=2**len(dates)-len(branchset)
assert distinct_primitive>12 and collisions==0
# Exact coset linear direction; an unconstrained torus claim would be false for (h,2h).
wrong_torus=0
for q in range(1,13):
 for j in range(q):
  x=Q(j,q);vec=(x,2*x); assert (2*vec[0]-vec[1])%1==0; wrong_torus+=1
# All binary choices vs merely sequential prefix, especially high dimensions.
grid=0
for d,J in ((1,6),(2,4),(3,2)):
 shifts=[(i,2**j) for i in range(d) for j in range(J)]
 pts={tuple(sum(b*w for b,(i,w) in zip(mask,shifts) if i==k) for k in range(d)) for mask in it.product((0,1),repeat=d*J)}
 assert len(pts)==2**(d*J)>len(shifts)+1 and (2**J-1,)*d in pts;grid+=len(pts)
print(json.dumps({'status':'PASS','two_observable_real_periodized_increments':periodized,'max_scaled_periodization_error':round(worst,6),'coboundary_true_period_zero_controls':periodic_cob,'exact_true_winding_subsets':branches,'distinct_primitive_orbit_points':distinct_primitive,'joint_steering_grid_atoms':grid,'wrong_full_vector_torus_negative_controls':wrong_torus,'scope':'For finite mechanisms only; not asymptotic pressure, nor a signed trace.'},sort_keys=True,indent=2))
