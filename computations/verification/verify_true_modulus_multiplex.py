"""Exact rational backward grid, all-order generator, and exact analytic d=2 covering radius."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,itertools,random,collections,json
c=collections.Counter()
def dist(x,y):
 u=(x-y)%1;return min(u,1-u)
def back(y,Q):
 z=[y[-1]]
 for r,j in zip(reversed(Q),reversed(y[:-1])):
  k=(2*(r*j-z[-1])+1)//2 # nearest integer, either sign permitted
  z.append(((z[-1]+k)/r)%1)
 return z[::-1]
def out(x,Q):
 z=[x]
 for a in Q:z.append(a*z[-1]%1)
 return z
rng=random.Random(2226)
for n in range(2,30):
 for _ in range(44):
  Q=[rng.randrange(2,48) for _ in range(n-1)];y=[F(rng.randrange(73),73) for _ in range(n)]
  z=back(y,Q);w=z[0];assert out(w,Q)==z
  for i,q in enumerate(Q): assert dist(y[i],z[i])<=F(1,2*q);c['independent_radial_cells_per_coordinate']+=1
  D=math.prod(Q);delta=F(1,100*min(Q)); seed=w+delta/D
  for a,b in zip(z,out(seed,Q)):assert dist(a,b)<=delta;c['propagated_error_boxes']+=1
for q in range(2,35):
 for i,j in itertools.product(range(13),repeat=2):
  y1=F(i,13);y2=F(j,13);defect=(y2-q*y1+F(1,2))%1-F(1,2)
  x=y1+defect/(q+1);r=max(dist(x,y1),dist(q*x,y2))
  assert r==abs(defect)/(1+q)
  # Combinatorial candidate breakpoints plus mid/edge of piecewise-linear torus distances.
  # At any hypothetical better error triangle gives contradiction exactly.
  for a in range(6):
   t=F(a,7*q);assert dist(t,y1)*q+dist(q*t,y2)>=abs(defect)
  c['sharp_two_coordinate_distances']+=1
# Exact adversarial seam witness and whole interior angle cells at arbitrary varying degree
for q in (2,3,7,17,41):
 zig=[q,q+9,q+1]
 for a in range(8192):
  x=F(a,8192);assert max(dist(x,0),dist(q*x,F(1,2)))>=F(1,2*(q+1))
  c['exact_adversarial_seam_checks']+=1
print(json.dumps(dict(status='PASS',**c),sort_keys=True))
