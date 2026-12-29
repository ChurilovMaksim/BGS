#!/usr/bin/env python3
"""Independent finite foreground/total-variation and ultra-rare normalization
tests for 2834eef9. Finite site model is not a phase or native limit proof."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product
import json
def ck(a,s):
 if not a:raise ValueError(s)
def replay():
 # Two rotation cycles, unequal invariant per-base weights, nonflat species,
 # and localized rootwise tests. Exhaustive positive mass, no independence of
 # the common base (only the conditional comparison gas is independent).
 checks=site=counts=strong=0;worst=F(0);zero_bad=0
 for m in (3,4,5,6):
  mass=[F(1,3*m)]*m+[F(2,3*m)]*m
  for r in (3,13,121,10**20):
   delta=F(1,601);weights=[]
   for x in range(2*m):
    w=[[(1+((x+t)%m==u)*(u+1)+(x//m)*(u+1)) for u in (0,1)] for t in range(m)]
    weights.append(w)
   norm=sum(mass[x]*sum(map(sum,w)) for x,w in enumerate(weights))
   W=[[[F(v,1)/(norm*r) for v in row] for row in w] for w in weights]
   mean=sum(mass[x]*sum(map(sum,w)) for x,w in enumerate(W))
   ck(mean==F(1,r),"exact positive calibration")
   data=[];P=F(0);singleton=F(0);tv=F(0);mism=F(0)
   for x,w in enumerate(W):
    T=sum(map(sum,w));j1=F(0);j2=F(0);true_non=F(0)
    for lab in product(range(3),repeat=m):
     ids=[(t,u-1) for t,u in enumerate(lab) if u]
     z=F(1)
     for t,u in ids:z*=w[t][u]
     # Mutually adjacent activations suppressed, two-away allowed. The true
     # modulus ratio is perturbative *only on foreground*, including singleton.
     if any((t-s)%m in (1,m-1) for (t,a),(s,b) in zip(ids,ids[1:]+ids[:1])) and len(ids)>1:az=0
     else:az=z*(1+(delta if len(ids)%2 else -delta) if ids else 1)
     one=z if len(ids)==1 else 0
     if ids:
      true_non+=az
      tv+=mass[x]*abs(az-one)
      mism+=mass[x]*(az-one)*((-1)**((sum(lab)+x)%2))
     if len(ids)==1:j1+=az
     if len(ids)>=2:j2+=az
     P+=mass[x]*az;site+=1
    ck(j1==(1+delta)*T,"exact nonempty ratio charge")
    Pprod=F(1)
    for row in w:Pprod*=1+sum(row)
    ck(j2<=T*T*Pprod/2 and abs(true_non-T)<=delta*T+T*T*Pprod/2,"positive two-foreground envelope")
    singleton+=mass[x]*j1;counts+=int(j2>0)
   ck(abs(mism)<=tv,"arbitrary discontinuous signed rootwise test")
   ck(abs((P-1)-mean)<=tv and tv<=delta/r+F(4,r*r),"uniform rare error relative to calibrated activity")
   # Frequency for the first species is constant over dates by true rotation,
   # but the conditional base is not the untilted size law.
   for u in (0,1):
    probs=[sum(mass[x]*W[x][t][u] for x in range(2*m)) for t in range(m)]
    ck(len(set(probs))==1,"actual date invariance under tilted species")
    post=[mass[x]*W[x][0][u]/probs[0] for x in range(2*m)]
    ck(sum(abs(v-a) for v,a in zip(post,mass))>0,"tilted true periodic base matters")
    strong+=1
   if r>10**10:
    ck(r*delta>10**10 and r*abs(P-1-mean)<F(1,100),"a per-empty O(1/N) charge would be catastrophically false");zero_bad+=1
   checks+=1;worst=max(worst,r*tv)
 return {"calibrated_models":checks,"actual_conditional_states":site,"positive_multiforeground_base_cases":counts,"tilted_species_calendars":strong,"empty_cost_negative_controls":zero_bad,"worst_finite_scaled_l1":str(worst)}
def relative():
 # Exact tilted normalization by TRUE mass, includes a growing-order
 # difference between O(1/N) relative to a rare term and O(1/N) overall.
 n=0
 for r in range(2,33):
  for b in (F(1,7),F(2,3),F(3,2)):
   for p in (F(0),F(1,8),F(5,6),F(1)):
    s=b/r;v=p*s
    actual=(1+v)/(1+s);linear=1+v-s
    ck(actual-linear==s*(s-v)/(1+s) and 0<=actual-linear<=s*s,"uniform test error after normalized denominator")
    n+=1
 return n
print(json.dumps({"proof_sha256":"2834eef9bdaf488940b4327710c11e2c07ec615f7e216b62e8aaac1de83f6287","state_model":replay(),"normalization_examples":relative(),"status":"PASS"},sort_keys=True))
