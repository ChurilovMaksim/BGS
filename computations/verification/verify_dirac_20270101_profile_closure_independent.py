"""Independent exact motif, complete-cycle and quantized covariogram checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import floor
import json

def ov(a,b,t):
 return sum(max(F(0),min(y,v-t)-max(x,u-t)) for x,y in a for u,v in b)
def main():
 per=motif=cycles=dust=0
 # exhaust rational indicators of a 9-cell grid; all interval endpoints exact.
 for bits in product((0,1), repeat=9):
  cells=tuple((F(i,9),F(i+1,9)) for i,b in enumerate(bits) if b)
  runs=sum(a and not b for a,b in zip(bits,(0,*bits)))
  for dt in (F(1,360),F(1,100),F(1,90),F(1,9),F(7,11)):
   s=F(sum(bits),9)-ov(cells,cells,dt)
   assert 0<=s<=runs*dt
   if dt<=F(1,9):assert s==runs*dt
   per+=1
 # Profile phases: coordinate-level charge around each complete permutation cycle.
 # Include exact multi-way arithmetic resonances, which must not permit mixed cycles.
 for cs in ((0,3,6),(-2,1,7),(0,0,9),(-10,20,50)):
  if len(set(cs))!=len(cs): continue
  for n in (2,3,4,5):
   for p in permutations(range(n)):
    for tags in product(range(len(cs)), repeat=n):
     freq=[0]*n
     for i,j in enumerate(p): freq[i]+=cs[tags[i]];freq[j]-=cs[tags[i]]
     assert (not any(freq))==all(tags[i]==tags[j] for i,j in enumerate(p));cycles+=1
 # Realization via floor of cumulative mass, including partly filled cells.
 for n in (41,97,1681):
  for f in ((F(1,3),F(5,6),F(2,7)),(F(0),F(1),F(0)),(F(1,2),F(1,4),F(1,8))):
   c=lambda x: sum(g*max(F(0),min(x,F((j+1),3))-F(j,3)) for j,g in enumerate(f))
   enum=[floor(n*c(F(i+1,n)))-floor(n*c(F(i,n))) for i in range(n)]
   assert all(b in (0,1) for b in enum);prev=0
   for i,x in enumerate(enum):
    prev+=x; assert F(0)<=c(F(i+1,n))-F(prev,n)<F(1,n);motif+=1
   assert prev==floor(n*c(1))
 # Isolated grid teeth, allowing fixed compact spectral test widths.
 for n in (5,8,19,57):
  for center in range(-10,20*n+1):
   pts=list(range(0,4*n*n,4*n));a=sum(abs(F(center)-F(p,n))<=1 for p in pts);assert a<=1;dust+=1
 print(json.dumps(dict(rational_covariograms=per,carrier_permutation_charges=cycles,grid_floor_realization_prefixes=motif,isolated_dust_windows=dust),sort_keys=True))
if __name__=='__main__':main()
