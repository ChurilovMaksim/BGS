import itertools, random, math, cmath
from fractions import Fraction as F
rng=random.Random(30122026)
# exact offset mean crossing identity for integer cyclic blocks and shortest arc path
crosschecks=0
for m in range(3,14):
 for L in range(1,m+1):
  K=(m+L-1)//L
  sizes=[m//K+(i<m%K) for i in range(K)];base=[0];
  for s in sizes[:-1]:base.append(base[-1]+s)
  for _ in range(12):
   p=list(range(m));rng.shuffle(p);arcs=[];V=0
   for i in range(m):
    start,end=p[i],p[(i+1)%m];d=(end-start)%m
    if 2*d>m:d-=m
    V+=abs(d)
    # boundary label b corresponds to crossing edge b-1->b
    arcs.append({(start+j)%m for j in range(1,d+1)} if d>=0 else {(start-j)%m for j in range(-d)})
   vals=[]
   for off in range(m):
    bd={(b+off)%m for b in base};vals.append(sum(len(ar&bd) for ar in arcs))
   assert sum(vals)==K*V
   off=vals.index(min(vals));labels={}
   for k,(b,s) in enumerate(zip(base,sizes)):
    for t in range(s):labels[(b+off+t)%m]=k
   lab=[labels[j] for j in p]
   jump=sum(min((lab[(i+1)%m]-lab[i])%K,(lab[i]-lab[(i+1)%m])%K) for i in range(m)) if K>1 else 0
   assert jump<=vals[off]
   assert max(lab.count(k) for k in range(K))<=L
   crosschecks+=1

# exact independence recurrence and analytic bound, complex activities
polychecks=0;worst=0
for n in range(2,12):
 for _ in range(80):
  edges=[(j,k) for j in range(n) for k in range(j+1,n) if rng.random()<.25]
  adj=[set() for _ in range(n)]
  for j,k in edges:adj[j].add(k);adj[k].add(j)
  z=[(rng.random()-.5+1j*(rng.random()-.5))*.02 for _ in range(n)]
  if max(sum(abs(z[k]) for k in adj[j]) for j in range(n))>.08:continue
  val=0j
  for mask in range(1<<n):
   if any((mask>>j)&1 and (mask>>k)&1 for j,k in edges):continue
   val+=math.prod(z[j] for j in range(n) if (mask>>j)&1)
  full=math.prod(1+t for t in z);sumedge=sum(abs(z[j]*z[k]) for j,k in edges)
  err=abs(val/full-1)
  assert err<=math.expm1(20*sumedge)+1e-12
  if sumedge:worst=max(worst,err/sumedge)
  polychecks+=1

# exact arbitrary-multiplicity exclusion on bivariate radial generating coefficients
coefchecks=0;P=9
for _ in range(50):
 dplus=[rng.randint(1,4) for j in range(3)];dminus=[rng.randint(1,4) for j in range(3)]
 xp=[F(rng.randrange(-4,5),11) for j in range(3)];ym=[F(rng.randrange(-4,5),11) for j in range(3)]
 edges={(i,j) for i in range(3) for j in range(3) if rng.random()<.4}
 brute={}
 for n in itertools.product(*(range(P//d+1) for d in dplus+dminus)):
  pp=sum(a*d for a,d in zip(n[:3],dplus));qq=sum(a*d for a,d in zip(n[3:],dminus))
  if pp>P or qq>P or any(n[i] and n[3+j] for i,j in edges):continue
  w=math.prod(x**k/F(math.factorial(k)) for x,k in zip(xp+ym,n))
  brute[pp,qq]=brute.get((pp,qq),F(0))+w
 poly={}
 for mask in range(1<<6):
  if any((mask>>i)&1 and (mask>>(3+j))&1 for i,j in edges):continue
  cur={(0,0):F(1)}
  for j in range(6):
   if not (mask>>j)&1:continue
   d=(dplus+dminus)[j];x=(xp+ym)[j];ncur={}
   for (pp,qq),v in cur.items():
    for l in range(1,P//d+1):
     p=pp+(l*d if j<3 else 0);q=qq+(l*d if j>=3 else 0)
     if p<=P and q<=P:ncur[p,q]=ncur.get((p,q),F(0))+v*x**l/F(math.factorial(l))
   cur=ncur
  for key,v in cur.items():poly[key]=poly.get(key,F(0))+v
 assert {k:v for k,v in brute.items() if v}=={k:v for k,v in poly.items() if v};coefchecks+=len(brute)
print({'reverse_crossing_cases':crosschecks,'complex_independence_cases':polychecks,'max_err_over_edge_mass':worst,'arbitrary_multiplicity_coefficients':coefchecks})
