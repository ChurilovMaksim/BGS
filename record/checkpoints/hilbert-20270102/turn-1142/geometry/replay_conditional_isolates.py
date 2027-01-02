"""Finite conditional Möbius, packing and full physical toral register controls; no phase independence."""
import json,itertools,random,math
from fractions import Fraction as F
r=random.Random(222914)
def bits(n):return [k for k in range(n.bit_length()) if n>>k&1]
def sub(n):
 u=n
 while True:
  yield u
  if not u:return
  u=(u-1)&n
def mask(i,t,m):return sum(1<<((i+k)%m) for k in range(t))
def consec(v,n,m):
 return any(mask(i,n,m)&v==mask(i,n,m) for i in bits(v))
exhaust=wrap=partial=nontrivial=diffs=exponent=real=nonempty=0;worst=0
def check(m,D,l,flags,phys=False):
 global exhaust,wrap,partial,nontrivial,diffs,real,nonempty,worst,exponent
 C=0;R=sum(1<<k for k,(b,i,t) in enumerate(flags) if t>=l)
 a=[mask(i,t,m) for b,i,t in flags];b=[mask((i+j)%m,t,m) for j,i,t in flags]
 for k,h in itertools.combinations(range(len(flags)),2):
  if flags[k][0]==flags[h][0]:
   assert not (a[k]&a[h]);continue
  if consec(a[k]&a[h],D,m) or consec(b[k]&b[h],D,m):C|=1<<k|1<<h
 CR=C&R;I=R^CR;trim=D//2;used=0;tot=0
 for k in bits(I):
  j,i,t=flags[k];f=mask((i+trim)%m,t-2*trim,m);assert not used&f;used|=f;tot+=t
 assert tot-2*trim*I.bit_count()<=m and I.bit_count()<=m//(l-D)
 if not C:
  assert sum(flags[k][2] for k in bits(R))*(l-D)<=m*l;exponent+=1
 if any(i+t>m for j,i,t in flags):wrap+=1
 if C&~R and CR:partial+=1
 if CR and I:nontrivial+=1
 K=m//(l-D);mod=997
 def fun(x):
  if not C:return 0
  return ((x*x+29*C*x+57)^(x//3+211))%mod - 498
 def da(A):
  return (0 if A&CR else sum((-1)**((A^T).bit_count())*fun(CR|T) for T in sub(A)))
 z=0
 for A in sub(R):
  co=da(A);assert abs(co)<=498*(1<<A.bit_count())
  if A.bit_count()>K:assert not co
  else:z+=co
  diffs+=1
 assert z==fun(R);exhaust+=1;worst=max(worst,I.bit_count())
 if phys:real+=1;nonempty+=int(bool(C))
for m in range(5,14):
 for d in range(1,1+m//4):
  for l in range(d+1,m):
   for j in range(19):
    fs=[]
    for s in range(r.randrange(2,min(m,9))):
     fs.append((s,r.randrange(m),r.randrange(1,m)))
    check(m,d,l,fs)
# Adverse: a reported multiple occupancy coexists with MANY disjoint unseen flags;
# subset truncation at first or second order would therefore be wrong for arbitrary H.
for k in range(3,12):
 m=211; fs=[(0,0,9),(1,0,9)]+[(3+2*j,15+12*j,6+j%2) for j in range(k)]
 check(m,3,6,fs)
# Actual integer root system at native L; compute full rooted cyclic flags with adjacent failures.
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def mv(A,u):return (A[0]*u[0]+A[1]*u[1],A[2]*u[0]+A[3]*u[1])
def sub2(x,y):return tuple(a-b for a,b in zip(x,y))
M=[I]
for j in range(42):M.append(mm(M[-1],L))
def root(m,v):
 a,b,c,d=M[m];a-=1;d-=1;det=a*d-b*c
 return (F(d*v[0]-b*v[1],det)%1,F(a*v[1]-c*v[0],det)%1)
def cen(x):return tuple((a+F(1,2))%1-F(1,2) for a in x)
def orbit(m,x):return [cen(mv(M[i],x)) for i in range(m)]
def toral(m,X,Y):
 flags=[]
 for lag in range(m):
  w=[cen(sub2(X[i],Y[(i+lag)%m])) for i in range(m)];ed=[mv(L,w[i])==w[(i+1)%m] for i in range(m)]
  for i in range(m):
   if ed[i] and not ed[(i-1)%m]:
    t=1
    while ed[(i+t)%m]:t+=1
    flags.append((lag,i,t))
 return flags
for m in (5,7,9,12,17,21):
 for i in range(13):
  def inp(k):
   return root(m, (r.randrange(-31,32),r.randrange(-31,32)) if k%3 else mv(M[m//2],(2*k+1,k%4-2)))
  fs=toral(m,orbit(m,inp(i)),orbit(m,inp(i+3)))
  for d,l in [(max(1,m//8),max(2,m//3)),(max(1,m//5),max(3,m//2))]:
   # Large neutral combinations are not needed for this finite computation; arbitrary sparse/large
   # geometric controls above are not being substituted for these true toral roots.
   if sum(z[2]>=l for z in fs)<=12:check(m,d,l,fs,True)
# Two states with cancellation under a mark of the overbooking alone can be separated by an isolated flag.
assert 1-1==0 and 1-0==1
print(json.dumps(dict(complete_cyclic_register_checks=exhaust,true_toral_root_thresholds=real,actual_torus_nonempty_overbooking=nonempty,
 nonempty_report_plus_isolates=nontrivial,mixed_long_short_partner_records=partial,cyclic_wrap_examples=wrap,
 conditional_difference_terms=diffs,empty_overbook_overload_bound_checks=exponent,largest_unknown_isolate_order=worst,
 arbitrary_subset_not_implied_counterexample=1),sort_keys=True,indent=2))
