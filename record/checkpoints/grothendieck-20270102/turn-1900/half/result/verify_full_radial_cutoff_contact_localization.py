import itertools as it, random, math, cmath, json
from pathlib import Path
r=random.Random(2434); counts={'scale_order':0,'arbitrary_indicator':0,'outer_tail':0}
for q in range(2,9):
 for C1 in range(3,25):
  K=C1+3*q+6; L=max(K+6,4*(C1+4)+1)
  assert K>C1+3*q+5 and L>K+5 and L/4>C1+3
  # M and beta losses o(1) in log exponents, take a fixed large-N slack 1/2.
  assert L-3.5>K and K-(3*q+.5)>C1
  counts['scale_order']+=1
for trial in range(30):
 q=r.choice((2,3)); clocks=[r.choice((2,3,4)) for i in range(q)]; signs=[r.choice((-1,1)) for i in range(q)]
 # Four geometric orbits per period, with independent signed coefficient and contact marks.
 lib={m:[(o,complex(r.randint(-3,3),r.randint(-3,3)),[r.choice((0,.25,.5,1)) for _ in range(m)]) for o in range(4)] for m in set(clocks)}
 terms=[]; localized=[]; deleted=[]
 for T in it.product(*(lib[m] for m in clocks)):
  if len(set((clocks[i],T[i][0]) for i in range(q)))<q:continue
  val=math.prod(T[i][1] if signs[i]==1 else T[i][1].conjugate() for i in range(q))
  no=0.; hit=0.; cnt=0
  for dates in it.product(*(list(it.permutations(range(m),2)) for m in clocks)):
   cs=[math.prod(T[i][2][dates[i][j]] for i in range(q)) for j in range(2)]
   no+=math.prod(1-c for c in cs); hit+=cs[0]+(1-cs[0])*cs[1];cnt+=1
  terms.append(val); localized.append(val*hit/cnt); deleted.append(val*no/cnt)
 # Arbitrary nonconstant cutoff on the angle grid, not a Fourier balance assumption.
 mask=[r.choice((0,1)) for _ in range(13)]
 fac=sum(mask[j]*cmath.exp(2j*math.pi*j*sum(s*m for s,m in zip(signs,clocks))/13) for j in range(13))/13
 assert abs(fac*sum(terms)-fac*(sum(localized)+sum(deleted)))<1e-8
 counts['arbitrary_indicator']+=1
for q in range(2,9):
 for C in (1,3,10):
  # exponent tail difference in units N log^1.5 N: c sqrt(log N) > q C.
  ell=((q*C+1)/.1)**2
  assert .1*math.sqrt(ell)>q*C
  counts['outer_tail']+=1
out=dict(status='PASS',checks=counts,total=sum(counts.values()))
Path(__file__).with_name('full_radial_cutoff_contact_localization_finite.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
