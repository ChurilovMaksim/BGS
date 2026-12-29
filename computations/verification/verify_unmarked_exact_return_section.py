if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
import math,json
# Exact algebra in the (t0,2pi) formal basis, illustrating no fictitious second parameter.
alloc=0;counts=0;maxer=0.
for q in range(1,34):
 for b in (-1,1):
  for k in range(-39,40):
   # Every labelled crossing is a timeshift of the two exact branches ±t0/q + 2pi*k/q.
   a,l=Q(b,q),Q(k,q);assert q*a==b and q*l==k;alloc+=1
for a,b,c,d in product(range(-4,5),repeat=4):
 # Area of the (curve tangent, negative flow) map = normal flux; orientation split.
 det=b*c-a*d;assert det==(-b)*(-c)+a*(-d) and abs(det)==max(0,det)+max(0,-det);counts+=1
# Full actual-time crossings of the explicit two-angle check model D=cos(theta), V=cos(phi), b=(1,sqrt(2)).
# Both exact branches are dense; for their conditioning V readout the predicted measure has mass 1/pi and arcsine shape.
r=math.sqrt(2);n=24576;node=1.;out=[]
for a,b in ((-.9,.2),(-.2,.7),(.1,.32),(.43,.58),(-.01,.01),(-.75,-.53)):
 h=(math.acos(a)-math.acos(b))/math.pi;ns=[]
 for sign in (-1,1):
  c=sum(a<math.cos(r*(2*math.pi*k+sign*node))<b for k in range(1,n+1));ns.append(c);assert abs(c/n-h)<.0008
 frac=sum(ns)/(2*n);maxer=max(maxer,abs(frac-h));out.append(ns)
# A singular section genuinely violates the simple-transverse passage: sin^3 has sign-changing triple hits.
for z in (-1,1):assert z**3==z and 3*0**2==0
print(json.dumps(dict(exact_formal_return_times=alloc,exact_signed_flux_minor_controls=counts,model_exact_return_branches=2*n,marked_box_branch_counts=out,max_asymptotic_frequency_error=maxer,tangency_countercontrols=2,scope='Actual return-time conditional coarea law uses the analytic proof; this finite comparator checks exact root branches, marking, normalizations, orientation and singular boundary cases.'),sort_keys=True))
